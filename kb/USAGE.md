# 使用说明（工业设计阅读知识库）

本库已从「信息图表史」模板迁移并适配为**工业设计理论与实践**的阅读型知识蒸馏系统。当前为空库起步：规则、脚本、目录、页面都已就绪，但没有任何书目被摄入。



***

## 一、环境（已经装好）



* Python 环境：项目内 `.venv`（PyYAML 6.0.4、pytest 9.2.0）

* 运行脚本统一用：`.\.venv\Scripts\python.exe`

* 校验基线：250 个测试通过、18 个 Skill 契约一致、规则漂移 0

刷新派生文件与健康快照（值变化后跑一次）：



```
.\.venv\Scripts\python.exe scripts\build_knowledge_graph_data.py
.\.venv\Scripts\python.exe scripts\audit_repo.py --summary
.\.venv\Scripts\python.exe scripts\write_current_health.py
.\.venv\Scripts\python.exe scripts\build_output_gallery.py
```



***

## 二、目录怎么用



| 目录                        | 放什么                                                                              |
| ------------------------- | -------------------------------------------------------------------------------- |
| `01-domain/`              | 领域定义：五维 A–E、八类知识元语义、边界与演化规则                                                      |
| `02-sources/`             | 只读原始来源：书的 PDF/EPUB、章节材料、来源登记                                                     |
| `03-processing/`          | 摄入覆盖证明、章节跨度、语义单元、中间产物                                                            |
| `04-knowledge/units/`     | 八类知识元：persons /institutions/places /works/publications /terms/procedures /events |
| `04-knowledge/structure/` | 层级节点：domains /dimensions/themes /topics                                          |
| `04-knowledge/quality/`   | claim、relation、evidence、验证日志                                                     |
| `05-outputs/`             | 图谱页面、读书卡片、专题综述、导出物                                                               |
| `06-runtime/`             | 健康快照、候选索引、治理待办、运行批次                                                              |



***

## 三、一本书怎么走完整条链路



1. **放书**：把 PDF/EPUB 放到 `02-sources/<书-slug>/`，原件只读，不改不删。

2. **登记书目**：在 `02-sources/_catalog.md` 记一条书目身份（作者、版次、ISBN、页数），并在 `04-knowledge/units/publications/` 建一个 `publication` KU（如 `bauhaus-1919.md`）。一本书只登记一次。

3. **摄入（ingest）**：按 `.agents/skills/01-intake/ingest/SKILL.md` 走 `compact-v4`，产出章节跨度、semantic units 与覆盖证明到 `03-processing/`。**覆盖证明必须真实**：哪几章读了、哪几页跳过了，写明。

4. **候选与写回**：书中的人、作品、机构、概念、工艺各建 KU，先查重再建；作者原话与图表数据进 evidence 并带页码；你的推论标 `UNVERIFIED`，不要写成 claim。

5. **挂层级**：KU 通过 `topic_memberships` 挂到 Topic，Topic 归属 Theme，Theme 归属 A–E 某个维度。第一批 Theme 建议从 `01-domain/dimension-registry.md` 的「初始 Theme 候选」里选，够证据再落盘。

6. **验证**：需要写回证据时走 `collect → evidence JSONL → dry-run → scripts\verify_apply_evidence.py --apply`，失败不得记成功。

7. **出产物**：刷新 `build_knowledge_graph_data.py` 后打开 `05-outputs/knowledge-graph.html` 查看图谱；读书卡片与专题综述放 `05-outputs/drafts/`。



***

## 四、你要的三种产出怎么拿到



* **知识图谱网页**：`05-outputs/knowledge-graph.html`（本地 D3，离线可开，读取 `knowledge-graph-data.*`）。空库时显示空状态与本领域五维骨架。

* **读书笔记卡片**：按书输出到 `05-outputs/drafts/`，建议结构为「书目身份 / 研究问题 / 材料方法 / 核心概念 / 关键作品 / 可复用方法 / 存疑点」。卡片属于输出层，不写回 `04-knowledge/`。

* **专题检索问答**：走 `.agents/skills/07-output/` 下的 `query` 与 `compose`，跨书检索同一概念的不同表述，答案必须带 `doc_id` 与页码；检索出的新发现经 `retrospect` 才回到候选。



***

## 五、当前限制（重要）



1. 库里**没有**任何知识：0 书目、0 KU、0 claim、0 关系。页面上的 0 是真实值。

2. `05-outputs/knowledge-graph-2d.html` 是迁移前的源项目快照，带源项目文案，**仅作参考**，已用 manifest 冻结哈希。

3. 8 类 KU、A–E 五维、claim/relation 结构在脚本与测试里有硬编码，改这些要同步改规则、代码与测试，不能只改文字。

4. 客户端 Hook（`.codex/hooks.json`、`.claude/settings.json`）已改为本机 venv 绝对路径，但**是否生效取决于客户端是否加载并信任**；未验证前不得认为门禁已生效。

5. 尚未初始化 Git。要走单主线治理，需先 `git init` 并只保留 `main`；第一本书跑通后再建基线。