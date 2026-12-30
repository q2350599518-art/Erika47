# 让通电一层层传到城市

[power.json](../../data/power.json) · [powerline.py](../../src/powerline.py) · [power_country.py](../../src/power_country.py) · [power_apron.py](../../src/power_apron.py)

## 可复制的提示词

~~~text
从上一段钢坯的排列关系过渡到灯阵。在 data/power.json 中找到每盏灯代表的发电量，先安排电站、变压器、输电塔，再安排城市灯光响应。用一种明确的传播方向把这些部件连起来。

保留统一标尺和年份。让镜头停稳时仍有车流、生产设备与电流在动。请给出发电量超过对方前一年的帧、当年的帧和最后一年的帧。
~~~

## 运行

~~~bash
python launcher.py hd --only 08
~~~

## 看什么

片内单位为每盏 20 TWh。比较的量是年度总发电量，避免把单位写成装机容量。

[回到练习目录](../README.md)　[查看分镜](../../docs/timeline.md)
