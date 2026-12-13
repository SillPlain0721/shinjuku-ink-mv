"""新宿決戦 · 逐帧绘制入口。

在工程根目录执行 python -X utf8 render.py --help。
所有帧号从 0 开始。--range 使用左闭右开区间。默认输出到 renders。
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from contextlib import nullcontext
import hashlib
import importlib
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "src"))

try:
    from PIL import Image
    import controls
    import edl
    import lens
    from clockwork import an, duration, samples, SR, nv
    from finish import mux, ahash
    from fonts_local import locate
    from record import exe, original
except ModuleNotFoundError as exc:
    if exc.name in ("numpy", "PIL", "imageio_ffmpeg"):
        raise SystemExit(
            "缺少依赖。请在工程目录执行 python -m pip install -r requirements.txt"
        ) from exc
    raise

RENDERS = ROOT / "renders"
PROOF = ROOT / "media" / "frame_checks.sha256"
FFMPEG = [exe, "-v", "error", "-xerror", "-nostdin", "-y", "-filter_threads", "1", "-threads", "1"]


def draw(frame, fps, width, project, capture=None):
    """工程的单帧 API。返回 Pillow RGB 图像，capture 可接收合成前的 RGBA 图层。"""
    if not 0 <= frame < nv(fps):
        raise ValueError(f"帧号范围为 0 至 {nv(fps) - 1}")
    state = edl.Take(frame, fps, width)
    params = controls.evaluate(project["shots"][state.name], state.u)
    return lens.render(frame, fps, width, adjust=params, capture=capture)


def shot_number(arg):
    name = str(arg).strip()
    if name.isdigit() and 1 <= int(name) <= len(edl.shots):
        return int(name) - 1
    if name in edl.ix:
        return edl.ix[name]
    raise ValueError(f"未知镜头 {arg}，可执行 --list 查询")


def resolve(args, fps):
    """将镜头号、幕号或起止帧转换成一个半开区间及文件名前缀。"""
    cuts = edl.frameplan(fps)[0]
    if args.frame is not None:
        a = args.frame
        if not 0 <= a < nv(fps):
            raise ValueError(f"--frame 可选 0 到 {nv(fps) - 1}")
        return a, a + 1, f"F{a:05d}_{edl.Take(a, fps).name}"
    if args.still or args.shot:
        idx = shot_number(args.still or args.shot)
        a, b = cuts[idx : idx + 2]
        name = edl.shots[idx][1]
        if args.still:
            a = edl.frames(name, fps)
            b = a + 1
        return a, b, f"S{idx + 1:03d}_{name}"
    if args.act:
        group = [i for i, row in enumerate(edl.shots) if row[3] == args.act]
        return cuts[group[0]], cuts[group[-1] + 1], f"ACT{args.act}"
    if args.range is not None:
        try:
            a, b = map(int, args.range.split(":"))
        except ValueError as exc:
            raise ValueError("--range 需要 起始帧:结束帧，例如 4440:4486") from exc
        if not 0 <= a < b <= nv(fps):
            raise ValueError(f"需满足 0 ≤ 起点 < 终点 ≤ {nv(fps)}")
        return a, b, f"F{a:05d}-{b - 1:05d}"
    return 0, nv(fps), "Shinjuku_V7"


def unique_path(path):
    if not path.exists():
        return path
    index = 2
    while True:
        candidate = path.with_name(f"{path.stem}_{index:02d}{path.suffix}")
        if not candidate.exists():
            return candidate
        index += 1


def compare(im, index, hashes):
    if hashes is None:
        return True
    small = im.resize((160, 90), Image.Resampling.BOX)
    return hashlib.sha256(small.tobytes()).hexdigest() == hashes[index]


def encoder_settings(fps, encoder):
    opts = [
        "-an",
        "-vf",
        "scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p,setsar=1",
        "-fps_mode",
        "passthrough",
        "-color_primaries",
        "bt709",
        "-colorspace",
        "bt709",
        "-color_trc",
        "bt709",
        "-color_range",
        "tv",
        "-c:v",
        encoder,
    ]
    if encoder == "h264_nvenc":
        opts += "-preset p6 -tune hq -rc vbr -b:v 0 -cq 14 -maxrate 102000k -bufsize 128000k -spatial-aq 1 -aq-strength 5".split()
    else:
        opts += "-threads 2 -preset fast -crf 14 -maxrate 102000k -bufsize 128000k -x264-params scenecut=0:ref=2:force-cfr=1".split()
    return opts + [
        "-bf",
        "0",
        "-g",
        str(fps * 2),
        "-profile:v",
        "high",
        "-level:v",
        "5.1",
        "-f",
        "h264",
    ]


def select_encoder(width, fps, jobs, choice):
    """试开并行编码会话。仅自动模式在硬件不可用时选择 CPU。"""

    def test(enc):
        dims = f"{width}x{width * 9 // 16}"
        command = (
            FFMPEG
            + ["-f", "lavfi", "-i", f"color=c=black:s={dims}:r={fps},format=rgb24", "-frames:v", "12"]
            + encoder_settings(fps, enc)
            + ["pipe:1"]
        )

        def probe(_):
            return subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            tests = list(pool.map(probe, range(jobs)))
        return next(
            (t.stderr.decode("utf-8", "replace") or "初始化失败" for t in tests if t.returncode), None
        )

    for enc in ["h264_nvenc", "libx264"] if choice == "auto" else [choice]:
        error = test(enc)
        if not error:
            return enc
        if choice != "auto" or enc == "libx264":
            raise RuntimeError(f"{enc} 不可用\n{error}")
        print("硬件编码不可用，自动改用 libx264。", flush=True)


def save_png(im, folder, frame, tag):
    path = folder / tag / f"{frame:05d}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, compress_level=3)


def segments(a, b, jobs):
    """由短任务构成队列，长镜头和耗时较高的特写均可分配到多个进程。"""
    chunk = min(64, max(1, (b - a + jobs - 1) // jobs))
    return [(i, min(b, i + chunk)) for i in range(a, b, chunk)]


def worker(lo, hi, folder, project, settings, mode, encoder, verify):
    start = time.perf_counter()
    fps = settings["fps"]
    width = settings["width"]
    hashes = PROOF.read_text(encoding="ascii").splitlines() if verify else None
    failed = []
    h264 = folder / f"{lo:05d}.264"
    if mode == "video":
        command = (
            FFMPEG
            + [
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgb24",
                "-s",
                f"{width}x{width * 9 // 16}",
                "-framerate",
                str(fps),
                "-i",
                "pipe:0",
            ]
            + encoder_settings(fps, encoder)
            + [str(h264)]
        )
        output = subprocess.Popen(command, stdin=subprocess.PIPE)
    else:
        output = nullcontext(None)
    with output as process:
        for i in range(lo, hi):

            def capture(level, plane):
                save_png(plane, folder, i, f"L{level}")

            image = draw(i, fps, width, project, capture if mode == "layers" else None)
            if not compare(image, i, hashes):
                failed.append(i)
            if process is not None:
                process.stdin.write(image.tobytes())
            else:
                save_png(image, folder, i, "final")
        if process is not None:
            process.stdin.close()
            if process.wait():
                raise RuntimeError(f"编码段 {lo}–{hi - 1} 失败，尝试 --encoder libx264")
    return lo, hi, failed, time.perf_counter() - start


def sequence(path, a, b, project, settings, mode, verify):
    fps, width = settings["fps"], settings["width"]
    jobs = min(settings["jobs"], b - a)
    codec = select_encoder(width, fps, jobs, settings["encoder"]) if mode == "video" else "PNG"
    print(
        f"{width} × {width * 9 // 16} / {fps} fps / {jobs} 进程 / {codec} / 帧区间 [{a}, {b})",
        flush=True,
    )
    errors = []
    plan = segments(a, b, jobs)
    intermediate = (
        tempfile.TemporaryDirectory(prefix="shinjuku_", dir=path.parent)
        if mode == "video"
        else nullcontext(path)
    )
    with intermediate as base:
        folder = Path(base)
        begin = time.perf_counter()
        completed = 0
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            futures = [
                pool.submit(worker, lo, hi, folder, project, settings, mode, codec, verify)
                for lo, hi in plan
            ]
            try:
                for job in as_completed(futures):
                    lo, hi, failed, elapsed = job.result()
                    completed += hi - lo
                    errors.extend(failed)
                    rate = completed / max(time.perf_counter() - begin, 0.001)
                    print(
                        f"{completed:>5}/{b - a} 帧  ·  {rate:.2f} 帧/秒  ·  {lo}–{hi - 1}  ·  {elapsed:.1f} 秒",
                        flush=True,
                    )
                    if failed:
                        print("  与基准不同的帧", failed, flush=True)
            except BaseException:
                for job in futures:
                    job.cancel()
                raise
        if mode == "video":
            files = [folder / f"{lo:05d}.264" for lo, _ in plan]
            temp = folder / "cut.mp4"
            full = a == 0 and b == nv(fps)
            mux(files, temp, fps, span=None if full else (a, b))
            if path.exists():
                raise FileExistsError(path)
            temp.rename(path)
    return sorted(errors)


def listing(project, fps):
    cuts = edl.frameplan(fps)[0]
    for idx, (_, key, _, act) in enumerate(edl.shots, 1):
        title = project["shots"][key].get("title", key)
        print(f"{idx:03d}  幕 {act}   {cuts[idx - 1]:04d}…{cuts[idx] - 1:04d}   {key:<16}  {title}")


def check(project):
    for act in range(1, 9):
        mod = importlib.import_module("act" + str(act))
        for _, key, _, idx in edl.shots:
            if act != idx or key in ("leader", "tailblack", "hush", "pause"):
                continue
            if not callable(mod.SHOTS.get(key)):
                raise ValueError(f"缺少 act{act}.{key}")
    for name in ("kaiu.ttf", "msyhbd.ttc", "arialbd.ttf"):
        face = locate(name)
        print(f"字体 {name} → {face.name}")
    if len(PROOF.read_text().splitlines()) != nv(60):
        raise ValueError("核对文件的帧数不符")
    if not original.is_file():
        raise FileNotFoundError(original)
    expected = "3834ff7863c3ae2c7a648646f8324aea324413fa71377c133a58ba87954fd7ca"
    if ahash(original).split("=")[-1] != expected:
        raise ValueError("原曲 AAC 数据不符")
    print(f"原曲 {samples} 个采样 / {SR} Hz / {duration:.6f} 秒 / {an['BPM']:.3f} BPM")
    for fps in (60, 30):
        cuts = edl.frameplan(fps)[0]
        if not all(y > x for x, y in zip(cuts, cuts[1:])):
            raise ValueError("镜头边界重叠")
        print(f"{fps} fps 共 {nv(fps)} 帧")
    print(f"已加载 {len(project['shots'])} 镜，{len(edl.hits)} 个冲击点。工程结构正常。")


def parser():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    action = p.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true", help="检查工程、音轨、字体和全部镜头入口")
    action.add_argument("--list", action="store_true", help="列出镜头号、帧范围及镜头名")
    action.add_argument("--frame", type=int, metavar="N", help="绘制第 N 帧，第一帧为 0")
    action.add_argument("--still", metavar="ID", help="绘制指定镜头的中间帧，如 122 或 blackflash")
    action.add_argument("--shot", metavar="ID", help="渲染完整的单镜头，如 122 或 blackflash")
    action.add_argument("--act", type=int, choices=range(1, 9), help="渲染指定的一幕")
    action.add_argument("--range", metavar="A:B", help="从 A 到 B 前一帧，不含 B")
    action.add_argument("--all", action="store_true", help="渲染全片并无损封装原曲")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--layers", action="store_true", help="导出四层 RGBA PNG 及最终合成 PNG")
    mode.add_argument("--sequence", action="store_true", help="将视频改为最终合成 PNG 序列")
    p.add_argument(
        "--project", type=Path, default=controls.CONFIG, metavar="FILE", help="读取另一份工程参数 JSON"
    )
    p.add_argument("--fps", type=int, choices=(30, 60))
    p.add_argument("--width", type=int, choices=(640, 960, 1280, 1920))
    p.add_argument(
        "--jobs", type=int, choices=range(1, 17), metavar="N", help="并行绘制进程，建议 1 至 6"
    )
    p.add_argument("--encoder", choices=("auto", "h264_nvenc", "libx264"))
    p.add_argument("--verify", action="store_true", help="核对 1080p60 未改版的逐帧缩略图哈希")
    p.add_argument("--out", type=Path, metavar="PATH", help="另存文件或序列目录，指定路径须未被占用")
    return p


def main():
    cli = parser()
    args = cli.parse_args()
    try:
        project = controls.load(args.project)
        settings = project["render"].copy()
        for k in settings:
            v = getattr(args, k)
            if v is not None:
                settings[k] = v
        w, fps = settings["width"], settings["fps"]
        if args.check:
            check(project)
            return
        if args.list:
            listing(project, fps)
            return
        a, b, stem = resolve(args, fps)
        if args.verify and (w != 1920 or fps != 60):
            raise ValueError("--verify 仅适用于 1920 × 1080 / 60 fps")
        still = args.frame is not None or args.still
        mode = (
            "layers" if args.layers else "sequence" if args.sequence else "image" if still else "video"
        )
        suffix = {"video": ".mp4", "image": ".png"}.get(mode, "")
        default = RENDERS / f"{stem}_{w}x{w * 9 // 16}_{fps}p{suffix}"
        path = args.out.resolve() if args.out else unique_path(default)
        if path.exists():
            raise ValueError(f"路径已存在，请另取文件名。{path}")
        if suffix and path.suffix.lower() != suffix:
            raise ValueError(f"输出文件后缀应为 {suffix}")
        path.parent.mkdir(exist_ok=True, parents=True)
        if mode in ("sequence", "layers"):
            path.mkdir()
        if still:

            def capture(i, im):
                save_png(im, path, a, f"L{i}")

            im = draw(a, fps, w, project, capture if args.layers else None)
            if mode == "image":
                im.save(path)
            else:
                save_png(im, path, a, "final")
            errors = []
            if args.verify and not compare(im, a, PROOF.read_text().splitlines()):
                errors = [a]
        else:
            errors = sequence(path, a, b, project, settings, mode, args.verify)
        print(f"已写入 {path}", flush=True)
        if args.verify:
            if errors:
                print(
                    f"{len(errors)} 帧缩略图与基准不同，含 {errors[:20]}。修改参数、绘图源码或使用替代字体时允许出现差异。"
                )
                raise SystemExit(3)
            print(f"已核对 {b - a} 张 160 × 90 RGB 校验图，全部与 V7 编码前基准一致。")
    except (OSError, ValueError, RuntimeError) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    main()
