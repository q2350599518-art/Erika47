# 一帧怎样生成

以按钮被按住的 F7695 为例。在根目录运行 `python launcher.py frames 128.25 --w 1920`。这里的 128.25 是从影片开头算起的秒数。按 60 fps 换算，正好落在第 7,695 帧，第一帧编号为 0。

![工程师按键](images/shot-15.jpg)

## 从帧号走到画面

1. [timeline.json](../timeline.json) 的第 15 段覆盖区间 `[7244, 7760)`，入口为 [hands.scene](../src/hands.py)。[run.py](../src/run.py) 先二分查找属于哪段，再选这个模块对应的函数。
2. [clocks.py](../src/clocks.py) 把全片时间换成段内时间。第 15 段没有额外变速，F7695 在这段中已经过去 451 帧。工程师从 F7631 接棒，因此按键动作已走过 64 帧，约 1.067 秒。
3. [contact_rack.py](../src/contact_rack.py) 计算按钮面和指尖球心，调用角色及机房的绘制函数。[gloveforms.py](../src/gloveforms.py) 分别绘制手套背部、掌心远侧的大拇指和弯曲的三指。
4. [forge.py](../src/forge.py) 将各级变换作用到模型，按材质、网格、贴字组织绘制。重复的机械件可烘焙一次再实例化。场景内的视差由真实的几何位置与摄影机投影产生。
5. [produce.py](../src/produce.py) 按曝光区间计算子采样数。正式输出默认 6 次时间采样，平缓段 4 次，快速段 8 次。190 度快门内的时间被裁到剪辑边界，下一镜不会提前混进来。
6. 读回帧缓冲，按帧号叠加胶印颗粒。FFmpeg 将底部起始的 RGB 行翻转并转为 BT.709、YUV 4:2:0。各段独立编码，最后将画面与按采样点截取的一条音轨合成。

## 怎样改一个场景

| 目标 | 推荐入口 | 复查 |
| --- | --- | --- |
| 全片色板 | 先改 [palette.json](../data/palette.json) 的颜色值，键名和顺序须与 [pigment.py](../src/pigment.py) 一致 | 手套高光、字幕与红蓝阵营的明度差 |
| 翻牌顺序 | [moves.py](../src/moves.py) 与 [rank_motion.json](../data/rank_motion.json) | 牌面顺序、同分、翻到半程时的字与上下半牌 |
| 时间和相机 | [clocks.py](../src/clocks.py)、[sky_track.py](../src/sky_track.py)、[lens.py](../src/lab/lens.py) | 连续帧里的速度方向、机身相对偏移与剪辑边界 |
| 角色与手臂 | [people.py](../src/people.py)、[exchange.py](../src/exchange.py)、[hands.py](../src/hands.py) | 手腕是否仍在袖口内，退镜时下方另一只手是否露出 |
| 片尾字牌 | [typeplates.py](../tools/typeplates.py)、[assembly.py](../src/lab/assembly.py) | 闭合后的字形孔洞、分件数量、支撑位置和相邻字牌间距 |

动手前保留一帧基线。只想看同一段的新效果时，命令如下。

```bash
python launcher.py hd --only 15 --dest renders/hands-a.mp4
python launcher.py frames 128.1 128.18333 128.3
python launcher.py hd --only 15 --redo --dest renders/hands-b.mp4
```

`--only` 按全片顺序选择章节。多个不相邻章节的画面和对应音频会按所选区间拼接。`check` 默认检查完整影片。编码节选时请用实际选中帧数核对，不要拿整片的时长去判断它。

## 环境与常见问题

- **Python 版本不匹配。** 先用 `python -V` 确认当前解释器。Windows 的 `Rerender.cmd` 会优先使用项目中的虚拟环境。双击默认启动全片，首轮试跑建议在命令行使用 `python launcher.py demo`。
- **缺少 FFmpeg。** 从 [FFmpeg 下载页](https://ffmpeg.org/download.html) 选取支持 libx264 和 AAC 的发行版，把 ffmpeg 与 ffprobe 放进 PATH 或工程的 `cache/bin/`。再次运行 `python launcher.py doctor`。
- **没有可用的 OpenGL 上下文。** 确认当前桌面会话和驱动支持 OpenGL 3.3。远程桌面、没有显示服务的服务器和虚拟机可能使用不同的显卡。未在这些环境中做兼容承诺。
- **挤出文字缺图。** 动态字模会写入 `cache/type/`。请保持工程文件夹可写。如果替换字库，先把旧的 `cache/type/` 改名备份，再用 `--redo` 重画。原片已烘焙的字牌需另行运行 `typeplates`。
- **空间预算。** 本次实测成片与分段缓存合计约 1.4 GB，另需编码临时文件与 Python 依赖。建议预留约 4 GB。运行时间依赖显卡、处理器、采样率和场景复杂度。
- **检查某段是否重用。** 输出中的 `reuse` 表示片段签名匹配。`RENDER` 表示开始实际绘制。仅替换本地配乐不需要重画所有镜头，再执行一次 `hd` 即可重新合成。

[回到项目首页](../README.md) · [分镜表](timeline.md)
