# 用连铸的数量讲年代

[iron.json](../../data/iron.json) · [ironage.py](../../src/ironage.py) · [iron_yard.py](../../src/iron_yard.py) · [steel.py](../../src/steel.py)

## 可复制的提示词

~~~text
以 data/iron.json 为准，把相同吨位的钢坯当作画面计量单位。检查 1949 年起点、两国年表第一次交汇和中国粗钢产量首次超过一亿吨时的三个构图。在每个年份，牌面年度、标尺、已铸钢坯与画面引用的单位必须一致。

保留工人和起重机的正常机械动作。只让传送带、堆场和空间透视表现产量扩张。给出全景里重复部件如何复用同一份网格的示例。
~~~

## 运行

~~~bash
python launcher.py hd --only 07
~~~

## 看什么

核对 77 年记录，检查美国早期短吨换算。复用镜头运动时避免用随机数改变设备摆放。

[回到练习目录](../README.md)　[查看分镜](../../docs/timeline.md)
