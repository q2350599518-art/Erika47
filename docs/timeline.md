# 分镜与源文件

以播放时间为准，帧号从 0 起。表中最后一帧包含在本段内，timeline.json 的 end 值则指向下一段的第一帧。图像全部从公开版 1080P60 渲染中抽取。

[制作手册](index.html) · [按问题选提示词](../prompts/README.md) · [手部细读](hand-study.md)

| 段 | 画面 | 时间与帧 | 入口 |
| --- | --- | --- | --- |
| 01 | [翻牌机](images/shot-01.jpg) | 00:00.000 – 00:22.100<br>F0–1325 | [motor.scene](../src/motor.py) |
| 02 | [算力尺](images/shot-02.jpg) | 00:22.100 – 00:26.583<br>F1326–1594 | [compute.machine](../src/compute.py) |
| 03 | [方阵](images/shot-03.jpg) | 00:26.583 – 00:34.100<br>F1595–2045 | [fieldroom.scene](../src/fieldroom.py) |
| 04 | [闸门](images/shot-04.jpg) | 00:34.100 – 00:37.800<br>F2046–2267 | [barrier.gate](../src/barrier.py) |
| 05 | [单卡标尺](images/shot-05.jpg) | 00:37.800 – 00:45.800<br>F2268–2747 | [calibre.scene](../src/calibre.py) |
| 06 | [穿过铁字](images/shot-06.jpg) | 00:45.800 – 00:49.800<br>F2748–2987 | [passage.scene](../src/passage.py) |
| 07 | [钢铁](images/shot-07.jpg) | 00:49.800 – 01:07.800<br>F2988–4067 | [ironage.scene](../src/ironage.py) |
| 08 | [电力](images/shot-08.jpg) | 01:07.800 – 01:25.800<br>F4068–5147 | [powerline.scene](../src/powerline.py) |
| 09 | [八机入云](images/shot-09.jpg) | 01:25.800 – 01:51.800<br>F5148–6707 | [skyward.scene](../src/skyward.py) |
| 10 | [回看榜单](images/shot-10.jpg) | 01:51.800 – 01:53.617<br>F6708–6816 | [motor.recall](../src/motor.py) |
| 11 | [回看方阵](images/shot-11.jpg) | 01:53.617 – 01:55.050<br>F6817–6902 | [fieldroom.recall](../src/fieldroom.py) |
| 12 | [回看标尺](images/shot-12.jpg) | 01:55.050 – 01:56.600<br>F6903–6995 | [calibre.recall](../src/calibre.py) |
| 13 | [回看闸门](images/shot-13.jpg) | 01:56.600 – 01:57.650<br>F6996–7058 | [barrier.recall](../src/barrier.py) |
| 14 | [蓝色平台](images/shot-14.jpg) | 01:57.650 – 02:00.733<br>F7059–7243 | [coda.scene](../src/coda.py) |
| 15 | [四代人的手](images/shot-15.jpg) | 02:00.733 – 02:09.333<br>F7244–7759 | [hands.scene](../src/hands.py) |
| 16 | [红色平台](images/shot-16.jpg) | 02:09.333 – 02:12.433<br>F7760–7945 | [coda.scene](../src/coda.py) |
| 17 | [工业再亮起](images/shot-17.jpg) | 02:12.433 – 02:15.067<br>F7946–8103 | [relight.scene](../src/relight.py) |
| 18 | [仍在追赶](images/shot-18.jpg) | 02:15.067 – 02:27.500<br>F8104–8849 | [coda.finale](../src/coda.py) |

## 01　翻牌机

![翻牌机 F500](images/shot-01.jpg)

把时间装进一排机械翻板。翻面时换内容，翻到正面后给观众读完一行的时间。历史 Arena 截面与结尾的 AA 快照分开呈现。

**观察点**　翻牌轴和字面共用焦点，停稳后再核对长模型名称。

[主入口](../src/motor.py) · [flip.py](../src/flip.py) · [rank_motion.json](../data/rank_motion.json) · [练习 02](../prompts/recipes/02-board.md)

~~~bash
python launcher.py frames 8.33333 --w 1920
~~~

## 02　算力尺

![算力尺 F1509](images/shot-02.jpg)

两侧横条从中轴向外延伸。每家团队的条长来自同一单位下的估计值，左右两组共享同一把刻度。

**观察点**　把时间拨到 25 秒，核对画面单位和统计时点。

