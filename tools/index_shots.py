"""从当前分镜表和绘图函数同步离线源码、CSV 和 GitHub 逐镜导航。

运行 python tools/index_shots.py --check 只读检查索引。
不带 --check 时会写回三个索引文件，不更改原画、参数、音轨或视频。
"""

from __future__ import annotations

import argparse
import ast
import csv
import io
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "board" / "data.js"
CSV = ROOT / "分镜表.csv"
GUIDE = ROOT / "docs" / "shots.md"
PREFIX = "const film = "
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "src"))

import controls
import edl


def clock(frame: int) -> str:
    return f"{frame // 3600:02d}:{frame // 60 % 60:02d}:{frame % 60:02d}"


def source_index(film):
    """只收录既有源码表指向的工程 Python 文件。"""
    for key, entry in film["source"].items():
        relative = "render.py" if key == "render" else f"src/{key}.py"
        path = ROOT / relative
        if entry["path"] != relative or not path.resolve().is_relative_to(ROOT):
            raise ValueError(f"无效的源码路径 {entry['path']}")
        code = path.read_text(encoding="utf-8")
        tree = ast.parse(code, filename=relative)
        entry["code"] = code
        entry["defs"] = {
            node.name: [node.lineno, node.end_lineno]
            for node in tree.body
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef))
        }


def sync(film):
    film["project"] = controls.load()
    film["params"] = controls.PARAMS
    source_index(film)
    cuts, hits, _ = edl.frameplan(60)
    cuts30 = edl.frameplan(30)[0]
    rows = film["rows"]
    names = [name for _, name, _, _ in edl.shots]
    if [row["key"] for row in rows] != names:
        raise ValueError("分镜顺序或镜头名已变更，请先调整分镜映射、缩略图和分层预览。")
    for i, row in enumerate(rows):
        key = row["key"]
        start, end = cuts[i : i + 2]
        main = film["source"][row["module"]]
        if row["extra"] and row["extra"] not in film["source"]:
            raise ValueError(f"{key} 的专用原画文件未收录")
        plate = ROOT / "board" / "cels" / f"{i + 1:03d}.webp"
        if not plate.is_file():
            raise FileNotFoundError(plate)
        row.update(
            id=i + 1, act=edl.shots[i][3], start=start, end=end,
            start30=cuts30[i], end30=cuts30[i + 1],
            mid=edl.frames(key), lines=main["defs"][row["fn"]],
            hits=[list(hit) for hit in hits if start <= hit[0] < end],
            title=film["project"]["shots"][key].get("title", key),
        )


def table(film) -> bytes:
    buf = io.StringIO(newline="")
    writer = csv.writer(buf)
    writer.writerow([
        "镜号", "幕", "镜头", "键名", "入点 分:秒:帧", "末帧 分:秒:帧",
        "首帧60", "末帧60", "首帧30", "末帧30", "主文件", "函数", "行号",
        "专用原画", "冲击首帧60",
    ])
    for row in film["rows"]:
        extra = row["extra"]
        writer.writerow([
            row["id"], film["acts"][row["act"] - 1], row["title"], row["key"],
            clock(row["start"]), clock(row["end"] - 1), row["start"], row["end"] - 1,
            row["start30"], row["end30"] - 1, film["source"][row["module"]]["path"],
            row["fn"], row["lines"][0], f"src/{extra}.py" if extra else "",
            ",".join(str(h[0]) for h in row["hits"]),
        ])
    return buf.getvalue().encode("utf-8-sig")


def guide(film) -> str:
    rows, acts = film["rows"], film["acts"]
    lines = [
        "# 新宿决战 · 逐镜目录", "",
        "[返回工程首页](../README.md) · [参数说明](../工程说明.md) · [下载分镜表](../分镜表.csv)", "",
        f"全片 {len(acts)} 幕，{len(rows)} 镜。时间码按 60 fps 计，格式为「分:秒:帧」。"
        "所有帧号从 0 开始，表中包含末帧。点击绘图函数可直接跳到定义行。", "",
    ]
    lines.append(" ・ ".join(
        f"[{i:02d} {act}](#act-{i})" for i, act in enumerate(acts, 1)
    ))
    for i, act in enumerate(acts, 1):
        part = [r for r in rows if r["act"] == i]
        lines.extend([
            "", f'<a id="act-{i}"></a>', "", f"## {i:02d}　{act}", "",
            f"[本幕分镜代码](../src/act{i}.py)　·　{len(part)} 镜", "",
            "| 镜号 | 画面 | 入点 | 帧范围 | 绘图函数 | 专用原画 | 冲击帧起点 |",
            "|---:|---|---|---:|---|---|---|",
        ])
        for r in part:
            m = film["source"][r["module"]]["path"]
            ref = f"[{r['fn']}()](../{m}#L{r['lines'][0]})"
            extra = r["extra"]
            detail = f"[{extra}](../src/{extra}.py)" if extra else "—"
            impacts = "、".join(str(h[0]) for h in r["hits"]) or "—"
            title = r["title"].replace("|", r"\|").replace("\n", " ")
            lines.append(
                f"| {r['id']:03d} | {title} | {clock(r['start'])} | "
                f"{r['start']}–{r['end']-1} | {ref} | {detail} | {impacts} |"
            )
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查，不更新文件")
    args = parser.parse_args()
    text = BOARD.read_text(encoding="utf-8").strip()
    if not text.startswith(PREFIX) or not text.endswith(";"):
        raise ValueError("无法解析 board/data.js 的 JSON 索引")
    film = json.loads(text[len(PREFIX):-1])
    sync(film)
    packed = json.dumps(film, ensure_ascii=False, separators=(",", ":"))
    files = {
        BOARD: (PREFIX + packed + ";\n").encode("utf-8"),
        CSV: table(film),
        GUIDE: guide(film).encode("utf-8"),
    }
    stale = []
    for path, expected in files.items():
        if path.is_file() and path.read_bytes().replace(b"\r\n", b"\n") == expected.replace(b"\r\n", b"\n"):
            continue
        if args.check:
            stale.append(path.name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)
            print("已更新", path.relative_to(ROOT))
    if stale:
        raise SystemExit("需要更新 " + "、".join(stale))
    print(f"已核对 {len(film['rows'])} 镜、{len(film['source'])} 份源码、{len(edl.hits)} 个冲击点。")


if __name__ == "__main__":
    main()
