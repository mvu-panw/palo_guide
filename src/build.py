#!/usr/bin/env python3
"""Render the static site from the content modules in src/content/.

Usage: python3 src/build.py   (from the repo root; writes *.html and products/*.html)

The HTML this writes is committed, and GitHub Pages serves it as-is. Edit the content
modules, not the generated HTML, then rerun this script.
"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from content import CATEGORIES, PRODUCTS, CHECKED  # noqa: E402
from content.licensing import LICENSING_PAGE  # noqa: E402
from content.architectures import ARCH, DIAGRAMS, PATTERNS  # noqa: E402
from content.guides import GUIDES, URL as GUIDE_URL  # noqa: E402
from diagram import render as render_diagram  # noqa: E402

SITE = "PANW Portfolio Guide"
BY_SLUG = {p["slug"]: p for p in PRODUCTS}
BY_CAT = {c["slug"]: [p for p in PRODUCTS if p["cat"] == c["slug"]] for c in CATEGORIES}
CAT = {c["slug"]: c for c in CATEGORIES}

for p in PRODUCTS:
    assert p["cat"] in CAT, p["slug"]
for slug, a in ARCH.items():
    assert slug in BY_SLUG, f"architectures: unknown product {slug}"
    for d in a["diagrams"]:
        assert d in DIAGRAMS, f"{slug} -> unknown diagram {d}"
    for g in a["guides"]:
        assert g in GUIDES, f"{slug} -> unknown guide {g}"
for d, _, gs in PATTERNS:
    assert d in DIAGRAMS and all(g in GUIDES for g in gs), d
    for r in p.get("related", []):
        assert r in BY_SLUG, f"{p['slug']} -> unknown related {r}"


def esc(s):
    return html.escape(s, quote=True)


def domain(url):
    return url.split("//", 1)[-1].split("/", 1)[0]


def page(title, body, current, depth=0, description=""):
    up = "../" * depth
    nav = "\n".join(
        f'      <a href="{up}{c["slug"]}.html"{" aria-current=\"page\"" if current == c["slug"] else ""}>{esc(c["name"])}</a>'
        for c in CATEGORIES
    )
    lic_cur = ' aria-current="page"' if current == "licensing" else ""
    ra_cur = ' aria-current="page"' if current == "architectures" else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description or title)}">
  <link rel="stylesheet" href="{up}assets/style.css">
  <link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
</head>
<body>
  <header class="site-header">
    <div class="bar">
      <a class="brand" href="{up}index.html" aria-label="{SITE} home">
        <span class="mark" aria-hidden="true">P</span>
        <span class="brand-text">{SITE} <span class="brand-sub">· unofficial study notes</span></span>
      </a>
    </div>
    <nav class="topics" aria-label="Portfolio areas">
{nav}
      <a href="{up}reference-architectures.html"{ra_cur}>Architectures</a>
      <a href="{up}licensing.html"{lic_cur}>Licensing</a>
    </nav>
  </header>
  <main>
{body}
  </main>
  <footer>
    <p>An unofficial study guide to the Palo Alto Networks portfolio, written as plain-language notes. It is not an official
    Palo Alto Networks publication and is not a quote: confirm features, SKUs and pricing with the official documentation and price list.</p>
    <p>Sources are public docs.paloaltonetworks.com and cortex-docs.paloaltonetworks.com pages, public datasheets and the public
    reference-architecture guides, checked {CHECKED}. Diagrams are simplified logical drawings made for this site, not vendor figures.
    Product names and trademarks belong to Palo Alto Networks.</p>
  </footer>
  <script>document.querySelector('.topics [aria-current]')?.scrollIntoView({{block: 'nearest', inline: 'center'}});</script>
</body>
</html>
"""


def bullets(items):
    return "<ul>\n" + "\n".join(f"  <li>{i}</li>" for i in items) + "\n</ul>"