[主入口](../src/compute.py) · [teams.json](../data/teams.json) · [blocks.py](../src/blocks.py) · [练习 03](../prompts/recipes/03-compute.md)

~~~bash
python launcher.py frames 25.15000 --w 1920
~~~

## 03　方阵

![方阵 F1884](images/shot-03.jpg)

把抽象的等效卡数转成一排排实体机柜。一个方格代表一万个 B300 等效单位，镜头停住后观众可以自己数。

**观察点**　先看比较对象，再看总数。中国企业合计和 OpenAI 是片中的两个对象。

[主入口](../src/fieldroom.py) · [teams.json](../data/teams.json) · [blocks.py](../src/blocks.py) · [练习 03](../prompts/recipes/03-compute.md)

~~~bash
python launcher.py frames 31.40000 --w 1920
~~~

## 04　闸门

![闸门 F2155](images/shot-04.jpg)

限制两字安装在真正的闸门上。齿轮转动、闸门降落、插销闭合，带出生产线被截断的动作。

**观察点**　看字侧的黑色厚度能否随角度连续出现。

[主入口](../src/barrier.py) · [marks.py](../src/marks.py) · [control.json](../data/control.json) · [练习 03](../prompts/recipes/03-compute.md)

~~~bash
python launcher.py frames 35.91667 --w 1920
~~~

## 05　单卡标尺

![单卡标尺 F2612](images/shot-05.jpg)

将两种芯片放在同一把纵向标尺旁。读数比较的是片中所选精度下的理论峰值，单位从等效卡数换成 TFLOPS。

**观察点**　对照精度说明和标尺的零点，防止混用两种单位。

[主入口](../src/calibre.py) · [chips.json](../data/chips.json) · [flip.py](../src/flip.py) · [练习 03](../prompts/recipes/03-compute.md)

~~~bash
python launcher.py frames 43.53333 --w 1920
~~~

## 06　穿过铁字

![穿过铁字 F2835](images/shot-06.jpg)

两次冲压让诗句落在画面里。镜头沿着字形孔隙穿过去，黑色挤出侧壁变成下一段钢铁厂的入口。

**观察点**　先读完两行字，再留意中间一处负空间。

[主入口](../src/passage.py) · [cast_iron.py](../src/cast_iron.py) · [iron_type.npz](../assets/iron_type.npz) · [练习 04](../prompts/recipes/04-iron.md)

~~~bash
python launcher.py frames 47.25000 --w 1920
~~~

## 07　钢铁

![钢铁 F3660](images/shot-07.jpg)

将产量换算成可重复的钢坯，用相同单位铺开 1949 至 2025 年的年表。拉远后，单块钢坯汇成两座堆场。

**观察点**　在 1993 年交汇处，核对数字、面积和年份是否同步。

[主入口](../src/ironage.py) · [iron_yard.py](../src/iron_yard.py) · [iron.json](../data/iron.json) · [练习 05](../prompts/recipes/05-steel.md)

~~~bash
python launcher.py frames 61.00000 --w 1920
~~~

## 08　电力

![电力 F4577](images/shot-08.jpg)

从厂房进入两座城市。发电量驱动灯阵，远景的电站、线路和街区按顺序亮起。

**观察点**　一盏灯对应 20 TWh。检查左右是否使用同一套换算。

[主入口](../src/powerline.py) · [power_country.py](../src/power_country.py) · [power.json](../data/power.json) · [练习 06](../prompts/recipes/06-grid.md)

~~~bash
python launcher.py frames 76.28333 --w 1920
~~~

## 09　八机入云

![八机入云 F5778](images/shot-09.jpg)

两组四机编队维持相对队形，按纵深先后进入云层。让云幕短暂填满画幅，再揭开另一架飞机。

**观察点**　跟踪一个机头相对僚机的位置，区分镜头移动与编队抖动。

[主入口](../src/skyward.py) · [sky_track.py](../src/sky_track.py) · [skyward.json](../data/skyward.json) · [练习 07](../prompts/recipes/07-sky.md)

~~~bash
python launcher.py frames 96.30000 --w 1920
~~~

## 10　回看榜单

![回看榜单 F6764](images/shot-10.jpg)

从天空回到具体的一行榜单。用相同的金属翻板和行号接回故事开头。

**观察点**　确认这一段使用 recall 入口。修改榜单须同时复看第 01 段。

[主入口](../src/motor.py) · [flip.py](../src/flip.py) · [aa.json](../data/aa.json) · [练习 02](../prompts/recipes/02-board.md)

