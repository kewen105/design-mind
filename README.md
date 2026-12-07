# design-mind · 设计史论知识库

把四部设计史论著作逐页读成可检索的知识元：每个术语、人物、作品、机构、事件都带原文页码与核验记录，挂在 `Domain → Dimension → Theme → Topic → KU` 的统一层级下，并以知识图谱与概念表两种视图对外呈现。

面向《设计史论》课程考核的两项任务（知识库建设报告 / 专题史论论文）建成，检索专题为「标准化与现代产品体系（1907—1945）」。

## 在线入口（GitHub Pages）

| 入口 | 地址 | 说明 |
|---|---|---|
| 知识库首页 | https://kewen105.github.io/design-mind/ | 四大入口与规模概览 |
| 知识图谱 | https://kewen105.github.io/design-mind/knowledge-graph.html | 1353 节点，可按类型筛选、点节点看定义与出处 |
| 概念表 | https://kewen105.github.io/design-mind/concept-table.html | 1031 条术语型知识元，可搜索、按 Theme 过滤 |
| 知识元索引 | https://kewen105.github.io/design-mind/knowledge/index.html | 全部 1353 条，按术语／人物／作品／机构／事件分类，逐条附页码 |
| 层级总览 | https://kewen105.github.io/design-mind/knowledge/hierarchy/ | Domain → Dimension → Theme → Topic → KU 的落盘结构 |
| 人物索引 | https://kewen105.github.io/design-mind/person-index.html | 150 位人物及其关联作品、机构 |

单元页格式为 `knowledge/units/<type>/<id>.html`，例如第 37 章标准化单元：
https://kewen105.github.io/design-mind/knowledge/units/terms/ch37-standardisation.html

## 规模（截至 2026-12-07）

| 指标 | 数量 |
|---|---|
| 知识元 | **1353**（术语 1031 / 人物 150 / 作品 75 / 机构 55 / 事件 24 / 出版物 16 / 程序 2） |
| 带出处断言（claim） | **1063** |
| 知识关系（relation） | **6246**（显式 4329 / 规则推断 1897） |
| 主题层级 | Theme 12、Topic 74 |
| 图谱可视化连线 | 1760（渲染子集，全量见 `kb/04-knowledge/quality/relation-index.yml`） |
| 译文对照条目 | 1327 |

以上数字不是估计值：README 里的每个数都能用文件数或表头 `total` 复算，方法见 [VERIFY.md](VERIFY.md)。

## 仓库结构

```text
docs/              GitHub Pages 站点（首页、图谱、概念表、索引、1353 个单元页）
kb/                知识蒸馏工作流与落盘数据
  ├─ 02-sources/         原书阅读笔记与自审表（含 ch37 逐条核验记录）
  ├─ 03-processing/      抽取过程中的中间产物
  ├─ 04-knowledge/       units（知识元）/ structure（层级）/ quality（claim 与 relation 登记）
  ├─ 06-runtime/         运行状态、批次记录与治理待办
  └─ scripts/            校验、审计与派生视图脚本
读书笔记/          逐节阅读笔记与全书卡片
```

> 原书扫描件（4 部著作的 PDF，合计约 338 MB）因版权不入本仓库，只存本机；`.gitignore` 已排除 `*.pdf`。仓库内保留的是逐页阅读笔记、自审表与页码引用，足以复核每一条断言的出处。

## 核验

想核这 1353、1063、6246 三个数，看 [VERIFY.md](VERIFY.md)：里面给了具体文件路径与命令，一分钟能跑完。

- 关系全量：`kb/04-knowledge/quality/relation-index.yml`（表头 `# total: 6246`）
- 断言全量：`kb/04-knowledge/quality/claim-registry.yml`（表头 `# total: 1063`）
- 逐条核验记录：`kb/02-sources/2026-world-design-history/self-audit.md`（第 37 章 131 条，末行「一致 131/131」）

## 书目

| 著作 | 说明 |
|---|---|
| 马格林《世界设计史》第 1 卷、第 2 卷 | 汪芸译，江苏凤凰美术出版社 2020；知识库主干，第 2 卷正文 p001–p1019（47 个分章 PDF） |
| 王受之《世界现代设计史》第 2 版 | 中国青年出版社；中文语境的设计史分期与人物谱系，498 页扫描件，正文至书内 p461 |
| 胡海权《工业设计应用人机工程学》 | 2012；工程规范话语的对照文本，145 页扫描件 |
| 原研哉《设计中的设计》 | 朱锷译，山东人民出版社 2006；阅读笔记来源，不计入本库知识元 |

> 上述 PDF 均未上传，仓库只留笔记、自审与页码。若需核对原文，请自备正版实体书或电子版，按条目里的 `source_span` 页码翻检。

## 读书笔记

- [`读书笔记/设计中的设计-阅读笔记.md`](读书笔记/设计中的设计-阅读笔记.md) —— 逐节笔记，覆盖 p5–p211
- [`读书笔记/设计中的设计-全书卡片.md`](读书笔记/设计中的设计-全书卡片.md) —— 全书一页纸摘要
- [`读书笔记/世界现代设计史-阅读笔记.md`](读书笔记/世界现代设计史-阅读笔记.md) —— 王受之第 2 版笔记，覆盖 p32–p461

## 边界

- 全部为二手著作，无档案、手稿、专利或厂商样本；单源条目在 `confidence` 与 `limits` 字段中如实标注，未做外部交叉核对。
- 图谱页只渲染 1760 条连线，是可视化取舍，不代表关系总量；总量以 `relation-index.yml` 为准。
- 图像与纯视觉文化资料不著录，泛设计现象不收；边界依据写在报告「文献来源与数量」一节。

## 引用

内容为个人阅读整理，引用请回到原书页码。转载或引用请注明本仓库地址。
