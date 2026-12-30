# 复查八机入云时的抖动

[skyward.json](../../data/skyward.json) · [sky_track.py](../../src/sky_track.py) · [sky_hulls.py](../../src/sky_hulls.py) · [sky_verify.py](../../src/sky_verify.py)

## 可复制的提示词

~~~text
检查第 09 段八架飞机的世界坐标与投影轨迹。先区分编队整体平移、镜头跟随和单个机体的相对运动。八架飞机共用一条平滑的前进轨迹，把队形偏移放在同一父变换中，去掉凭空叠加的细碎抖动。

从可见位置连续跟踪机头、近侧机翼与远侧机翼。核对相邻帧位移，保留原来的入云顺序和出云时点。只改能用轨迹或连帧证实的问题。
~~~

## 运行

~~~bash
python launcher.py audit
~~~

## 看什么

导出 01:36 至 01:39 的连续画面，复查是否倒退、突然变焦或同一机体闪现两次。执行几何检查后再看正常速度回放。

[回到练习目录](../README.md)　[查看分镜](../../docs/timeline.md)
