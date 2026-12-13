"""片头字体查找。可以在工程 fonts 目录放入本机有权使用的字体。"""

from functools import lru_cache
import os
from pathlib import Path
from PIL import ImageFont

FONT_ROOT = Path(__file__).resolve().parents[1] / "fonts"
SEARCH = (
    FONT_ROOT,
    Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
    Path("/System/Library/Fonts"),
    Path("/System/Library/Fonts/Supplemental"),
    Path("/usr/share/fonts/opentype/noto"),
    Path("/usr/share/fonts/truetype/wqy"),
    Path("/usr/share/fonts/truetype/dejavu"),
)
CJK = (
    "msyhbd.ttc",
    "msyh.ttc",
    "simhei.ttf",
    "simsun.ttc",
    "PingFang.ttc",
    "STHeiti Medium.ttc",
    "NotoSansCJK-Bold.ttc",
    "NotoSansCJK-Regular.ttc",
    "NotoSansSC-Regular.ttf",
    "wqy-zenhei.ttc",
)
BACKUPS = {
    "kaiu.ttf": ("simkai.ttf", "Kaiti.ttc", "STKaiti.ttf", "NotoSerifCJK-Regular.ttc", *CJK),
    "msyhbd.ttc": CJK,
    "arialbd.ttf": ("Arial Bold.ttf", "DejaVuSans-Bold.ttf", "Arial.ttf", *CJK),
}


@lru_cache(maxsize=12)
def locate(file):
    for name in dict.fromkeys((file, *BACKUPS.get(file, CJK))):
        for directory in SEARCH:
            path = directory / name
            if path.is_file():
                try:
                    ImageFont.truetype(str(path), 24)
                except OSError:
                    continue
                return path
    raise FileNotFoundError(
        f"找不到片头字体 {file}，请在工程 fonts 文件夹内放入对应字体或 NotoSansCJK-Regular.ttc。"
    )


def select_typeface(file, size):
    return ImageFont.truetype(str(locate(file)), size)
