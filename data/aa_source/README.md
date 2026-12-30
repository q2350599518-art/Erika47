# 《追赶》片头榜单核对记录

2026 年 12 月 29 日 11:24:45（北京时间）取得 [Artificial Analysis 官方榜单](https://artificialanalysis.ai/leaderboards/models)。画面日期是取得快照的日期，榜单本身随时可能更新。

## 截取范围

采用默认的 Current 状态，Weights、Size、Price、Reasoning 均为 All。保留页面初次加载时的折叠行，只取 Artificial Analysis Intelligence Index 一列。217 行中有 43 行提供了该指标，前 35 行上屏。独立读取官方页面文本与原始响应，两者在全部 43 个有分行上的开发者、完整名称及显示分数完全一致。旧榜历史画面的 Arena 分不参与本榜计算。

每个折叠行代表一个版本。页面数据含 320 种配置，含 105 个有分配置。未将同一型号的多个推理档位拆成多行。快照没有 GPT-Ada，不对它估分。

## 排序、整数和版本名称

原表没有单列名次。片中的编号就是原表从上到下的行序。直接照录官方显示整数，核对时另外读取同页公开数据中的 intelligenceIndex 原始精度。所有有分行的原始值都严格递减，没有精确同分。第 4、5 行都显示 59，其原始值分别约为 59.3904、59.3084。截止位置如下。

| 原表行序 | 完整名称 | 画面显示分 | AA 原始指数 |
|---|---|---|---|
| 34 | Mistral Large 4 High | 24 | 24.4039183130241 |
| 35 | GPT-6 Luna Max | 24 | 24.3862418614957 |
| 36 | Qwen4 35B A3B Xhigh | 24 | 23.9683373004586 |

保留版本号和推理档位。三处 Claude 的「Max, Default Fallback」在画面显示为「Max」。完整配置保存在 `top35.csv` 的 `source_model` 列。分数和行序未变动。

## 国家配色

采用 AA [趋势页](https://artificialanalysis.ai/trends)和榜内模型详情页的 `creator.country`。第 19 行 Subquadratic 的 AA 字段为空，按[厂商发布说明中的美国归属](https://subq.ai/subq-savant-1-5)补足。这个补充只影响色彩。35 个翻板中，美国蓝色 20 个，中国红色 12 个，法国中性色 3 个。各国计数仅描述本次取景的行数。

## 公开包的范围

公开版只保留上屏 35 行、来源信息、审计与导入代码。原始网页、未采用的行、模型全量响应和下载的图标没有随包发布。运行 python launcher.py audit 检查片内名次与这个截面的对应关系。若自行更新数据，请另存工作副本，结合 extract.py 的说明校对页面结构和字段。
