# 追赶　/　CHASING AI

**[Erika47](https://github.com/q2350599518-art/Erika47)**　·　纯代码动画　·　1920 × 1080　·　60 fps　·　2 分 27.5 秒

![全景。两侧工业城、14 组机械字牌和 6 座芯片平台](docs/images/shot-18.jpg)

一个动作经过四代人。炼钢工人推杆，电力工人合闸，飞行员推油门，工程师按下服务器的电源键。《追赶》用这条动作线，把一张人工智能榜单接到七十多年的工业史上。

这里整理了制作这部短片的指令、Python 与 GLSL 源码、数据口径和镜头复盘。以最后一次手部修订为底稿，保留 18 段镜头、8,850 帧时钟和原来的装配动作。公开版配有**静音轨与可重新制版的文字铭牌**，不附原曲和厂商原图。

**[读分镜](docs/timeline.md)　·　[读制作提示词](prompts/README.md)　·　[看手部返修](docs/hand-study.md)　·　[查资料出处](数据来源.md)　·　[使用范围](LICENSE)**

> **署名 Erika47，限非商业使用。** 欢迎学习、修改和分享。商业使用须另行获得许可。第三方字体、数据、商标与引用作品见 [THIRD_PARTY.md](THIRD_PARTY.md)。

## 选一个入口

| 想做的事 | 从这里开始 |
| --- | --- |
| 不装环境，直接看过程 | 下载并解压整个目录，双击根目录的 `START_HERE.html`。用左右方向键切换镜头，点击“提示词”查看各轮长稿。 |
| 想研究作者如何提要求 | [10 份长提示词与一组看片反馈](prompts/README.md)。早期设想和后期取舍分开记录。 |
| 想修改自己的动画 | [10 个可复用练习](prompts/README.md#从一个镜头开始)，每个都列出文件、命令和验收点。 |
| 想研究渲染器 | 从 [一帧怎样生成](docs/rendering.md) 读到相机、几何体、字模、动模糊与断点缓存。 |
| 想替换声音或图形 | [素材说明](docs/assets.md)介绍静音、私有配乐、机械字牌与独立工程。 |

## 先试这三个镜头

| 钢坯成为计量单位 | 编队进入云层 | 一只手接过另一只手 |
| --- | --- | --- |
| [![钢坯](docs/images/shot-07.jpg)](src/ironage.py) | [![机群](docs/images/shot-09.jpg)](src/skyward.py) | [![按键](docs/images/shot-15.jpg)](src/gloveforms.py) |
| F3660　[年表](data/iron.json) | F5778　[编队](data/skyward.json) | F7695　[接触时点](src/contact_rack.py) |

环境验证使用 Windows 64 位、Python 3.12、可创建 OpenGL 3.3 上下文的显卡和带 libx264、AAC 的 FFmpeg。静帧不要求安装 FFmpeg。命令均在仓库根目录执行。

### 在 Windows PowerShell 里准备

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe launcher.py doctor
.\.venv\Scripts\python.exe launcher.py demo
```

如果系统已激活对应的 Python 环境，可直接用下文的 `python`。没有激活时，把它换成 `.\.venv\Scripts\python.exe`。首次安装需要网络或本地依赖包；安装后，公开版的渲染与检查均可离线运行。

`demo` 输出三张图到 `renders/frames/`，分别是握杆、按键与最终全景。要看上表中的三张，用下面的命令。

```bash
python launcher.py frames 61 96.3 128.25 --w 1920
```

### 渲染一段，再决定是否渲染全片

```bash
python launcher.py shots
python launcher.py hd --only 15
python launcher.py hd
python launcher.py check
```

第 15 段约 8.6 秒。整片写到 `renders/《追赶》制作公开版_1080P60.mp4`。第二次运行时会检查代码、数据、画幅与采样参数，复用仍然匹配的片段。节选输出共用同一文件名，需要保留多份时请指定 `--dest`。输出目录与缓存默认不进入 Git。

### 检查工程

```bash
python launcher.py integrity
python launcher.py test
python launcher.py audit
```

- `integrity` 按随包清单核对文件。手动修改后，出现差异是预期行为。
- `test` 实际绘制 18 段各一帧，检查 109 块装配件和食指与按键的接触。
- `audit` 核对本次存档的年表、片上榜单、镜头停留和飞机轨迹。更新数据或剪辑后也需调整相关预期。

[查看本次验证结果和异常复查](docs/validation.md) · [查看运行方法与故障排查](docs/rendering.md)

## 目录

| 路径 | 用途 |
| --- | --- |
| [timeline.json](timeline.json) | 18 段的起止帧、局部时间映射、快门与剪辑边界 |
| [src/](src/) | 渲染器、工业场景、摄影机、角色和质检 |
| [src/lab/](src/lab/) | 片尾两座工业城市、芯片平台与机械装配 |
| [assets/](assets/) | 项目字库、角色图层、驱动画面的强度曲线和预计算几何体 |
| [tools/](tools/) | 制作公开版字牌、重建获授权的个人副本 |
| [data/](data/) | 片内引用的固定数据、机器参数与来源 |
| [prompts/](prompts/) | 制作长稿、看片反馈与可复用练习 |
| [docs/](docs/) | 离线手册、分镜、返修与技术记录 |

**版本说明**　制作过程中出现过 40 秒样片、86 秒方案、12 组模型和 4K 输出等要求。它们保留在档案中，供阅读取舍过程。实际发布的画面以最后的 1080P60 手部修正版为准。公开版与原片的素材差异已在[素材说明](docs/assets.md)中列出。
