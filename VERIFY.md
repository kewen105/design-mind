# 核验说明

本页给的是**可复算**路径：README 与课程报告里的每个规模数字，都能用下面几行命令从仓库文件本身数出来，不依赖任何截图或转述。命令在仓库根目录执行（PowerShell 语法，括号内给出 bash 等价写法）。

## 一分钟核验

```powershell
# 1) 知识元总数：1353
(Get-ChildItem kb/04-knowledge/units -Recurse -Filter *.md).Count
#    bash: find kb/04-knowledge/units -name '*.md' | wc -l

# 2) 按类型分布：术语 1031 / 人物 150 / 作品 75 / 机构 55 / 事件 24 / 出版物 16 / 程序 2
Get-ChildItem kb/04-knowledge/units -Directory |
  ForEach-Object { "{0} {1}" -f $_.Name, (Get-ChildItem $_.FullName -Recurse -Filter *.md).Count }

# 3) 带出处断言：1063
(Select-String kb/04-knowledge/quality/claim-registry.yml -Pattern '^- claim_id:').Count
#    bash: grep -c '^- claim_id:' kb/04-knowledge/quality/claim-registry.yml

# 4) 知识关系：6246
(Select-String kb/04-knowledge/quality/relation-index.yml -Pattern '^- source:').Count
#    bash: grep -c '^- source:' kb/04-knowledge/quality/relation-index.yml

# 5) 图谱可视化连线：1760（JSON 里 links 的长度）
python -c "import json;d=json.load(open('docs/knowledge-graph-data.json',encoding='utf8'));print(len(d['nodes']),len(d['links']))"
```

两个 yml 的表头也自报总量，可与上面数出的条目数对照：`claim-registry.yml` 首行 `# total: 1063`，`relation-index.yml` 第三行 `# total: 6246`。

## 数字对不上的地方，先看这里

- **6246 与 1760 不是矛盾**。6246 是关系总量（`member_of`、`supports_claim`、`related_to` 等全部类型），1760 是图谱页实际渲染的连线数，属可视化取舍。报告里同时写了这两个数，正是为了不把渲染子集当总量。
- **关系来源分两类**：`explicit` 4329 条来自原文显式表述，`inferred_by_rule` 1897 条由规则推断（如层级挂载）。`relation-index.yml` 每条都写了 `evidence` 字段说明依据，可逐条查。
- **图谱节点 1353 = 知识元总数**，节点即单元，不存在额外实体。

## 逐条核验记录在哪

- 第 37 章（二战时期，p931–p1008）的 131 条单元逐条回查表：`kb/02-sources/2026-world-design-history/self-audit.md`，每条给出书内页码、PDF 页码、命中页与 `PASS`，末行是「一致 131/131」。
- 验证写回日志：`kb/04-knowledge/quality/verification-log.md`，口径写明只记录成功提交的批次，失败与 dry-run 不入表。
- 未验证队列（早期条目的遗留待核标记）：`kb/04-knowledge/quality/` 下的审计脚本产出，见 `kb/scripts/audit_unverified_queue.py`。

## 层级与分类

- 层级落盘：`kb/04-knowledge/structure/{domains,dimensions,themes,topics,hierarchy}`
- 字段契约：`kb/.agents/skills/01-intake/ingest/references/knowledge-unit-field-contract.md`
- 关系治理：`kb/.agents/skills/05-quality/lint/references/relation-governance.md`

## 一句话

数字来自文件，不来自叙述。任何一个数对不上，都是仓库或报告需要改，而不是口径可以解释过去。