def table(t):
    head = "".join(f"<th>{h}</th>" for h in t["head"])
    rows = "\n".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in t["rows"])
    cap = f'<p class="note">{t["caption"]}</p>' if t.get("caption") else ""
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>\n{rows}\n</tbody></table></div>{cap}'


def source_list(sources):
    out = []
    for title, url in sorted(sources, key=lambda s: s[0].lower()):
        if url:
            tag = '<span class="tag">PDF</span>' if url.endswith(".pdf") else ""
            out.append(f'  <li><a href="{esc(url)}" target="_blank" rel="noopener"><span class="title">{title}</span>'
                       f'<span class="meta">{domain(url)}{tag}</span></a></li>')
        else:
            out.append(f'  <li><span class="item"><span class="title">{title}</span>'
                       f'<span class="meta"><span class="tag">Datasheet</span></span></span></li>')
    return '<ul class="links">\n' + "\n".join(out) + "\n</ul>"


def dedupe(srcs):
    seen, out = set(), []
    for t, u in srcs:
        key = u or t
        if key not in seen:
            seen.add(key)
            out.append((t, u))
    return out


def guide_list(slugs, up=""):
    items = []
    for g in slugs:
        title, gtype, _, _ = GUIDES[g]
        name = title.rsplit(": ", 1)[0]  # the guide type is shown separately
        items.append(f'<li><a href="{GUIDE_URL}{g}" target="_blank" rel="noopener"><span>{esc(name)}</span>'
                     f'<span class="gt">{esc(gtype)}</span></a></li>')
    return '<ul class="ra-list">' + "".join(items) + "</ul>"


def card(p, up=""):
    return (f'<a class="card" href="{up}products/{p["slug"]}.html"><span class="card-title">{esc(p["name"])}</span>'
            f'<span class="card-text">{p["tagline"]}</span>'
            f'<span class="card-meta">{p["license_model"]}</span></a>')


