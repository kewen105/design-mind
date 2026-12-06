# Claim / Evidence 治理契约

claim 属于断言与证据层，不是 Knowledge Unit。claim 必须绑定来源跨度或保持
`needs_evidence`；脚本不得裁决 claim 真伪。

## Claim 类型

```text
factual_claim
interpretive_claim
synthetic_claim
evaluative_claim
contested_claim
historiographic_claim
```

## 当前 Evidence Envelope

```yaml
evidence_id: optional-on-collect        # apply 时如缺失则由输入与目标稳定派生
ku_path: 04-knowledge/units/<type>/<slug>.md
claim_id: optional
relation_id: optional
platform: string
source_type: string
source_authority: string
source_independence_group: string       # 共享生态使用同一组，例如 wikimedia
url: optional
source_span: optional
claim_scope: entity_identity_only | term_existence | event_identity_only | bibliographic_hint | basic_fact | bibliographic_fact | source_claim | domain_relevance | historiographic_claim | interpretive_claim | synthetic_claim | evaluative_claim | contested_claim
claim_target: string
match_quality: strong | medium | weak | none
match_score: number
verified_fields: []
conflicting_fields: []
blocking_reason: optional
recommended_changes: {}
reviewer: optional
notes: optional
```

`verification_level` 只使用 `L1`–`L7` 表示验证渠道级联；
`evidence_status` 使用 `unverified / source_backed / partially_verified /
externally_verified / model_supported`。两者不得再使用同名的两套枚举。

## 写回与日志

```text
collect -> evidence JSONL -> risk route -> dry-run -> atomic apply
```

- `verification-log.md` 只记录成功提交的 `evidence_id`、target、claim scope、verification level、outcome、reviewer 和 evidence file。
- blocked/failed 不进入成功日志，也不得把批次标记为 completed。
- Wikipedia 与 Wikidata 同属 `wikimedia`，不能互相充当独立第二来源。
- `confidence: high`、`consensus: confirmed` 和复杂 claim 的外部确认都需要 Agent 语义裁决；数量、QID 或脚本分数不授权晋升。
- `supports` 只绑定 evidence/claim；`supported_by` 只绑定 existing-KU 路径，不得混写。

confidence、consensus 与 claim scope 的执行裁决统一路由 `verify`，本文件不复制第二套阈值。

## Claim 挂载层级（attachment）

claim 有两种挂载层级，默认 `relation`：

```yaml
attachment: relation | topic      # 省略即 relation
topic_ref: topics/<slug>.md       # attachment: topic 时必填
```

- `attachment: relation`：该断言作为某条关系的证据存在，**必须被至少一条关系的
  `claim_id` 引用**。未被引用即为断链，应补关系或改判层级，不得靠新增
  `related_to` 凑数。
- `attachment: topic`：该断言是章节级／主题级的综合判断（例如「战后设计的两条制度化
  路径」），支撑的是 Topic 的叙述而非某一对节点之间的关系。**不要求**被关系引用，
  但必须给出存在的 `topic_ref`。
- 判定顺序：先问「这句话是否只对某一对节点的关系成立」。只有成立才挂 `relation`；
  对整节成立、对单条关系不成立的，挂 `topic`。
- `supported_by` 只写既有 KU 路径，路径必须真实存在（目录为复数 `units/works`、
  `units/events`、`units/procedures`、`units/publications`）。

审计入口：`scripts/audit_claim_attachment.py`（只读）。它同时检查 supported_by 路径、
topic_ref 是否存在，以及 relation 级断言是否真的被引用。层级标注不改变 confidence、
consensus 或 evidence_status。

## 概念异说（divergence）

同一概念的不同说法并列存放，不新建冲突类型，也不用平均化措辞掩盖分歧：

```yaml
divergence_group: good-design-criteria   # 同一概念的不同说法共享此键
stance_period: "1970s"                   # 说法成立的年代；能确证到年才写年份
```

- 呈现顺序按 `stance_period` 升序；年代相同则并列，不分高低。
- 年代指学说出生的时期，不是书籍出版年或录入时间。
- 组的裁决口径见 `reconcile/SKILL.md`「时间序列并列」；审计入口
  `scripts/audit_divergence.py`（只读），检查同组条数、年代可解析与顺序一致。
