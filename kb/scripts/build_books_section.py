# -*- coding: utf-8 -*-
"""从 02-sources/_catalog.md 生成图谱页「书目」区，替换手写文案。

用法：python scripts/build_books_section.py
生成区域以 <!-- BOOKS-SECTION:START/END --> 标记包围，重复运行幂等。
"""
from __future__ import annotations

import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parents[1]
CATALOG = BASE / "02-sources" / "_catalog.md"
UNITS = BASE / "04-knowledge" / "units"
CLAIMS = BASE / "04-knowledge" / "quality" / "claim-registry.yml"
PAGE = BASE / "05-outputs" / "knowledge-graph.html"
START = "<!-- BOOKS-SECTION:START"
END = "<!-- BOOKS-SECTION:END -->"


def parse_catalog() -> list[dict]:
    rows = []
    for line in CATALOG.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| `2026-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        rows.append({
            "doc_id": cells[0].strip("`"),
            "title": cells[1],
            "lang": cells[2],
            "assets": cells[3],
            "coverage": cells[4],
        })
    return rows


def count_units() -> dict[str, int]:
    counts: dict[str, int] = {}
    for path in UNITS.rglob("*.md"):
        text = path.read_text(encoding="utf-8", errors="ignore")
        head = text.split("\n---", 1)[0]
        for doc in set(re.findall(r'doc_id:\s*"([^"]+)"', head)):
            counts[doc] = counts.get(doc, 0) + 1
    return counts


def count_claims() -> dict[str, int]:
    counts: dict[str, int] = {}
    text = CLAIMS.read_text(encoding="utf-8")
    for record in text.split("\n- claim_id:")[1:]:
        m = re.search(r'^\s{4}doc_id:\s*"([^"]+)"', record, re.M)
        if m:
            counts[m.group(1)] = counts.get(m.group(1), 0) + 1
    return counts


def clean(text: str) -> str:
    text = text.replace("**", "").replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def is_done(coverage: str) -> bool:
    c = coverage.replace("**", "")
    if "部分覆盖" in c or "未读" in c or "在读" in c:
        return False
    return "全书" in c or "已读完" in c


def card(row: dict, units: int, claims: int) -> str:
    meta = f"{clean(row['coverage'])} · 知识元 {units} 个 · 断言 {claims} 条"
    return (
        '        <article class="book-card" style="padding:24px;border:1px solid #dde5ef;'
        'border-radius:16px;background:#ffffff;">'
        f'<p style="margin:0 0 6px;color:#5b6b80;font-size:13px;">{row["lang"]} · {row["doc_id"]}</p>'
        f'<h3 style="margin:0 0 10px;">{clean(row["title"])}</h3>'
        f'<p style="margin:0 0 12px;color:#334155;">{clean(row["assets"])}</p>'
        f'<p style="margin:0;color:#5b6b80;font-size:13px;">{meta}</p></article>'
    )


def main() -> int:
    rows = parse_catalog()
    units = count_units()
    claims = count_claims()
    done = [r for r in rows if is_done(r["coverage"])]
    reading = [r for r in rows if not is_done(r["coverage"])]

    heading_word = f"{len(done)} 本读完" if reading else f"{len(done)} 本读完"
    second = f"<br>{len(reading)} 本在读" if reading else ""
    lede = (
        f"书目区由 <code>02-sources/_catalog.md</code> 自动生成（共 {len(rows)} 本）。"
        "每本书列出语种、归档资产与实际覆盖边界；知识元与断言数按单元证据里的 "
        "<code>doc_id</code> 实时统计，不是手写。"
    )

    cards = "\n".join(card(r, units.get(r["doc_id"], 0), claims.get(r["doc_id"], 0))
                      for r in rows)
    block = (
        f"      {START} 由 scripts/build_books_section.py 从 02-sources/_catalog.md 生成，勿手改 -->\n"
        '      <div class="section-heading"><p class="eyebrow">Reading in progress</p>'
        f'<h2 id="books-title">{heading_word}{second}</h2>'
        f'<p class="section-lede">{lede}</p></div>\n'
        f'      <div class="book-list">\n{cards}\n      </div>\n'
        '      <div class="book-method-note"><strong>统计边界：</strong>“知识元”按单元 frontmatter 的 '
        '<code>doc_id</code> 计数；“断言”按断言注册表的 <code>source.doc_id</code> 计数。同一对象可由多本书共同支撑，'
        '故各书之和可大于全库去重后的总数。</div>\n'
        f"      {END}"
    )

    html = PAGE.read_text(encoding="utf-8")
    pattern = re.compile(r'<section id="books"[^>]*>.*?</section>', re.S)
    m = pattern.search(html)
    if not m:
        raise SystemExit("books section not found")
    open_tag = re.match(r'<section id="books"[^>]*>', m.group(0)).group(0)
    new = f'{open_tag}\n{block}\n    </section>'
    html = html[:m.start()] + new + html[m.end():]
    PAGE.write_text(html, encoding="utf-8")

    print(json.dumps({
        "books": len(rows),
        "done": len(done),
        "reading": len(reading),
        "units": {r["doc_id"]: units.get(r["doc_id"], 0) for r in rows},
        "claims": {r["doc_id"]: claims.get(r["doc_id"], 0) for r in rows},
    }, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
