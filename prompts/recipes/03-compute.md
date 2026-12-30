# 让每根柱子和每个方块都能复算

[teams.json](../../data/teams.json) · [chips.json](../../data/chips.json) · [compute.py](../../src/compute.py) · [fieldroom.py](../../src/fieldroom.py) · [calibre.py](../../src/calibre.py)

## 可复制的提示词

~~~text
重建一次从算力榜到实体阵列的过渡。先把 data/teams.json 的统计日期、估计口径、单位和合计抄成核算表，再用同一单位切分左右阵列。把画面里的块数与数据逐项相乘，列出取整会产生的余数。

保留“中国企业”与“OpenAI”两个统计对象的完整标签。单卡比较使用另一把尺，先确认精度、稀疏假设和单位。不得用近景芯片平台的体积替代数据。给我一张两边同时能读数的静帧，以及从 JSON 计算到画面的代码位置。
~~~

## 运行

~~~bash
python launcher.py frames 24.8 31 43.5
~~~

## 看什么

若变更数据，同时校对标题、单位、刻度和回看镜头。本片的估计值需保留日期。

[回到练习目录](../README.md)　[查看分镜](../../docs/timeline.md)