def product_page(p):
    cat = CAT[p["cat"]]
    sibs = BY_CAT[p["cat"]]
    i = sibs.index(p)
    arch = ARCH.get(p["slug"], {"diagrams": [], "notes": [], "guides": []})
    sections = [("summary", "What it does"), ("analogy", "The analogy"), ("design", "Design and sizing"),
                ("licensing", "How it's licensed"), ("architectures", "Reference architectures"),
                ("related", "Related products"), ("sources", "Sources")]
    if not p.get("related"):
        sections = [s for s in sections if s[0] != "related"]
    if not arch["guides"]:
        sections = [s for s in sections if s[0] != "architectures"]
    toc = "\n".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in sections)

    parts = [f'<section id="summary"><h2>What it does</h2><div class="prose">{p["summary"]}']
    if p.get("capabilities"):
        parts.append("<h3>Key capabilities</h3>" + bullets(p["capabilities"]))
    parts.append("</div></section>")
    parts.append(f'<section id="analogy"><h2>The analogy</h2><div class="analogy prose">{p["analogy"]}</div></section>')
    parts.append('<section id="design"><h2>Design and sizing</h2><div class="prose">')
    for d in arch["diagrams"]:
        parts.append(render_diagram(DIAGRAMS[d], f"dg-{d}"))
    if p.get("sizing_table"):
        parts.append(table(p["sizing_table"]))
    parts.append(bullets(p["design"]))
    if arch["notes"]:
        parts.append("<h3>From the reference architectures</h3>" + bullets(arch["notes"]))
    parts.append("</div></section>")
    parts.append('<section id="licensing"><h2>How it\'s licensed</h2><div class="prose">')
    parts.append(f'<p class="callout"><strong>In one line:</strong> {p["license_model"]}</p>')
    if p.get("license_table"):
        parts.append(table(p["license_table"]))
    parts.append(bullets(p["licensing"]) + "</div></section>")
    if arch["guides"]:
        parts.append('<section id="architectures"><h2>Reference architectures</h2>'
                     '<p class="note">Public design, deployment and solution guides that cover this product.</p>'
                     + guide_list(arch["guides"]) + "</section>")
    if p.get("related"):
        rel = "".join(f'<a class="chip" href="{r}.html">{esc(BY_SLUG[r]["name"])}</a>' for r in p["related"])
        parts.append(f'<section id="related"><h2>Related products</h2><div class="chips">{rel}</div></section>')
    srcs = list(p["sources"]) + list(arch.get("sources", []))
    srcs += [(GUIDES[g][0], GUIDE_URL + g) for g in arch["guides"]]
    parts.append(f'<section id="sources"><h2>Sources</h2>{source_list(dedupe(srcs))}</section>')

    pager = ['<nav class="pager" aria-label="More in this area">']
    if i > 0:
        q = sibs[i - 1]
        pager.append(f'<a class="prev" href="{q["slug"]}.html"><span class="dir">← Previous</span>{esc(q["name"])}</a>')
    if i < len(sibs) - 1:
        q = sibs[i + 1]
        pager.append(f'<a class="next" href="{q["slug"]}.html"><span class="dir">Next →</span>{esc(q["name"])}</a>')
    pager.append("</nav>")

    chips = "".join(f'<span class="chip">{c}</span>' for c in p.get("chips", []))
    body = f"""    <section class="hero">
      <p class="eyebrow"><a href="../{cat['slug']}.html">{esc(cat['name'])}</a></p>
      <h1>{esc(p['name'])}</h1>
      <p class="lede">{p['tagline']}</p>
      {f'<div class="chips">{chips}</div>' if chips else ''}
    </section>
    <div class="layout">
      <div>
{chr(10).join(parts)}
{''.join(pager)}
      </div>
      <aside class="toc"><p>On this page</p><ol>{toc}</ol></aside>
    </div>"""
    return page(f"{p['name']} · {SITE}", body, p["cat"], depth=1, description=strip_tags(p["tagline"]))


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def category_page(c):
    prods = BY_CAT[c["slug"]]
    cards = "\n".join(card(p) for p in prods)
    body = f"""    <section class="hero">
      <p class="eyebrow">Portfolio area</p>
      <h1>{esc(c['name'])}</h1>
      <p class="lede">{c['intro']}</p>
    </section>
    <section>
      <h2>Products <span class="count">{len(prods)}</span></h2>
      <div class="cards">
{cards}
      </div>
    </section>"""
    return page(f"{c['name']} · {SITE}", body, c["slug"], description=strip_tags(c["intro"]))


def index_page():
    blocks = []
    for c in CATEGORIES:
        prods = BY_CAT[c["slug"]]
        cards = "\n".join(card(p) for p in prods)
        blocks.append(f"""    <section>
      <div class="cat-head"><h2>{esc(c['name'])} <span class="count">{len(prods)}</span></h2><a href="{c['slug']}.html">Area overview →</a></div>
      <p class="note">{c['blurb']}</p>
      <div class="cards">
{cards}
      </div>
    </section>""")
    body = f"""    <section class="hero">
      <p class="eyebrow">Palo Alto Networks portfolio</p>
      <h1>The whole portfolio, condensed</h1>
      <p class="lede">{len(PRODUCTS)} products across {len(CATEGORIES)} areas, from firewalls to Unit 42. Each page gives the same four things:
      what the product does, an analogy that makes it stick, design and sizing considerations, and how it is licensed.
      Design sections include logical diagrams and notes from the public reference architectures, collected on the
      <a href="reference-architectures.html">architectures page</a>. The <a href="licensing.html">licensing page</a> compares
      every licensing model side by side.</p>
    </section>
{chr(10).join(blocks)}"""
    return page(SITE, body, "home", description="Plain-language study guide to the Palo Alto Networks portfolio.")


