"""时间与合成 ｜ 封装 H.264 视频与原曲 AAC，校准最后一帧的显示时长。"""

import shutil, subprocess as sp
from record import original, exe
from clockwork import samples, SR, duration, nv


def u(b, p, n=4):
    return int.from_bytes(b[p : p + n], "big")


def atoms(b, low, hi):
    while low < hi:
        n = u(b, low)
        hdr = 8
        if n == 1:
            hdr = 16
            n = u(b, low + 8, 8)
        if not n:
            n = hi - low
        if n < hdr or n > hi - low:
            raise ValueError((low, n, hi))
        yield bytes(b[low + 4 : low + 8]).decode("ascii", "replace"), low + hdr, low + n
        low += n


def movie(file, fps, patch=False, N=None):
    # Keep a CFR sample table. An edit list limits the very last black frame to the
    # remaining audio samples instead of duplicating an audio packet or trimming the song.
    N = N or nv(fps)
    with open(file, "r+b" if patch else "rb") as stream:
        offset = 0
        while True:
            stream.seek(offset)
            pair = stream.read(8)
            if len(pair) < 8:
                raise RuntimeError("no moov")
            n = int.from_bytes(pair[:4], "big")
            if pair[4:] == b"moov":
                break
            if n == 1:
                n = int.from_bytes(stream.read(8), "big")
            if n < 8:
                raise ValueError("box size")
            offset += n
        data = bytearray(stream.read(n - 8))

        def put(p, val, k=4):
            if patch:
                data[p : p + k] = val.to_bytes(k, "big")

        def sub(p=0, end=len(data)):
            return {tag: (a, z) for tag, a, z in atoms(data, p, end)}

        def times(p):
            a = p + 12 + 8 * data[p]
            return u(data, a), u(data, a + 4, 4 + 4 * data[p])

        def trak(p, end):
            seg = sub(p, end)
            media = sub(*seg["mdia"])
            handler = media["hdlr"][0] + 8
            kind = bytes(data[handler : handler + 4]).decode()
            tk = seg["tkhd"][0]
            loc = tk + 20 + 8 * data[tk]
            length = 4 + 4 * data[tk]
            md = media["mdhd"][0]
            scale, count = times(md)
            stbl = sub(*sub(*media["minf"])["stbl"])
            s = stbl["stts"][0]
            count0 = u(data, s + 4)
            entries = [(u(data, s + 8 + i * 8), u(data, s + 12 + i * 8)) for i in range(count0)]
            total = sum(n for n, d in entries)
            e = sub(*seg["edts"])["elst"][0]
            ebytes = 4 + data[e] * 4
            if kind == "vide":
                assert total == N, (total, N)
                assert scale == SR and all(d == scale // fps for n, d in entries), (scale, entries[:10])
                assert u(data, e + 4) == 1 and u(data, e + 8 + ebytes, ebytes) == 0
                put(loc, samples, length)
                put(e + 8, samples, ebytes)
            if kind == "soun":
                if abs(scale * duration - count) > 1:
                    raise ValueError(("audio samples", count, scale * duration))
            return kind, dict(
                media_timescale=scale,
                media_duration=count,
                movie_ticks=u(data, loc, length),
                edit_duration=u(data, e + 8, ebytes),
                samples=total,
                sample_runs=entries[:8],
            )

        mv = sub()["mvhd"][0]
        rate, prev = times(mv)
        if patch:
            assert rate == SR and samples <= prev <= samples + SR / fps + 1, (rate, prev, samples)
        put(mv + 16 + data[mv] * 8, samples, 4 + 4 * data[mv])
        info = dict(trak(a, z) for typ, a, z in atoms(data, 0, len(data)) if typ == "trak")
        info.update(movie_timescale=rate, movie_duration=times(mv)[1])
        if patch:
            stream.seek(offset + 8)
            stream.write(data)
        return info


def ahash(src):
    return (
        sp.check_output(
            [
                exe,
                "-nostdin",
                "-v",
                "error",
                "-i",
                str(src),
                "-map",
                "0:a:0",
                "-c:a",
                "copy",
                "-f",
                "hash",
                "-hash",
                "sha256",
                "-",
            ]
        )
        .decode()
        .strip()
    )


def mux(seq, file, fps, *, span=None):
    """按顺序封装各段视频。全片原样复制音轨，选段按样本截取并单独编码。"""
    command = [
        exe,
        "-y",
        "-nostdin",
        "-hide_banner",
        "-loglevel",
        "warning",
        "-fflags",
        "+genpts",
        "-framerate",
        str(fps),
        "-f",
        "h264",
        "-i",
        "pipe:0",
        "-i",
        str(original),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "copy",
        "-bsf:v",
        f"h264_metadata=video_full_range_flag=0:colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1,setts=ts=N*{1200000 // fps}:duration={1200000 // fps}:time_base=1/1200000",
        "-map_metadata",
        "-1",
        "-map_chapters",
        "-1",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-colorspace",
        "bt709",
        "-color_range",
        "tv",
        "-metadata",
        "title=人外魔境新宿決戦 ｜ 五条悟 VS 两面宿傩 · 雨爱",
        "-video_track_timescale",
        "48000",
        "-movie_timescale",
        "48000",
        "-use_editlist",
        "1",
        "-movflags",
        "+faststart",
        str(file),
    ]
    if span is not None:
        lo, hi = span
        start = lo * SR // fps
        stop = min(samples, hi * SR // fps)
        # 片段的首尾通常不在 AAC 压缩包边界上。
        trim = f"atrim=start_sample={start}:end_sample={stop},asetpts=PTS-STARTPTS"
        command[-1:-1] = ["-af", trim, "-c:a", "aac", "-b:a", "192k"]
    else:
        command[-1:-1] = ["-c:a", "copy"]
    with sp.Popen(command, stdin=sp.PIPE) as proc:
        try:
            for part in seq:
                with open(part, "rb") as src:
                    shutil.copyfileobj(src, proc.stdin, 1024 * 1024)
        finally:
            proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError("mux failure")
    if span is None:
        track = movie(file, fps, patch=True)
        if ahash(file) != ahash(original):
            raise RuntimeError("封装后的 AAC 包与工程原曲不一致")
        print(f"音画已对齐 · {track['vide']['samples']} 帧 · {duration:.6f} 秒 · 原曲 AAC 已校验")
