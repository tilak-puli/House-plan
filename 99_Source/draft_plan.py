"""Draft plan: render 01_Brief/Plan_Draft.md (the working layout, edited by hand) to 01_Brief/Plan_Draft.svg.

The draft is the place to try layout changes. Nothing here touches model.py, the 3D model or the drawing set;
once the owner agrees the draft, its changes are applied to model.py and everything is rebuilt.
Usage: python draft_plan.py            (from 99_Source)
Coordinates are feet: x from the west boundary, y from the south boundary.
"""
import math, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "01_Brief", "Plan_Draft.md")
SVG = os.path.join(HERE, "..", "01_Brief", "Plan_Draft.svg")
THICK = {"ext": 0.75, "int": 0.42, "wet": 0.58}
S = 22.0  # px per ft


def tables(text):
    """{section title: [row dicts]} for every '## Title' followed by a markdown table."""
    out, cur, head = {}, None, None
    for line in text.splitlines():
        if line.startswith("## "):
            cur, head = line[3:].strip(), None
            continue
        if cur and line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if head is None:
                head = cells
            elif set(cells[0]) <= set("-: "):
                continue
            else:
                out.setdefault(cur, []).append(dict(zip(head, cells)))
    return out


def num(v):
    return float(v) if v not in ("", "-") else None


