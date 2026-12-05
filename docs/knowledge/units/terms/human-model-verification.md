---
title: 人体模型与计算机验证
name_en: "Human Model Verification"
term_original: "human model verification"
term_zh: "人体模型与计算机验证"
academic_translation_status: "working_zh"
type: term
sub_type: ergonomics_data
sources:
  - citation: "胡海权. 工业设计应用人机工程学[M]. 2012."
    location: "书内 p051–p054"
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
    scope_note: "本章不给建模软件与人体尺寸库；工具举例见第 3 章。"
tags: [二维关节模型, 三维人体模型, 座舱, 动态数据]
relations:
  - target: terms/virtual-human-model.md
    target_type: term
    relation_type: related_to
    claim_id: c-d3-model-limits
    note: "计算机人体模型是虚拟人模的验证用途"
    confidence: medium
    relation_source: explicit
  - target: terms/mock-up-model.md
    target_type: term
    relation_type: related_to
    claim_id: c-d3-model-limits
    note: "实体模型与用户实测仍是最高标准"
    confidence: medium
    relation_source: explicit
---

## 描述

用带关节的二维人体模型或计算机三维人体模型，检验产品尺度与人体活动范围、净空间是否匹配的验证手段。

## 核心内容

- 二维关节模型：把人体测量数据做成带关节的模型，放在同比例设计图上估算活动范围与净空间（p051）。
- 限度：两关节间连接长度即使正确，也未必代表关节运动的真正极限（p051）。
- 最有效：让用户直接在与实际产品完全相同的模型上模拟操作（p051）。
- 计算机模型：可检验汽车座舱高度、座椅与操纵动作，模拟骑车、操纵方向盘等行为（p054）。
- 优势：活动的人体模型在表现动态测量数据方面尤其方便有效（p054）。

## 在层级体系中的位置

- primary_dimension: D / primary_theme: D.3
- role_in_theme: data_anchor
- scope_note: 本章不给建模软件与人体尺寸库；工具举例见第 3 章。

## 相关知识元

- [virtual-human-model](../terms/virtual-human-model.md)
- [mock-up-model](../terms/mock-up-model.md)

## 验证状态

- evidence_status: source_backed
- limits: 单一教材来源（胡海权《工业设计应用人机工程学》2012），145 页扫描件经渲染＋OCR 读取；本章大量数据表在 OCR 中残缺，仅保留可核的概念、步骤与判据，未照录数值。
- no-data: GB 10000—88 各项的具体数值、表 5-1／5-2 的百分位数据、表 5-5 的衣着增量数值（OCR 残缺，须回查原书与标准原文）

## 参考文献

1. 胡海权. 工业设计应用人机工程学[M]. 2012.
2. GB 10000—88《中国成年人人体尺寸》（文中引用，未核原文）
