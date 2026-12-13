# 新宿决战 · 雨爱

![宿傩合掌，五条悟交指。分别取自第 69 镜和第 68 镜。](docs/shinjuku.jpg)

**五条悟 × 两面宿傩**　·　Python 逐帧绘制　·　8 幕 166 镜　·　1920 × 1080 / 60 fps　·　01:49.973

[同人作品与素材来源声明](NOTICE.md)　·　[逐镜阅读源码](docs/shots.md)　·　[分镜表](分镜表.csv)　·　[参数和渲染说明](工程说明.md)　·　[全片预览](media/preview.mp4)

这是一部用 Pillow 和 NumPy 绘制的 2D 动画 MV。画面由四层画布合成，人物、楼群、法轮和斩击都在代码里绘制。每个镜头可以独立重画，也能拆成透明 PNG 继续合成。

## 同人作品与素材来源声明

本项目是《咒术回战》的**非官方同人创作**。画面由 Python 代码重新绘制，分镜、剪辑节奏和视觉设计参考 [望穿秋水145 的「新宿决战」雨爱版（哔哩哔哩）](https://www.bilibili.com/video/BV1QC3G6DEKX/)，配乐使用《雨爱》剪辑版。

《咒术回战》原作、角色及相关设定的权利归相应权利人所有。《雨爱》的词曲、录音及相关音乐权益归相应权利人所有。参考视频的相关权利归其创作者及相应权利人所有。

**本声明不代替授权。** 仓库公开不代表官方认可，也不授予第三方素材的使用权。转载、改编或使用相关素材时，请另行确认所需授权。

## 先看一镜

| [041 · 紫光贯穿街区](src/cityblast.py#L73) | [122 · 黑闪命中](src/anvil.py#L461) | [165 · 终幕余烬](src/lastlook.py#L100) |
|:---:|:---:|:---:|
| [![虚式茈](docs/shot-041.jpg)](src/cityblast.py#L73) | [![黑闪](docs/shot-122.jpg)](src/impactpaper.py) | [![五条悟](docs/shot-165.jpg)](src/sunrise.py) |

下载并完整解压仓库，双击 **打开工程.html**。预览和读源码都可以离线完成。按空格播放，左右方向键逐帧查看，按 `[` 和 `]` 切镜。

在搜索栏输入 **122**，点「查看分层」就能单独调节前景、主体、中景和远景。点「绘图源码」会定位到 [blackflash](src/anvil.py#L461)，触碰瞬间的肩、臂、拳和受击姿势在 [impactpaper.py](src/impactpaper.py)。

## 重绘黑闪

在工程根目录打开终端。建议使用 Python 3.12，原制作环境为 Windows。

```powershell
python -m pip install -r requirements.txt
python -X utf8 render.py --check
python -X utf8 render.py --still 122 --layers
python -X utf8 render.py --shot 122
```

第三条命令在 `renders/` 生成第 4462 帧的四张图层及最终合成图。第四条导出整镜 MP4。想检查基础画面和原工程是否一致，可以运行 `python -X utf8 render.py --frame 4462 --verify`。

## 修改与导出

在页面右侧调参数，点「导出参数」，将下载的 `my_edit.json` 放在工程根目录。下面两条命令分别渲染修改后的单镜和全片。

```powershell
python -X utf8 render.py --project my_edit.json --shot 122
python -X utf8 render.py --project my_edit.json --all --fps 60 --jobs 6
```

- 预览视频是 960 × 540 / 60 fps 的固定版本，分层预览取每镜中帧。最终光效和画面调整需重新渲染。
- 默认输出 1080p，支持 `--fps 30`。如果机器负载过高，可以用 `--jobs 2`。硬件编码不可用时自动选择 libx264。
- 全片封装原曲 AAC，显示时长按 48 kHz 音频对齐。单镜按采样位置裁切音频再编码。

## 按任务找文件

| 要改的内容 | 文件 |
|---|---|
| 分镜、重击和节拍 | [剪辑表](src/edl.py) · [音乐与相机](src/clockwork.py) |
| 五条悟与宿傩 | [姿势](src/blocking.py) · [关节和遮挡](src/figure.py) · [面部](src/inkhead.py) · [手势](src/gestures.py) |
| 楼群、烟尘和废墟 | [楼群](src/metropolis.py) · [天空和烟雾](src/weather.py) · [废墟](src/wasteland.py) |
| 画笔与后期 | [路径](src/paint.py) · [排线](src/pencil.py) · [合成](src/lens.py) |
| 关键帧、图层透明度和光效 | [工程参数](project.json) · [插值与取值范围](src/controls.py) |

开发时可执行 `python -X utf8 tools/index_shots.py --check` 检查源码索引和分镜链接。调整现有绘图函数后，运行 `python -X utf8 tools/index_shots.py` 更新阅读页和逐镜目录。索引更新不会重绘预览视频或分层缩略图。