def render():
    T = tables(open(MD).read())
    rooms, walls, doors = T.get("Rooms", []), T.get("Walls", []), T.get("Doors", [])
    wins, furn, cols, stair = T.get("Windows", []), T.get("Furniture", []), T.get("Columns", []), T.get("Outside stair", [])
    xs = [num(r["x1"]) for r in rooms] + [num(r["x2"]) for r in rooms] + [num(s["x2"]) for s in stair]
    ys = [num(r["y1"]) for r in rooms] + [num(r["y2"]) for r in rooms]
    X0, X1, Y0, Y1 = min(xs) - 3, max(xs) + 3, min(ys) - 4, max(ys) + 3
    W, H = (X1 - X0) * S, (Y1 - Y0) * S + 40
    P = lambda x, y: ((x - X0) * S, (Y1 - y) * S)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="100%" font-family="Helvetica, Arial, sans-serif">',
         f'<rect width="{W:.0f}" height="{H:.0f}" fill="#fbfaf7"/>']
    # 1 ft grid ticks every 5 ft
    for gx in range(int(X0) + 1, int(X1)):
        if gx % 5 == 0:
            a = P(gx, Y0)
            o.append(f'<line x1="{a[0]:.1f}" y1="0" x2="{a[0]:.1f}" y2="{(Y1 - Y0) * S:.1f}" stroke="#eceae4" stroke-width="1"/>')
            o.append(f'<text x="{a[0]:.1f}" y="{(Y1 - Y0) * S + 14:.1f}" font-size="10" fill="#999" text-anchor="middle">x {gx}</text>')
    for gy in range(int(Y0) + 1, int(Y1)):
        if gy % 5 == 0:
            a = P(X0, gy)
            o.append(f'<line x1="0" y1="{a[1]:.1f}" x2="{W:.0f}" y2="{a[1]:.1f}" stroke="#eceae4" stroke-width="1"/>')
            o.append(f'<text x="4" y="{a[1] - 3:.1f}" font-size="10" fill="#999">y {gy}</text>')
    zone_fill = {"Master suite": "#f3e9dc", "Private": "#e9eef3", "Service": "#e4f0ec", "Living": "#f6f1e3",
                 "Circulation": "#f1f1f1", "Entry": "#efe9f3", "Outdoor": "#eef3e6"}
    for r in rooms:
        x1, x2, y1, y2 = (num(r[k]) for k in ("x1", "x2", "y1", "y2"))
        a, b = P(x1, y2), P(x2, y1)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="{zone_fill.get(r.get("Zone", ""), "#f4f2ee")}"/>')
    # furniture under the walls
    for f in furn:
        x1, x2, y1, y2 = (num(f[k]) for k in ("x1", "x2", "y1", "y2"))
        a, b = P(x1, y2), P(x2, y1)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{max(b[0] - a[0], 1.5):.1f}" height="{max(b[1] - a[1], 1.5):.1f}" fill="#ffffff" stroke="#5b8c73" stroke-width="1"/>')
        w, h = b[0] - a[0], b[1] - a[1]
        fs = 8.5
        for lab in (f["Item"], f["Item"].split()[0], ""):
            if lab and len(lab) * fs * 0.56 + 4 <= w and h > 11:
                o.append(f'<text x="{(a[0] + b[0]) / 2:.1f}" y="{(a[1] + b[1]) / 2 + 3:.1f}" font-size="{fs}" fill="#2f6048" text-anchor="middle">{html.escape(lab)}</text>')
                break
    for s in stair:
        x1, x2, y1, y2 = (num(s[k]) for k in ("x1", "x2", "y1", "y2"))
        a, b = P(x1, y2), P(x2, y1)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="#e8e5df" stroke="#777" stroke-width="1"/>')
        if s["Part"].startswith("Flight"):
            n = int(num(s["Risers"]) or 10)
            up = s.get("Up", "E")
            ns = up in ("N", "S")
            for i in range(1, n):
                if ns:
                    yy = y1 + (y2 - y1) * i / n
                    p, q = P(x1, yy), P(x2, yy)
                else:
                    xx = x1 + (x2 - x1) * i / n
                    p, q = P(xx, y1), P(xx, y2)
                o.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#999" stroke-width="0.8"/>')
            ya, xa = (y1 + y2) / 2, (x1 + x2) / 2
            if ns:
                p, q = (P(xa, y1 + 0.4), P(xa, y2 - 0.4)) if up == "N" else (P(xa, y2 - 0.4), P(xa, y1 + 0.4))
            else:
                p, q = (P(x1 + 0.4, ya), P(x2 - 0.4, ya)) if up == "E" else (P(x2 - 0.4, ya), P(x1 + 0.4, ya))
            o.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#444" stroke-width="1.2" marker-end="url(#arr)"/>')
        lab = s["Part"] + (f' (+{s["Level"]})' if s.get("Level") not in ("", "0", None) else "")
        c = P((x1 + x2) / 2, (y1 + y2) / 2 + (0.9 if s["Part"].startswith("Flight") else 0))
        o.append(f'<text x="{c[0]:.1f}" y="{c[1] - 2:.1f}" font-size="8" fill="#555" text-anchor="middle">{html.escape(lab)}</text>')
    o.insert(2, '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#444"/></marker></defs>')
    # walls
    wall_rects = []
    for w in walls:
        ax, c, s_, e_ = w["Axis"], num(w["At"]), num(w["From"]), num(w["To"])
        t = THICK.get(w.get("Type", "int"), 0.42)
        if ax == "X":
            r = (s_ - t / 2, e_ + t / 2, c - t / 2, c + t / 2)
        else:
            r = (c - t / 2, c + t / 2, s_ - t / 2, e_ + t / 2)
        wall_rects.append(r)
        a, b = P(r[0], r[3]), P(r[1], r[2])
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="{"#3c3c3c" if w.get("Type") == "ext" else "#6b6b6b"}"/>')
    # windows
    for w in wins:
        ax, c, s_, e_ = w["Wall"], num(w["At"]), num(w["From"]), num(w["To"])
        t = 0.75 if ax == "X" and c in (3, 25) or ax == "Y" and c in (12, 67) else 0.5
        if ax == "X":
            a, b = P(s_, c + t / 2), P(e_, c - t / 2)
        else:
            a, b = P(c - t / 2, e_), P(c + t / 2, s_)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="#d8ecf6" stroke="#4a86a8" stroke-width="1"/>')
        m = P((s_ + e_) / 2 if ax == "X" else c, c if ax == "X" else (s_ + e_) / 2)
        dy = -8 if (ax == "X" and c > 14) else 16
        o.append(f'<text x="{m[0]:.1f}" y="{m[1] + (dy if ax == "X" else 3):.1f}" font-size="8" fill="#4a86a8" text-anchor="middle">{w["ID"]}</text>')
    # doors: clear the wall, draw the leaf and the swing
    for d in doors:
        ax, c, s_, e_, sw = d["Wall"], num(d["At"]), num(d["From"]), num(d["To"]), int(num(d["Opens"]) or 0)
        hinge_end = d.get("Hinge", "start") == "end"
        w = e_ - s_
        if ax == "X":
            a, b = P(s_, c + 0.45), P(e_, c - 0.45)
        else:
            a, b = P(c - 0.45, e_), P(c + 0.45, s_)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="#fbfaf7"/>')
        if sw == 0:
            for off in (-0.1, 0.1):
                if ax == "X":
                    p, q = P(s_, c + off), P(e_, c + off)
                else:
                    p, q = P(c + off, s_), P(c + off, e_)
                o.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#8a5a2b" stroke-width="2"/>')
        else:
            mid = (s_ + e_) / 2
            # a pair of leaves meets in the middle; a single leaf swings from one jamb
            leaves = [(s_, mid), (e_, mid)] if d.get("Hinge") == "both" else [((e_, s_) if hinge_end else (s_, e_))]
            for h, f in leaves:
                lw = abs(f - h)
                if ax == "X":
                    hp, tip, free = (h, c), (h, c + sw * lw), (f, c)
                else:
                    hp, tip, free = (c, h), (c + sw * lw, h), (c, f)
                p0, p1, p2 = P(*hp), P(*tip), P(*free)
                o.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="#8a5a2b" stroke-width="2"/>')
                # arc from tip to free edge; choose sweep so the arc bulges away from the wall
                cross = (p1[0] - p0[0]) * (p2[1] - p0[1]) - (p1[1] - p0[1]) * (p2[0] - p0[0])
                r = lw * S
                o.append(f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r:.1f},{r:.1f} 0 0 {1 if cross > 0 else 0} {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="#8a5a2b" stroke-width="0.8" stroke-dasharray="3,2"/>')
        m = P((s_ + e_) / 2, c) if ax == "X" else P(c, (s_ + e_) / 2)
        o.append(f'<text x="{m[0] + (0 if ax == "X" else 9):.1f}" y="{m[1] + (11 if ax == "X" else 3):.1f}" font-size="7.5" fill="#8a5a2b" text-anchor="middle">{d["ID"]}</text>')
    for cc in cols:
        x, y = num(cc["x"]), num(cc["y"])
        a, b = P(x - 0.42, y + 0.42), P(x + 0.42, y - 0.42)
        o.append(f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}" fill="#111"/>')
    # room labels last
    for r in rooms:
        x1, x2, y1, y2 = (num(r[k]) for k in ("x1", "x2", "y1", "y2"))
        lx = num(r.get("Label x", "")) or (x1 + x2) / 2
        ly = num(r.get("Label y", "")) or (y1 + y2) / 2
        c = P(lx, ly)
        size = f'{x2 - x1:g} x {y2 - y1:g}'
        o.append(f'<text x="{c[0]:.1f}" y="{c[1]:.1f}" font-size="11" font-weight="bold" fill="#333" text-anchor="middle">{html.escape(r["Name"].upper())}</text>')
        o.append(f'<text x="{c[0]:.1f}" y="{c[1] + 12:.1f}" font-size="9.5" fill="#666" text-anchor="middle">{size} ft</text>')
    # north arrow and title
    na = P(X1 - 1.5, Y1 - 1.0)
    o.append(f'<path d="M{na[0]:.1f},{na[1]:.1f} l-7,18 l7,-5 l7,5 z" fill="#333"/><text x="{na[0]:.1f}" y="{na[1] + 30:.1f}" font-size="11" text-anchor="middle">N</text>')
    o.append(f'<text x="10" y="{H - 10:.0f}" font-size="12" fill="#333">Plan draft (option C), ground floor: working layout, not a drawing. Feet; x from the west boundary, y from the south. Road to the east (right).</text>')
    o.append("</svg>")
    open(SVG, "w").write("\n".join(o))
    print("wrote", os.path.relpath(SVG, os.path.join(HERE, "..")))


if __name__ == "__main__":
    render()
