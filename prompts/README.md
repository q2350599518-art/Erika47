# 制作提示词

第一部分适合回溯导演决策。第二部分可以复制到新会话中做一次局部练习。先选定一段，开一个工程副本，再读对应提示词。

## 当时怎样提出要求

前后版本有意保留矛盾。40 秒样片、86 秒构想、早期 4K 交付和临时旁白都属于历史阶段。当前运行参数以 [timeline.json](../timeline.json) 和 [README](../README.md) 为准。档案中的命令属于当时情境，不会被任何脚本执行。

| 顺序 | 提示词 | 当时解决的问题 |
| --- | --- | --- |
| 01 | [初始目标与前 40 秒](original/01-first-forty.txt) | 研究叙事方向和参考链接。初版想法仍含临时配音。 |
| 02 | [纯代码样片](original/02-compute-race.txt) | 明确无旁白，开始用几何体、数据和镜头来承载信息。 |
| 03 | [正式定名《追赶》](original/03-chasing.txt) | 确立从人工智能回到工业历史的结构。86 秒是当时的预算。 |
| 04 | [导演级重构](original/04-rebuild.txt) | 统一暖纸、朱红和群青，引入空间层次与对照。 |
| 05 | [第三轮修改](original/05-third-cut.txt) | 调整数据展示、开场和历史段落。 |
| 06 | [单独验证片尾](original/06-finale.txt) | 拆出芯片、模型和镜头三条线。此时是 12 组模型，最终扩展到 14 组。 |
| 07 | [从样片走向整片](original/07-full-film.txt) | 批准片尾后恢复全片制作，早期交付要求已被后续调整。 |
| 08 | [导演剪辑](original/08-director-cut.txt) | 重排钢铁、电力、航空和回到当下的关系。文中保留了当时的论证与修订建议。 |
| 09 | [最终精修](original/09-final-polish.txt) | 处理榜单、诗句转场、服务器动作与新增的两块字牌。 |
| 10 | [并行分工](original/10-collaboration.txt) | 整理独立模块、合并与验收。并发数量受当时机器与工具限制。 |
| 11 | [看过片子之后](original/11-notes.md) | 短反馈与修订决定，包含稳镜、分辨率和拇指问题。 |

01–05 和 07–09 来自作者保存的 8 份长稿。03、04 隐去了本地配乐文件名。06、10 取自聊天里的完整任务要求，移除了聊天显示用的行尾转义符。11 是短反馈选段与后补解说。字幕、历史数据和参考链接均保留其写作时点。

## 从一个镜头开始

这些练习为本次公开整理时新写，按最终工程反推。可直接复制每页的文本框，先预览和检查，再决定是否合并。

| 练习 | 打开哪些文件 |
| --- | --- |
| [01　从片尾的一只手反推整部片](recipes/01-direct.md) | [timeline.json](../timeline.json) · [run.py](../src/run.py) · [clocks.py](../src/clocks.py) |
| [02　让翻牌动作解释名次变化](recipes/02-board.md) | [arena.json](../data/arena.json) · [aa.json](../data/aa.json) · [motor.py](../src/motor.py) · [flip.py](../src/flip.py) |
| [03　让每根柱子和每个方块都能复算](recipes/03-compute.md) | [teams.json](../data/teams.json) · [chips.json](../data/chips.json) · [compute.py](../src/compute.py) · [fieldroom.py](../src/fieldroom.py) · [calibre.py](../src/calibre.py) |
| [04　从“铁”字的空隙进入高炉](recipes/04-iron.md) | [passage.py](../src/passage.py) · [cast_iron.py](../src/cast_iron.py) · [ironage.py](../src/ironage.py) |
| [05　用连铸的数量讲年代](recipes/05-steel.md) | [iron.json](../data/iron.json) · [ironage.py](../src/ironage.py) · [iron_yard.py](../src/iron_yard.py) · [steel.py](../src/steel.py) |
| [06　让通电一层层传到城市](recipes/06-grid.md) | [power.json](../data/power.json) · [powerline.py](../src/powerline.py) · [power_country.py](../src/power_country.py) · [power_apron.py](../src/power_apron.py) |
| [07　复查八机入云时的抖动](recipes/07-sky.md) | [skyward.json](../data/skyward.json) · [sky_track.py](../src/sky_track.py) · [sky_hulls.py](../src/sky_hulls.py) · [sky_verify.py](../src/sky_verify.py) |
| [08　把握杆和按键画成两种手势](recipes/08-hands.md) | [gloveforms.py](../src/gloveforms.py) · [hands.py](../src/hands.py) · [contact_rack.py](../src/contact_rack.py) |
| [09　用机械字牌重做最后的全景](recipes/09-finale.md) | [typeplates.py](../tools/typeplates.py) · [assembly.py](../src/lab/assembly.py) · [cores.py](../src/lab/cores.py) · [stage.py](../src/lab/stage.py) |
| [10　把一次局部改动验收到可交付](recipes/10-release.md) | [produce.py](../src/produce.py) · [verify.py](../src/verify.py) · [audit.py](../src/audit.py) · [smoke.py](../tests/smoke.py) |
