---
title: 百分位
name_en: "Percentile"
term_original: "percentile"
term_zh: "百分位"
academic_translation_status: "working_zh"
type: term
sub_type: ergonomics_data
sources:
  - citation: "胡海权. 工业设计应用人机工程学[M]. 2012."
    location: "书内 p047"
    evidence_ref:
      doc_id: "2026-hu-ergonomics-industry-design"
      source_file: "02-sources/2026-hu-ergonomics-industry-design/reading-notes.md"
      chapter_id: "ch5"
      chunk_id: null
created: 2026-12-05
updated: 2026-12-05
confidence: medium
consensus: tentative
source_count: 1
last_verified: 2026-12-05
review_due: 2027-06-05
version: 1
evidence_status: source_backed
primary_domain: industrial-design-theory-and-practice
secondary_domains: []
primary_dimension: D
primary_theme: D.3
role_in_theme: data_anchor
topic_memberships:
  - topic: topics/d3-5-anthropometric-data-in-design.md
    role: data_anchor
    primary: true
    scope_note: "本章不给各尺寸的百分位数值；数值见 GB 10000—88 与表 5-1／5-2（OCR 残缺）。"
tags: [百分位, 界限值, 第5百分位, 第95百分位]
relations:
  - target: terms/accommodation-range.md
    target_type: term
    relation_type: related_to
    claim_id: c-d3-percentile-reading
    note: "百分位是表达适应域的工具"
    confidence: medium
    relation_source: explicit
  - target: terms/standard-deviation.md
    target_type: term
    relation_type: related_to
    claim_id: c-d3-percentile-reading
    note: "标准差可反算百分位"
    confidence: medium
    relation_source: explicit
---

## 描述

用百分比表示分布横坐标位置的位置指标，是一个把总体分成「K% 等于或小于它、其余大于它」两部分的界限值。

## 核心内容

- 百分位是分布横坐标用百分比表示所得的位置，可表示适应域（p047）。
- 百分位数是位置指标与界限值，也是对应的测量值（p047）。
- 含义：有 K% 的测量值等于或小于它，有（100−K）% 大于它（p047）。
- 数据表惯例：一般提供男、女的第 5、50、95 百分位，偶尔给第 1、第 99 百分位与标准差（p047）。
- 缺失处理：可用平均值与标准差计算；缺某一百分位时可用第 5 与第 95 百分位的算术平均近似（p047）。

## 在层级体系中的位置

- primary_dimension: D / primary_theme: D.3
- role_in_theme: data_anchor
- scope_note: 本章不给各尺寸的百分位数值；数值见 GB 10000—88 与表 5-1／5-2（OCR 残缺）。

## 相关知识元

- [accommodation-range](../terms/accommodation-range.md)
- [standard-deviation](../terms/standard-deviation.md)

## 验证状态

- evidence_status: source_backed
- limits: 单一教材来源（胡海权《工业设计应用人机工程学》2012），145 页扫描件经渲染＋OCR 读取；本章大量数据表在 OCR 中残缺，仅保留可核的概念、步骤与判据，未照录数值。
- no-data: GB 10000—88 各项的具体数值、表 5-1／5-2 的百分位数据、表 5-5 的衣着增量数值（OCR 残缺，须回查原书与标准原文）

## 参考文献

1. 胡海权. 工业设计应用人机工程学[M]. 2012.
2. GB 10000—88《中国成年人人体尺寸》（文中引用，未核原文）
