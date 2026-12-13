"""时间与合成 ｜ 音频路径与 FFmpeg 位置。"""

from pathlib import Path
import imageio_ffmpeg

exe = imageio_ffmpeg.get_ffmpeg_exe()
original = Path(__file__).resolve().parents[1] / "media" / "rain_original.m4a"
