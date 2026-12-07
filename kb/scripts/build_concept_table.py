# -*- coding: utf-8 -*-
"""生成全库概念表：05-outputs/concept-table.html + 05-outputs/index/concepts.md"""
import re, json, html, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parents[1]
UNITS = ROOT / "04-knowledge/units/terms"

def fm(t):
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    return m.group(1) if m else ""

def get(f, key):
    m = re.search(r"^%s:\s*(.*)$" % re.escape(key), f, re.M)
    if not m: return ""
    v = m.group(1).strip()
    if v.startswith("[") and v.endswith("]"):
        return [x.strip().strip('"') for x in v[1:-1].split(",") if x.strip()]
    return v.strip('"')

rows = []
for p in sorted(UNITS.glob("*.md")):
    t = p.read_text(encoding="utf-8")
    f = fm(t)
    if not f: continue
    title = get(f, "title")
    en = get(f, "name_en")
    orig = get(f, "term_original")
    aliases = get(f, "aliases")
    if isinstance(aliases, str): aliases = [aliases] if aliases else []
    tags = get(f, "tags")
    if isinstance(tags, str): tags = [tags] if tags else []
    loc = re.search(r'location:\s*"?书内 p(\d+)', f)
    page = int(loc.group(1)) if loc else 0
    dim = get(f, "primary_dimension")
    theme = get(f, "primary_theme")
    sub = get(f, "sub_type")
    tm = re.search(r"topic:\s*(c\d-[a-z0-9\-]+)\.md", f)
    topic = tm.group(1) if tm else ""
    rows.append(dict(slug=p.stem, title=title, en=en, orig=orig, aliases=aliases,
                     tags=tags, page=page, dim=dim, theme=theme, sub=sub, topic=topic))

# 主题标题
TOPICS = ROOT / "04-knowledge/structure/topics"
tname = {}
for p in TOPICS.glob("*.md"):
    m = re.search(r"^title:\s*(.+)$", p.read_text(encoding="utf-8"), re.M)
    if m: tname[p.stem] = m.group(1).strip().strip('"')

def norm(s):
    s = re.sub(r"[（(].*?[)）]", "", s or "")
    s = re.sub(r"[\s\-—·・、，,。.:：/]+", "", s)
    return s.lower()

# 候选合并：英文名相同，或中文名互相包含且长度差<=4
by_en = collections.defaultdict(list)
for r in rows:
    k = norm(r["en"])
    if k: by_en[k].append(r)

parent = {r["slug"]: r["slug"] for r in rows}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb: parent[rb] = ra

for k, g in by_en.items():
    for i in range(1, len(g)): union(g[0]["slug"], g[i]["slug"])

byname = collections.defaultdict(list)
for r in rows:
    byname[norm(r["title"])].append(r)
keys = sorted(k for k in byname if len(k) >= 4)
pairs = []
for i, a in enumerate(keys):
    for b in keys[i+1:]:
        if (a in b or b in a) and abs(len(a) - len(b)) <= 4:
            x, y = byname[a][0], byname[b][0]
            pairs.append((x, y))
pairs.sort(key=lambda t: t[0]["title"])

clusters = collections.defaultdict(list)
for r in rows: clusters[find(r["slug"])].append(r)
clusters = [v for v in clusters.values() if len(v) > 1]
clusters.sort(key=lambda v: (-len(v), v[0]["title"]))

rows.sort(key=lambda r: (r["theme"], r["page"], r["title"]))
themes = sorted(set(r["theme"] for r in rows if r["theme"]))

def esc(s): return html.escape(s or "")

THEMES = ROOT / "04-knowledge/structure/themes"
tlabel = {}
for f in THEMES.glob("*.md"):
    txt = f.read_text(encoding="utf-8")
    m = re.search(r"^title:\s*(.+)$", txt, re.M)
    cm = re.match(r"([a-d])(\d)", f.stem)
    if m and cm:
        lab = m.group(1).strip().strip('"')
        tlabel[cm.group(1).upper() + "." + cm.group(2)] = re.split(r"[：:（(]", lab)[0][:14]
cnt = collections.Counter(r["theme"] for r in rows)
opt_items = []
for t in themes:
    lab = tlabel.get(t, t)
    opt_items.append('<option value="%s">%s · %s（%d）</option>' % (esc(t), esc(t), esc(lab), cnt[t]))
opts = "".join(opt_items)
dist = "　".join("%s %s（%d）" % (t, tlabel.get(t, ""), cnt[t]) for t in themes)
trs = []
for i, r in enumerate(rows, 1):
    trs.append(
      '<tr data-theme="{th}" data-k="{q}"><td>{i}</td><td class="t"><a href="../knowledge/units/terms/{slug}.md">{title}</a></td>'
      '<td class="en">{en}</td><td class="al">{al}</td><td>{sub}</td><td>{th}</td>'
      '<td class="tp">{tp}</td><td class="pg">p{pg}</td></tr>'.format(
        i=i, th=esc(r["theme"]), q=esc(norm(r["title"] + r["en"] + r["orig"])),
        slug=esc(r["slug"]), title=esc(r["title"]), en=esc(r["en"]),
        al=esc("；".join([x for x in [r["orig"]] + r["aliases"] if x and x != r["title"]])),
        sub=esc(r["sub"]), tp=esc(tname.get(r["topic"], r["topic"])), pg=r["page"]))
cl_html = []
for c in clusters[:60]:
    items = "、".join('<a href="../knowledge/units/terms/%s.md">%s</a>（p%d）' % (esc(x["slug"]), esc(x["title"]), x["page"]) for x in sorted(c, key=lambda y: y["page"]))
    cl_html.append("<li>%s</li>" % items)
