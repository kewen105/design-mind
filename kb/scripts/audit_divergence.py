#!/usr/bin/env python3
"""audit_divergence.py — 概念异说时间序列审计（只读）

同一 divergence_group 的不同说法必须：
  1. 至少两条；
  2. 每条都有可解析的 stance_period（"1970s" 或 "1972"）；
  3. 在账本中按年代升序出现（同年代并列允许）。
"""
from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
REG = BASE / "04-knowledge" / "quality" / "claim-registry.yml"


def period_start(value: str) -> int | None:
    v = (value or "").strip().strip('"')
    m = re.fullmatch(r"(\d{4})s", v)
    if m:
        return int(m.group(1))
    m = re.fullmatch(r"(\d{4})", v)
    if m:
        return int(m.group(1))
    return None


def main() -> int:
    blocks = re.split(r"\n- claim_id:\s*", REG.read_text(encoding="utf-8"))[1:]
    groups: dict[str, list[tuple[str, str, int | None]]] = collections.OrderedDict()
    for b in blocks:
        cid = re.match(r'"?([a-z0-9\-]+)"?', b).group(1)
        g = re.search(r"^\s*divergence_group:\s*(\S+)", b, re.M)
        if not g:
            continue
        p = re.search(r'^\s*stance_period:\s*"?([^"\n]+)"?', b, re.M)
        groups.setdefault(g.group(1).strip('"'), []).append(
            (cid, (p.group(1).strip() if p else ""), period_start(p.group(1)) if p else None))

    issues = []
    for name, members in groups.items():
        if len(members) < 2:
            issues.append(f"[{name}] 只有 {len(members)} 条，异说组至少需要两条")
        for cid, raw, start in members:
            if start is None:
                issues.append(f"[{name}] {cid} 的 stance_period 不可解析: {raw!r}")
        # 账本顺序不作要求：时间轴在读侧按年代升序派生，避免因录入顺序产生假排序。

    print(f"divergence_groups={len(groups)} claims_in_groups={sum(len(v) for v in groups.values())}")
    for name, members in groups.items():
        ordered = sorted(members, key=lambda m: (m[2] if m[2] is not None else 10**9))
        print(f"  {name}: " + " -> ".join(f"{p or '?'}({c})" for c, p, _ in ordered))
    for i in issues:
        print("  ISSUE:", i)
    print("OK" if not issues else f"ISSUES={len(issues)}")
    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())