~~~bash
python launcher.py frames 112.73333 --w 1920
~~~

## 11　回看方阵

![回看方阵 F6868](images/shot-11.jpg)

用短镜头重新看两座机柜阵列。熟悉的构图让观众在有限时间内认出统计对象。

**观察点**　比较这里与第 03 段的设备数量和标签。

[主入口](../src/fieldroom.py) · [teams.json](../data/teams.json) · [blocks.py](../src/blocks.py) · [练习 03](../prompts/recipes/03-compute.md)

~~~bash
python launcher.py frames 114.46667 --w 1920
~~~

## 12　回看标尺

![回看标尺 F6952](images/shot-12.jpg)

同一把尺再次出现。利用原来的构图保留两侧设备与读数的空间关系。

**观察点**　复查这一帧的单位、序号和比值。

[主入口](../src/calibre.py) · [chips.json](../data/chips.json) · [flip.py](../src/flip.py) · [练习 03](../prompts/recipes/03-compute.md)

~~~bash
python launcher.py frames 115.86667 --w 1920
~~~

## 13　回看闸门

![回看闸门 F7038](images/shot-13.jpg)

镜头掠过闸门，深色机械面挡过前景，把短促的回看送进片尾工业城。

**观察点**　在连续帧中判断遮挡是否自然，单帧可能只有局部文字。

[主入口](../src/barrier.py) · [marks.py](../src/marks.py) · [control.json](../data/control.json) · [练习 03](../prompts/recipes/03-compute.md)

~~~bash
python launcher.py frames 117.30000 --w 1920
~~~

## 14　蓝色平台

![蓝色平台 F7217](images/shot-14.jpg)

先沿电路板进入蓝色工业阵营。升起的侧台让出主平台，金属部件回到同一个装配中心。

**观察点**　观察主平台两侧的铭牌是否仍能读清。

[主入口](../src/coda.py) · [cores.py](../src/lab/cores.py) · [lens.py](../src/lab/lens.py) · [练习 09](../prompts/recipes/09-finale.md)

~~~bash
python launcher.py frames 120.28333 --w 1920
~~~

## 15　四代人的手

![四代人的手 F7695](images/shot-15.jpg)

炼钢工人、电力工人、飞行员先后握住操纵装置。工程师把同一方向的动作收束到指腹，按下服务器开关。

**观察点**　用 F7686、F7691 和 F7698 核对接触、压底与回弹。

[主入口](../src/hands.py) · [gloveforms.py](../src/gloveforms.py) · [contact_rack.py](../src/contact_rack.py) · [练习 08](../prompts/recipes/08-hands.md)

~~~bash
python launcher.py frames 128.25000 --w 1920
~~~

## 16　红色平台

![红色平台 F7912](images/shot-16.jpg)

红色阵营接通，从开关的局部动作过渡到整个算力平台。左右主台的尺寸用于叙事构图。

**观察点**　看芯片文字落座时，平台边角有没有盖住相邻铭牌。

[主入口](../src/coda.py) · [cores.py](../src/lab/cores.py) · [reveal.py](../src/lab/reveal.py) · [练习 09](../prompts/recipes/09-finale.md)

~~~bash
python launcher.py frames 131.86667 --w 1920
~~~

## 17　工业再亮起

![工业再亮起 F8060](images/shot-17.jpg)

让前面出现过的高炉、电网和机房再次通电。每次亮起都把视线送向下一处设备。

**观察点**　寻找电流经过钢铁厂与服务器通道时相同的画面方向。

[主入口](../src/relight.py) · [works.py](../src/works.py) · [powercity.py](../src/lab/powercity.py) · [练习 06](../prompts/recipes/06-grid.md)

~~~bash
python launcher.py frames 134.33333 --w 1920
~~~

## 18　仍在追赶

![仍在追赶 F8676](images/shot-18.jpg)

14 组模型字牌分批装配，摄影机后退，带出 6 座芯片平台、工厂、高铁与字幕。最后一段留给仍在运行的两座工业城市。

**观察点**　F8548 至 F8803 的持稳区间内，检查文字留白、旗帜特征、高铁运行与字幕位置。

[主入口](../src/coda.py) · [assembly.py](../src/lab/assembly.py) · [stage.py](../src/lab/stage.py) · [练习 09](../prompts/recipes/09-finale.md)

~~~bash
python launcher.py frames 144.60000 --w 1920
~~~
