# 史论关系：类型、方向与判定

本文件是五组史论关系的落库契约，与 `.agents/skills/01-intake/ingest/references/relation-types.yml` 对齐。
**不新增类型**：五组语义均落在既有受控词表内，方向由 `inverse` 映射自动补全。

## 一、五组对应关系

| 课程用语 | 词表类型 | 方向 | 判定下限 |
|---|---|---|---|
| 师承／影响 | `influenced` / `influenced_by` | 影响者 → 被影响者 | 两处文本各有一句可引关联句，且能指认被吸收的具体方法 |
| 提出／阐释 | `introducer_of` / `introduced_by` | 提出者 → 概念 | 提出者与概念的首次系统表述出现在同一论述单元；后续阐释不算提出 |
| 著录／引证 | `cites` / `cited_by` | 引用者 → 被引文本 | 存在可指认的转引句或书目著录行；仅"同主题"不算 |
| 演变／转化 | `predecessor_of` / `successor_of`；`derived_from` | 前身 → 后继 | 形制或制度在条件变化后被再设计，且前后可对照 |
| 批评／回应 | `commentary_by` / `commentator_on` | 被评述者 ← 评述者（`commentator_on` 从评述者出发） | 有明确对立主张或评述文本，能引原句 |

## 二、通用要求

1. 每条关系必须挂 `claim_id`，claim 必须已有 `source_span`；链条为 relation → claim → source_span，任一环缺失即退回。
2. `confidence` 一律 `medium`：本库为单源二手，史论关系不做"高"标注。
3. `relation_source` 一律 `explicit`：由规则推断的关系不得进入本组。
4. 一条关系只表达一种语义；同时存在"影响"与"批评"的，分两条记，不合并。

## 三、当前落库（2026-12-07）

| 组 | 条数 | 类型分布 |
|---|---|---|
| 师承／影响 | 10 | influenced 5、influenced_by 5 |
| 提出／阐释 | 16 | introducer_of 8、introduced_by 8 |
| 演变／转化 | 14 | predecessor_of 5、successor_of 5、derived_from 2、source_of 2 |
| 批评／回应 | 4 | commentary_by 2、commentator_on 2 |
| 著录／引证 | 0 | 库内 16 条出版物均为史料节点，书与书之间的直接引用句尚未入库 |

合计 44 条，占全库 6246 条关系的 0.7%。

## 四、示例（可直接回书）

- 拉斯金 → 莫里斯：`c-ruskin-morris-programme`，p66–p80，纲领被化为红屋、莫里斯公司与凯尔姆斯科特出版社的实践。
- 拉姆斯 → 好设计十原则：`c-rams-ten-principles`，p26–p27。
- 拉姆斯 → 有计划废止制（评述）：`c-rams-ten-principles-braun`，p253–p254，「设计的罪恶」。
- 国际主义 → 后现代主义：`c-postmodern-vs-international`，p288–p290。
- 乌尔姆 → 布劳恩：`c-ulm-braun-model`，p246–p253。

## 五、退回标准

出现下列任一情形，关系退回候选、不入索引：

1. 只能证明"同处一时一地"，不能证明影响方向。
2. 依据句来自他人转述而未见原文（应记为 `cites`，不得记为 `influenced`）。
3. 同一 claim 同时被两条关系引用且语义互相排斥（异说须并列，不得择一）。