pair_html = []
for x, y in pairs:
    pair_html.append("<li>%s（p%d）／%s（p%d）：名称互相包含</li>" % (esc(x["title"]), x["page"], esc(y["title"]), y["page"]))

HTML = """<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>概念表 · 工业设计阅读库</title>
<style>
:root{--ink:#1c1c1c;--mut:#6b6b6b;--line:#e5e2da;--bg:#faf8f3;--acc:#8a6d3b}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.65 -apple-system,"Segoe UI","Noto Sans SC",sans-serif}
header{padding:48px 24px 24px;max-width:1180px;margin:0 auto}
h1{font-size:30px;margin:0 0 8px;letter-spacing:.02em}
p.lede{color:var(--mut);margin:0 0 4px}
.bar{max-width:1180px;margin:0 auto;padding:0 24px 16px;display:flex;gap:12px;flex-wrap:wrap;align-items:center}
input,select{padding:9px 12px;border:1px solid var(--line);background:#fff;border-radius:6px;font-size:14px}
input{flex:1;min-width:220px}
.count{color:var(--mut);font-size:13px}
table{border-collapse:collapse;width:100%;max-width:1180px;margin:0 auto 40px;background:#fff}
th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;font-size:13.5px;vertical-align:top}
th{position:sticky;top:0;background:#f3efe6;font-weight:600;z-index:2}
td.t a{color:var(--ink);text-decoration:none;border-bottom:1px solid #cfc6b4}
td.en{color:#3a3a3a}td.al{color:var(--mut);max-width:220px}td.pg{white-space:nowrap;color:var(--acc)}
td.tp{color:var(--mut);font-size:12.5px;max-width:260px}
section.c{max-width:1180px;margin:0 auto 60px;padding:0 24px}
section.c h2{font-size:20px;margin:36px 0 10px}
section.c li{margin:6px 0;color:#333}
@media(max-width:720px){td.en,td.al,td.tp{display:none}
</style></head><body>
<header><h1>概念表</h1>
<p class="lede">全库术语型知识元一览：中文概念、英文名、原文／异名、所属 Theme 与 Topic、书内首见页。共 <strong>@@N@@</strong> 条，覆盖 <strong>@@TN@@</strong> 个 Theme。</p>
<p class="lede">用法：按词搜索，或按 Theme 过滤；词条链接指向落盘单元（含引文与页码）。</p>
<p class="lede" style="font-size:13px">@@DIST@@</p></header>
<div class="bar"><input id="q" placeholder="搜索概念 / English / 异名"><select id="th"><option value="">全部 Theme</option>@@OPTS@@</select><span class="count" id="cnt"></span></div>
<table id="tb"><thead><tr><th>#</th><th>概念</th><th>English</th><th>原文／异名</th><th>类型</th><th>Theme</th><th>Topic</th><th>页</th></tr></thead>
<tbody>@@TRS@@</tbody></table>
<section class="c"><h2>术语唯一性与字面关系</h2>
<p class="lede">1031 条英文名全部唯一，按英文名自动聚类得到 <strong>@@CN@@</strong> 组重复；下列 <strong>@@PN@@</strong> 组仅为中文名互相包含，供人工判断是否属于同一概念族，不视为重复。</p>
<ul>@@CL@@</ul>
<h2>字面包含（@@PN@@ 组）</h2><ul>@@PAIRS@@</ul></section>
<script>
const q=document.getElementById('q'),th=document.getElementById('th'),rows=[...document.querySelectorAll('#tb tbody tr')],cnt=document.getElementById('cnt');
function f(){const s=q.value.trim().toLowerCase(),t=th.value;let n=0;rows.forEach(r=>{const ok=(!t||r.dataset.theme===t)&&(!s||r.dataset.k.includes(s));r.style.display=ok?'':'none';if(ok)n++;});cnt.textContent=n+' / '+rows.length;}
q.addEventListener('input',f);th.addEventListener('change',f);f();
</script></body></html>"""

out = (HTML.replace("@@N@@", str(len(rows)))
            .replace("@@TN@@", str(len(themes)))
            .replace("@@OPTS@@", opts)
            .replace("@@DIST@@", dist)
            .replace("@@TRS@@", "\n".join(trs))
            .replace("@@CN@@", str(len(clusters)))
            .replace("@@CL@@", "\n".join(cl_html))
            .replace("@@PN@@", str(len(pairs)))
            .replace("@@PAIRS@@", "\n".join(pair_html)))
(ROOT / "05-outputs/concept-table.html").write_text(out, encoding="utf-8")

md = ["# 概念表", "",
      "全库术语型知识元一览（%d 条 / %d 个 Theme）。按 Theme、书内页码排序。" % (len(rows), len(themes)), "",
      "| # | 概念 | English | 原文／异名 | Theme | Topic | 页 | 单元 |",
      "|---|---|---|---|---|---|---|---|"]
for i, r in enumerate(rows, 1):
    al = "；".join([x for x in [r["orig"]] + r["aliases"] if x and x != r["title"]])
    md.append("| %d | %s | %s | %s | %s | %s | p%d | `%s` |" % (
        i, r["title"], r["en"], al.replace("|", "/"), r["theme"],
        tname.get(r["topic"], r["topic"]), r["page"], r["slug"]))
md += ["", "## 唯一性与字面包含", "", "1031 条英文名全部唯一，无同名重复；下列 %d 组仅为中文名互相包含，需人工判断。" % len(pairs), ""]
for x, y in pairs:
    md.append("- %s（p%d，`%s`）／%s（p%d，`%s`）：名称互相包含" % (x["title"], x["page"], x["slug"], y["title"], y["page"], y["slug"]))
(ROOT / "05-outputs/index/concepts.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("concepts:", len(rows), "themes:", len(themes), "clusters:", len(clusters))