def licensing_page():
    rows = []
    for c in CATEGORIES:
        for p in BY_CAT[c["slug"]]:
            rows.append([f'<a href="products/{p["slug"]}.html">{esc(p["name"])}</a>', esc(c["name"]), p["license_model"]])
    overview = table({"head": ["Product", "Area", "How it's licensed"], "rows": rows})
    body = f"""    <section class="hero">
      <p class="eyebrow">Licensing</p>
      <h1>How Palo Alto Networks licensing works</h1>
      <p class="lede">{LICENSING_PAGE['lede']}</p>
    </section>
    <div class="prose">
{LICENSING_PAGE['body']}
    </div>
    <section id="all">
      <h2>Every product at a glance <span class="count">{len(PRODUCTS)}</span></h2>
      {overview}
    </section>
    <section id="sources"><h2>Sources</h2>{source_list(LICENSING_PAGE['sources'])}</section>"""
    return page(f"Licensing · {SITE}", body, "licensing", description="How licensing works across the Palo Alto Networks portfolio.")


def architectures_page():
    used_by = {}
    for slug, a in ARCH.items():
        for g in a["guides"]:
            used_by.setdefault(g, []).append(slug)
    pats = []
    for d, notes, gs in PATTERNS:
        pats.append(render_diagram(DIAGRAMS[d], f"dg-{d}") + (f"<p>{notes}</p>" if notes else "")
                    + (guide_list(gs) if gs else ""))
    areas = {}
    for g, (title, gtype, sols, ind) in GUIDES.items():
        for a in (sols or ["Other"]):
            areas.setdefault(a, []).append(g)
    blocks = []
    for area in sorted(areas):
        main_ = [g for g in areas[area] if not GUIDES[g][3]]
        ind = [g for g in areas[area] if GUIDES[g][3]]
        rows = []
        for g in sorted(main_, key=lambda g: GUIDES[g][0].lower()):
            title, gtype, _, _ = GUIDES[g]
            prods = ", ".join(f'<a href="products/{s}.html">{esc(BY_SLUG[s]["name"])}</a>' for s in used_by.get(g, []))
            rows.append([f'<a href="{GUIDE_URL}{g}" target="_blank" rel="noopener">{esc(title)}</a>', esc(gtype), prods or "—"])
        extra = ""
        if ind:
            extra = ('<details><summary>Industry editions (' + str(len(ind)) + ')</summary>'
                     + guide_list(sorted(ind, key=lambda g: GUIDES[g][0].lower())) + "</details>")
        blocks.append(f'<section><h2>{esc(area)} <span class="count">{len(areas[area])}</span></h2>'
                      + table({"head": ["Guide", "Type", "Products on this site"], "rows": rows}) + extra + "</section>")
    body = f"""    <section class="hero">
      <p class="eyebrow">Reference architectures</p>
      <h1>Design patterns and the reference-architecture library</h1>
      <p class="lede">Palo Alto Networks publishes {len(GUIDES)} validated design, deployment, overview and solution guides.
      The diagrams below are simplified logical drawings of the designs that span several products; each product page has its
      own diagrams and design notes. The catalog lists every public guide by solution area, with links to the official pages.</p>
    </section>
    <section id="patterns"><h2>Cross-product designs</h2>
{chr(10).join(pats)}
    </section>
{chr(10).join(blocks)}"""
    return page(f"Reference architectures · {SITE}", body, "architectures",
                description="Logical diagrams and the full Palo Alto Networks reference-architecture catalog.")


def main():
    (ROOT / "products").mkdir(exist_ok=True)
    written = {"index.html": index_page(), "licensing.html": licensing_page(),
               "reference-architectures.html": architectures_page()}
    for c in CATEGORIES:
        written[f"{c['slug']}.html"] = category_page(c)
    for p in PRODUCTS:
        written[f"products/{p['slug']}.html"] = product_page(p)
    keep = {f"products/{p['slug']}.html" for p in PRODUCTS}
    for old in (ROOT / "products").glob("*.html"):
        if f"products/{old.name}" not in keep:
            old.unlink()
    for rel, text in written.items():
        (ROOT / rel).write_text(text, encoding="utf-8")
    print(f"wrote {len(written)} pages ({len(PRODUCTS)} products, {len(CATEGORIES)} areas)")


if __name__ == "__main__":
    main()
