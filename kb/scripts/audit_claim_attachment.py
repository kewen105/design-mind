#!/usr/bin/env python3
"""audit_claim_attachment.py — 断言挂载层级审计（只读）

claim 有两种挂载层级：
  attachment: relation  （默认）该断言作为某条关系的证据，必须被至少一条关系引用
  attachment: topic     该断言支撑某个 Topic 的叙述，不绑定单条关系，必须有 topic_ref

同时校验 supported_by 指向的单元路径是否存在。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
UNITS = BASE / "04-knowledge" / "units"
REG = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
TOPICS = BASE / "04-knowledge" / "structure" / "topics"


def main() -> int:
    text = REG.read_text(encoding="utf-8")
    blocks = re.split(r"\n- claim_id:\s*", text)[1:]

    cited = set()
    for f in sorted(UNITS.glob("*/*.md")):
        cited.update(re.findall(r"^\s*claim_id:\s*(\S+)", f.read_text(encoding="utf-8"), re.M))

    issues = {"missing_support_path": [], "topic_without_ref": [],
              "topic_ref_not_found": [], "relation_not_cited": [], "unknown_attachment": []}
    counts = {"relation": 0, "topic": 0}

    for b in blocks:
        cid = re.match(r'"?([a-z0-9\-]+)"?', b).group(1)
        att = re.search(r"^\s*attachment:\s*(\S+)", b, re.M)
        att = att.group(1).strip('"') if att else "relation"
        ref = re.search(r'^\s*topic_ref:\s*"?([^"\n]+)"?', b, re.M)
        if att not in counts:
            issues["unknown_attachment"].append((cid, att))
            continue
        counts[att] += 1
        for p in re.findall(r'-\s*"(04-knowledge/units/[^"]+)"', b):
            if not (BASE / p).exists():
                issues["missing_support_path"].append((cid, p))
        if att == "topic":
            if not ref:
                issues["topic_without_ref"].append(cid)
            elif not (TOPICS / Path(ref.group(1)).name).exists():
                issues["topic_ref_not_found"].append((cid, ref.group(1)))
        elif cid not in cited:
            issues["relation_not_cited"].append(cid)

    print(f"claims={len(blocks)} attachment(relation)={counts['relation']} attachment(topic)={counts['topic']}")
    total = sum(len(v) for v in issues.values())
    for k, v in issues.items():
        print(f"  {k}: {len(v)}")
        for item in v[:10]:
            print("    ", item)
    print("OK" if total == 0 else f"ISSUES={total}")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
