# 公开版和原片有哪些差别

本仓库从《追赶》手部修正版整理而来。片头榜单、角色、机器、摄影机、定格时长与片尾排布沿用原工程。为了能在另一台电脑上运行，公开版把声音、字体和标志拆成了独立的输入。

| 项目 | 收到的内容 | 如何使用 |
| --- | --- | --- |
| 原配乐 | 不包含录音或原视频 | 缺少本地音源时，首次合成会生成 147.5 秒静音 PCM |
| 视觉节拍 | `assets/beat.npy` | 每帧 4 个标量，代表三个宽频段的相对强度和瞬态变化。只驱动画面，无法作为音轨播放 |
| 厂商标志 | 45 个由项目字体排出的名称、简称或字母遮罩 | 提供生成器，使用和原片相同的贴花、遮挡和挤出接口 |
| 远景装配 | 14 组文字字牌，共 109 个运动分件 | 模型名由文字笔画形成，沿用原片的机械运动与时间窗口 |
| 核心平台 | 汉字、英文与分件网格 | 中文切成 8 片与 4 片，英文分别按六个字母排印 |
| 数据引用 | 上屏数据、出处、校验值、处理脚本 | 不附完整网页抓取结果、原始图标下载和浏览器记录 |

## 自备配乐

在工程副本中使用你拥有合法使用权的本地音视频文件。下例从前 5 秒之后开始取第一条音轨。

```bash
python launcher.py audio "my-own-soundtrack.wav" --offset 5
python launcher.py hd
```

脚本会在 `local/score.wav` 存放 44.1 kHz、双声道、24 位 PCM，按片长截取，余下不足的时间补静音。第一次导入不会覆盖已有配乐。确认需要替换时用 `--replace`。禁止把本地配乐目录加入发布包。

使用 PowerShell 临时切回静音并保留私有配乐的方法如下。

```powershell
$env:CHASE_SILENT = "1"
python launcher.py hd --dest renders/silent.mp4
Remove-Item Env:CHASE_SILENT
```

默认保留原时间轴与画面节奏。不同时长的曲目不会自动把镜头重剪到新的重拍。[programme.py](../src/programme.py) 保存了原有按采样点取段和提取强度曲线的过程，只接受与当时文件指纹吻合的本机素材。输出放在私有目录，和普通的 `audio` 指令分开。

## 重做字牌

预计算遮罩和几何体已经随附，普通渲染无需这一步。修改前请在工程副本中工作。

```bash
python -m pip install -r requirements-tools.txt
python launcher.py typeplates
python launcher.py test
python launcher.py frames 135.7 138.75 144.6
```

打开 [tools/typeplates.py](../tools/typeplates.py)。`LABELS` 管理平面名称，`SPECS` 管理字牌上行、下行和分件数。修改文本时保留键名和分件数。部分动作按固定零件下标执行，更改数字时要同步更新 [assembly.py](../src/lab/assembly.py)。字体轮廓采用非零环绕填充，避免汉字重叠笔画被错误镂空。

## 原版持有者的独立复现

在已有授权且持有本片原工程的情况下，可把原有图形放回**独立的本地副本**。无需在公开仓库中覆盖文件。以下路径是示例。

```bash
python tools/private_edition.py "../OriginalProject" "../MyPrivateCopy"
```

程序校验 45 份遮罩、4 份片尾网格与配置、1 份核心平台网格的文件摘要。它只接收预先列明的输入，不运行来源目录中的代码。需要带入已获授权的原音轨时，额外指定 `--with-audio`。普通读者无需运行这条命令。对应文件、下载链接和第三方授权不由此仓库提供。

本机私有副本中的素材不得随公开仓库或网盘学习包一同上传。仓库保留的 `marks` 是原始矢量工程的制版入口，需要另备完整、兼容的矢量集。只有公开版输入时应使用 `typeplates`。

[原片素材指纹](original-assets.json) · [第三方声明](../THIRD_PARTY.md) · [回到首页](../README.md)
