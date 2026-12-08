"""Render the small logical-diagram spec used in content/architectures.py to inline SVG.

A diagram is a dict:

    {"title": str, "caption": html, "w": 760, "h": 400,
     "zones": [(x, y, w, h, label)],                 # dashed boxes: VPCs, sites, clouds
     "nodes": [(id, x, y, w, h, label, kind)],       # kind: "pan" (a PANW product) or "ext"
     "edges": [(from_id, to_id, label, kind, *via)]} # kind: flow | tunnel | mgmt | log ; via = (x, y) bend points

A node label is "Name" or "Name|smaller second line". Edges are drawn centre to centre, clipped to the
box borders, with an arrowhead at the target ("<" at the start of the kind adds one at the source too).
Colours come from CSS classes in assets/style.css, so light and dark mode both work.
"""
import html

EDGE_KINDS = {
    "flow": "Traffic",
    "tunnel": "Tunnel / encrypted link",
    "mgmt": "Management / config",
    "log": "Logs and telemetry",
}


def _esc(s):
    return html.escape(s, quote=True)


def _clip(cx, cy, hw, hh, tx, ty, gap=3):
    """Point where the ray from the box centre towards (tx, ty) leaves the box."""
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    t = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
    d = (dx * dx + dy * dy) ** 0.5
    t += gap / d
    return cx + dx * t, cy + dy * t


def _label_lines(text, x, y, cls_main="dg-t", cls_sub="dg-s"):
    main, _, sub = text.partition("|")
    if sub:
        return (f'<text class="{cls_main}" x="{x}" y="{y - 6}">{_esc(main)}</text>'
                f'<text class="{cls_sub}" x="{x}" y="{y + 10}">{_esc(sub)}</text>')
    return f'<text class="{cls_main}" x="{x}" y="{y + 4}">{_esc(main)}</text>'


def render(d, did):
    w, h = d.get("w", 760), d["h"]
    nodes = {n[0]: n for n in d["nodes"]}
    out = [f'<figure class="diagram" id="{did}">',
           f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="{did}-t {did}-d" xmlns="http://www.w3.org/2000/svg">',
           f'<title id="{did}-t">{_esc(d["title"])}</title>',
           f'<desc id="{did}-d">{_esc(_strip(d["caption"]))}</desc>',
           '<defs>'
           f'<marker id="{did}-a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           '<path d="M0,0 L10,5 L0,10 z" class="dg-head"/></marker></defs>']

    for x, y, zw, zh, label in d.get("zones", []):
        out.append(f'<rect class="dg-zone" x="{x}" y="{y}" width="{zw}" height="{zh}" rx="10"/>'
                   f'<text class="dg-zl" x="{x + 10}" y="{y + 16}">{_esc(label)}</text>')

    used = []
    labels = []
    for e in d.get("edges", []):
        a, b, label, kind, *via = e
        both = kind.startswith("<")
        kind = kind.lstrip("<")
        assert kind in EDGE_KINDS, kind
        assert a in nodes and b in nodes, (did, a, b)
        if kind not in used:
            used.append(kind)
        na, nb = nodes[a], nodes[b]
        ca = (na[1] + na[3] / 2, na[2] + na[4] / 2)
        cb = (nb[1] + nb[3] / 2, nb[2] + nb[4] / 2)
        first = via[0] if via else cb
        last = via[-1] if via else ca
        p0 = _clip(*ca, na[3] / 2, na[4] / 2, *first, gap=2 if both else 0)
        p1 = _clip(*cb, nb[3] / 2, nb[4] / 2, *last)
        pts = [p0, *via, p1]
        path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        start = f' marker-start="url(#{did}-a)"' if both else ""
        out.append(f'<path class="dg-e dg-{kind}" d="{path}" marker-end="url(#{did}-a)"{start}/>')
        if label:
            i = len(pts) // 2
            mx, my = (pts[i - 1][0] + pts[i][0]) / 2, (pts[i - 1][1] + pts[i][1]) / 2
            lw = len(label) * 5.6 + 8
            labels.append(f'<rect class="dg-elb" x="{mx - lw / 2:.1f}" y="{my - 8:.1f}" width="{lw:.1f}" height="16" rx="3"/>'
                          f'<text class="dg-el" x="{mx:.1f}" y="{my + 4:.1f}">{_esc(label)}</text>')

    for nid, x, y, nw, nh, label, kind in d["nodes"]:
        main, _, sub = label.partition("|")
        if len(main) * 6.8 > nw - 8 or len(sub) * 5.6 > nw - 8:
            print(f"warning: {did}: label may overflow node {nid!r}: {label!r}")
        out.append(f'<rect class="dg-n dg-{kind}" x="{x}" y="{y}" width="{nw}" height="{nh}" rx="7"/>')
        out.append(_label_lines(label, x + nw / 2, y + nh / 2))
    out.extend(labels)  # edge labels last so they sit on top of lines
    out.append("</svg>")

    legend = ['<span class="lg"><span class="sw dg-pan"></span>Palo Alto Networks</span>',
              '<span class="lg"><span class="sw dg-ext"></span>Customer or third party</span>']
    legend += [f'<span class="lg"><svg width="26" height="8" aria-hidden="true"><path class="dg-e dg-{k}" d="M1,4 L25,4"/></svg>'
               f'{EDGE_KINDS[k]}</span>' for k in used]
    out.append(f'<figcaption><strong>{_esc(d["title"])}.</strong> {d["caption"]}'
               f'<span class="legend">{"".join(legend)}</span></figcaption></figure>')
    return "\n".join(out)


def _strip(s):
    import re
    return re.sub(r"<[^>]+>", "", s)
