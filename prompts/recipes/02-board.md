# 让翻牌动作解释名次变化

[arena.json](../../data/arena.json) · [aa.json](../../data/aa.json) · [motor.py](../../src/motor.py) · [flip.py](../../src/flip.py)

## 可复制的提示词

~~~text
在工程副本里试改一处榜单翻牌。先对照 data/rank_motion.json，找出一次上升、一次下降和一行新入榜的记录。用同一个翻牌轴完成三种动作，给牌面足够时间停稳。

历史榜保留原来的历史截面，最后切到带日期的 Artificial Analysis 快照时，标题、分数单位与牌面同时换。把来源列、未取整分值、画面整数和名次分别核对。不要实时抓取或用两个排行榜的分数互相换算。保留国别色、字宽约束与已有镜位。
~~~

## 运行

~~~bash
python launcher.py hd --only 01 10
~~~

## 看什么

用榜内两条显示同一整数的记录检查次序。逐帧检查转轴附近有没有上下两张牌叠字。

[回到练习目录](../README.md)　[查看分镜](../../docs/timeline.md)
