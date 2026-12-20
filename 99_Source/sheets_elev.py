"""Elevations (A-201, A-202) and sections (A-301) for the duplex, all derived from model levels and roof geometry."""
from sheetlib import *
from sheets_arch import SECTIONS

F = LEVELS["FFL"]
H = LEVELS["wall_top"]
U = floor_base("F1")          # first floor, above finished ground
UT = upper_wall_top_z()       # first-floor ring beam
TILE = colors.HexColor("#C98B6B")
GABLE = colors.HexColor("#F1E9DA")
WALLC = colors.HexColor("#F7F4EE")
BACKC = colors.HexColor("#E9E4DA")   # walls set back behind the verandah
LAT = colors.HexColor("#B4613F")     # exposed brick kitchen front
JALI = colors.HexColor("#8E6B4E")
DARK = colors.HexColor("#5A5048")
TEAK = colors.HexColor("#6B4A2E")
HATCH = colors.HexColor("#BDBDBD")
PLINTH = colors.HexColor("#B8B2A8")
PILLAR_TOP = F + 9.3
FLOORS = (("G", F), ("F1", U))

# faces: wall line, u mapping (u grows left to right as seen), title
FACES = {
    "S": dict(line=("X", 3), u=lambda x, y: x, title="South elevation"),
    "N": dict(line=("X", 25), u=lambda x, y: SITE["l"] - x, title="North elevation"),
    "E": dict(line=("Y", 67), u=lambda x, y: y, title="East elevation (road side)"),
    "W": dict(line=("Y", 12), u=lambda x, y: SITE["w"] - y, title="West elevation"),
}


def _poly(e, pts, fill, stroke=INK, lw=0.6):
    e.poly(pts, lw=lw, color=stroke, close=True, fill=fill)


def _window(e, u1, u2, w, base, shade=True):
    sill, head = base + w[5], base + w[6]
    jali = "jali" in w[8].lower()
    e.rect(u1, u2, sill, head, lw=0.5, fill=colors.HexColor("#8E6B4E") if jali else colors.HexColor("#B9CCD3"))
    if jali:
        n = max(2, int((u2 - u1) / 0.6))
        for i in range(1, n): e.line(u1 + i * (u2 - u1) / n, sill, u1 + i * (u2 - u1) / n, head, lw=0.2, color=WHITE)
    else:
        e.line((u1 + u2) / 2, sill, (u1 + u2) / 2, head, lw=0.3)
    if shade:
        e.rect(u1 - 0.5, u2 + 0.5, head + 0.35, head + 0.95, lw=0.4, fill=TILE)  # clay-tile hood
        e.rect(u1 - 0.5, u2 + 0.5, head + 0.05, head + 0.35, lw=0.4, fill=TEAK)  # its teak edge on brackets
    e.text(w[0], (u1 + u2) / 2, sill - 0.9, 4.2, color=ACC)


def _openings_on(face, u, along_x, shade=True):
    """Windows and doors of both floors on a face line."""
    axis, c0 = FACES[face]["line"]
    for fl, base in FLOORS:
        with on_floor(fl):
            for w in WINDOWS:
                if (w[1], w[2]) == (axis, c0):
                    a, b = sorted((u(w[3], 0), u(w[4], 0)) if along_x else (u(0, w[3]), u(0, w[4])))
                    _window(e_cur[0], a, b, w, base, shade and ((face == "N" and fl == "G") or (face in ("S", "W") and fl == "F1") or face == "E"))
            for d in DOORS:
                if (d[1], d[2]) == (axis, c0):
                    a, b = sorted((u(d[3], 0), u(d[4], 0)) if along_x else (u(0, d[3]), u(0, d[4])))
                    e_cur[0].rect(a, b, base - (F - LEVELS["wet_area"] if fl == "G" else 0), base + 7, lw=0.5, fill=TEAK)
                    e_cur[0].text(d[0], (a + b) / 2, base + 7.7, 4.2, color=ACC)


e_cur = [None]


def _wall_span(fl, axis, c0):
    """Extent of a floor's walls on a line (for the wall face rectangle)."""
    with on_floor(fl):
        segs = [(w[2], w[3]) for w in WALLS if (w[0], w[1]) == (axis, c0)]
    return (min(s for s, _ in segs), max(e for _, e in segs)) if segs else None


def _rail_band(e, a, b, base, top, jali=False):
    """Open side of the terrace: dark opening above a railing (or a closed teak jali parapet)."""
    e.rect(a, b, base, top, lw=0.4, fill=DARK)
    e.rect(a, b, base, base + RAIL_H, lw=0.5, fill=colors.HexColor("#C8A97E") if jali else WALLC)
    n = max(2, int((b - a) / (0.35 if jali else 0.5)))
    for i in range(1, n): e.line(a + i * (b - a) / n, base + 0.3, a + i * (b - a) / n, base + RAIL_H - 0.3, lw=0.25, color=TEAK)
    if jali:
        for k in range(1, 6): e.line(a, base + 0.3 + k * 0.5, b, base + 0.3 + k * 0.5, lw=0.25, color=TEAK)
    e.line(a, base + 3.5, b, base + 3.5, lw=1.0, color=TEAK)


def _posts(e, uf, posts):
    """The terrace frame's steel posts, cased in teak on a stone base, with a stepped teak capital."""
    for x, y in posts:
        uu = uf(x, y)
        e.rect(uu - 0.4, uu + 0.4, U, U + 0.5, lw=0.4, fill=PLINTH)
        e.rect(uu - 0.34, uu + 0.34, U + 0.5, U + 0.8, lw=0.4, fill=TEAK)  # turned teak column: base ring, shaft, neck
        e.rect(uu - 0.26, uu + 0.26, U + 0.8, UT - 2.2, lw=0.4, fill=TEAK)
        e.rect(uu - 0.32, uu + 0.32, UT - 2.2, UT - 1.65, lw=0.4, fill=TEAK)
        e.rect(uu - 0.38, uu + 0.38, UT - 1.65, UT - 1.5, lw=0.3, fill=TEAK)
        e.rect(uu - 0.5, uu + 0.5, UT - 1.5, UT - 0.75, lw=0.4, fill=TEAK)


def _roof_long(e, u, face="N"):
    x1, x2, y1, y2 = ROOF["hip"]
    gx1, gx2, ya, yb = ROOF["gable"]
    w = (y2 - y1) / 2
    ez, rz, gz, gr = eave_z(), ridge_z(), gable_eave_z(), gable_ridge_z()

    def gable_side():  # poomukham roof, seen side-on: its long slope, the east hip and the gablet at the top
        pd = porch_gablet_d(); pg = gr - ROOF["porch_gablet"]
        _poly(e, [(u(gx1, 0), gz), (u(gx2, 0), gz), (u(gx2 - pd, 0), pg), (u(gx2 - pd, 0), gr), (u(gx1, 0), gr)], TILE, lw=0.5)
        for i in range(1, 6):
            zz = gz + i * (gr - gz) / 6
            e.line(u(gx1, 0), zz, u(gx2 - min(pd, (zz - gz) / TAN), 0), zz, lw=0.25, color=BROWN)
        e.line(u(gx1, 0), gz, u(gx2, 0), gz, lw=1.0, color=BROWN)

    def wing_side():  # kitchen lean-to, seen end on: the infill over the kitchen wall and the sloping verge
        if not ROOF.get("wing"):
            return
        wx1, wx2, wa, wb = ROOF["wing"]
        wz, wr = wing_eave_z(), wing_ridge_z()
        top = F + H
        xw = wx1 + (wr - top) / wing_tan()  # where the roof underside meets the wall top
        _poly(e, [(u(wx1, 0), top), (u(min(xw, 67.375), 0), top), (u(wx1, 0), wr - 0.45)], LAT if face == "S" else WALLC, lw=0.4)
        _poly(e, [(u(wx1, 0), wr), (u(wx2, 0), wz), (u(wx2, 0), wz - 0.45), (u(wx1, 0), wr - 0.45)], TILE, lw=0.5)
        e.line(u(wx2, 0), wz - 0.2, u(wx2, 0), wz - 0.2, lw=1.0, color=BROWN)

    # the nearer of the two front roofs is drawn last: the wing on the south face, the gable on the north
    for f in ((gable_side, wing_side) if face == "S" else (wing_side, gable_side)):
        f()
    d, zg = gablet_d(), rz - ROOF["gablet"]
    _poly(e, [(u(x1, 0), ez), (u(x2, 0), ez), (u(x2 - d, 0), zg), (u(x2 - d, 0), rz), (u(x1 + d, 0), rz), (u(x1 + d, 0), zg)], TILE)
    e.line(u(x1, 0), ez, u(x2, 0), ez, lw=1.2, color=BROWN)  # fascia + gutter
    _chaipu_long(e, u, face)


def _chaipu_long(e, u, face):
    """Low lean-to roofs seen from the south (the long one) or the north (the west one, end on)."""
    cz = gable_eave_z()
    for x1, x2, y1, y2, side in ROOF["chaipu"]:
        top = cz + (y2 - y1 if side == "S" else x2 - x1) * TAN
        if side == "S" and face == "S":
            _poly(e, [(u(x1, 0), cz), (u(x2, 0), cz), (u(x2, 0), top), (u(x1 + (y2 - y1), 0), top)], TILE, lw=0.5)
            e.line(u(x1, 0), cz, u(x2, 0), cz, lw=1.0, color=BROWN)
        elif side == "W":
            _poly(e, [(u(x1, 0), cz), (u(x2, 0), top), (u(x2, 0), cz)], TILE, lw=0.5)


def _roof_end(e, u, east):
    x1, x2, y1, y2 = ROOF["hip"]
    ez, rz = eave_z(), ridge_z()
    d, zg, yc = gablet_d(), rz - ROOF["gablet"], (y1 + y2) / 2
    _poly(e, [(u(0, y1), ez), (u(0, y2), ez), (u(0, y2 - d), zg), (u(0, y1 + d), zg)], TILE)
    _poly(e, [(u(0, y1 + d), zg), (u(0, y2 - d), zg), (u(0, yc), rz)], JALI, lw=0.6)  # gablet: a teak jali lets the roof air out
    for k in range(1, 6):
        zz = zg + k * (rz - zg) / 6; half = (rz - zz) / TAN
        e.line(u(0, yc - half), zz, u(0, yc + half), zz, lw=0.25, color=WALLC)
    e.line(u(0, y1), ez, u(0, y2), ez, lw=1.2, color=BROWN)
    if not east:  # the west chaipu, seen face on
        cz = gable_eave_z()
        for cx1, cx2, cy1, cy2, side in ROOF["chaipu"]:
            if side == "W":
                top = cz + (cx2 - cx1) * TAN
                _poly(e, [(u(0, cy1), cz), (u(0, cy2), cz), (u(0, cy2), top), (u(0, cy1 + (cx2 - cx1)), top)], TILE, lw=0.5)
                e.line(u(0, cy1), cz, u(0, cy2), cz, lw=1.0, color=BROWN)
        if BALCONY:  # Bedroom 2's balcony, seen face on: slab edge, railing with a teak cap
            bx1, bx2, by1, by2 = BALCONY
            bz = LEVELS["FFL"] + LEVELS["upper_ffl"]
            _poly(e, [(u(0, by1), bz - LEVELS["slab"]), (u(0, by2), bz - LEVELS["slab"]), (u(0, by2), bz), (u(0, by1), bz)], colors.HexColor("#D9D4C8"), lw=0.6)
            n = int((by2 - by1) / 0.4)
            for k in range(n + 1):
                yy = by1 + k * (by2 - by1) / n
                e.line(u(0, yy), bz, u(0, yy), bz + 3.5, lw=0.3, color=INK)
            e.line(u(0, by1), bz + 3.5, u(0, by2), bz + 3.5, lw=1.4, color=BROWN)
            e.line(u(0, by1), bz + 0.3, u(0, by2), bz + 0.3, lw=0.4, color=INK)


def _front_gable(e, u):
    if ROOF.get("wing"):
        _front_wing(e, u)
    _front_porch(e, u)


def _front_wing(e, u):
    wx1, wx2, wa, wb = ROOF["wing"]
    wz, wr = wing_eave_z(), wing_ridge_z()
    _poly(e, [(u(0, wa), wz), (u(0, wb), wz), (u(0, wing_valley_y(wx1)), wr), (u(0, wa), wr)], TILE, lw=0.6)  # kitchen lean-to, seen from the road: its slope rising to the house
    for k in range(1, 5):
        zz = wz + k * (wr - wz) / 5
        e.line(u(0, wa), zz, u(0, wb + (wing_valley_y(wx1) - wb) * k / 5), zz, lw=0.25, color=BROWN)
    e.line(u(0, wa), wz, u(0, wb), wz, lw=1.0, color=BROWN)


def _front_porch(e, u):
    gx1, gx2, ya, yb = ROOF["gable"]
    gz, gr = gable_eave_z(), gable_ridge_z()
    yc, pd = (ya + yb) / 2, porch_gablet_d()
    pg = gr - ROOF["porch_gablet"]
    _poly(e, [(u(0, ya), gz), (u(0, yb), gz), (u(0, yb - pd), pg), (u(0, ya + pd), pg)], TILE, lw=0.6)  # the poomukham roof's east hip
    for k in range(1, 5):
        zz = gz + k * (pg - gz) / 5; inset = (zz - gz) / TAN
        e.line(u(0, ya + inset), zz, u(0, yb - inset), zz, lw=0.25, color=BROWN)
    e.line(u(0, ya), gz, u(0, yb), gz, lw=1.2, color=BROWN)  # fascia + gutter
    if ROOF["porch_gablet"] <= 0:  # a plain hip: no gablet, barge boards or kalasham
        pass
    else:
      _poly(e, [(u(0, ya + pd), pg), (u(0, yb - pd), pg), (u(0, yc), gr)], JALI, lw=0.6)  # gablet: a teak jali triangle over the main door
      for k in range(1, 4):
        zz = pg + k * (gr - pg) / 4; half = (gr - zz) / TAN
        e.line(u(0, yc - half), zz, u(0, yc + half), zz, lw=0.25, color=WALLC)
      e.poly([(u(0, ya + pd - 0.3), pg - 0.1), (u(0, yc), gr + 0.3), (u(0, yb - pd + 0.3), pg - 0.1)], lw=1.4, color=BROWN)  # carved barge boards
      for y0 in (ya + pd - 0.3, yb - pd + 0.3):  # scalloped fretwork valance under the barge boards
        n = 6
        for i in range(n):
            f = (i + 0.5) / n
            yy, zz = y0 + (yc - y0) * f, pg - 0.1 + (gr + 0.3 - pg + 0.1) * f - 0.3
            e.rect(*sorted((u(0, yy - 0.16), u(0, yy + 0.16))), zz - (0.3 if i % 2 else 0.18), zz, lw=0.2, fill=TEAK)
      e.rect(*sorted((u(0, yc - 0.15), u(0, yc + 0.15))), gr + 0.3, gr + 1.1, lw=0.4, fill=colors.HexColor("#C9A227"))  # brass kalasham
    for (px, p1), (_, p2) in zip(sorted(PILLARS, key=lambda p: p[1]), sorted(PILLARS, key=lambda p: p[1])[1:]):  # carved jali frieze between the pillars
        a_, b_ = sorted((u(0, p1 + 0.35), u(0, p2 - 0.35)))
        e.rect(a_, b_, F + 9.3 - 1.0, F + 9.3 - 0.25, lw=0.4, fill=JALI)


def _ground(e, u1, u2):
    e.line(u1, 0, u2, 0, lw=1.0)
    e.text("FINISHED GROUND", u1 + 3, -0.9, 4.4, color=GREY, anchor="l")


def _levels(e, u):
    for z, lab in ((0, "FGL +0'-0\""), (F, f"FFL {fmt_lvl(F)}"), (F + H, f"Slab / ring beam {fmt_lvl(F + H)}"), (U, f"Slab top {fmt_lvl(U)}"),
                   (UT, f"Truss kerb {fmt_lvl(UT)}"), (eave_z(), f"Eaves {fmt_lvl(eave_z())}"), (ridge_z(), f"Ridge {fmt_lvl(ridge_z())}")):
        if abs(z - U) < 0.01 and abs(U - (F + H)) < 0.6 and lab.startswith("Slab"):
            continue
        e.lvl(u, z, lab, 4.6)


def _outside_stair_south(e):
    """The outside stair seen from the south: the far flight behind, the near flight and the landings in front, MS railings."""
    rz = STAIR["rise"] / STAIR["risers"]; tr = STAIR["tread"]; conc = colors.HexColor("#D2CEC6"); far = colors.HexColor("#B9B5AD")
    def profile(x1, x2, sg, n, z0, solid):
        s0 = x1 if sg > 0 else x2
        pts = [(s0, z0)]
        for i in range(1, n):
            a = s0 + sg * (i - 1) * tr; b = s0 + sg * i * tr
            pts += [(a, z0 + i * rz), (b, z0 + i * rz)]
        end = s0 + sg * (n - 1) * tr
        if solid:
            pts += [(end, 0), (s0, 0)]
        else:
            pts += [(end, z0 + (n - 1) * rz - 0.6), (s0 + sg * tr, z0 + rz - 0.6)]
        return pts
    fl = sorted(STAIR["flights"], key=lambda f: -f[2])  # the far (north) flight first
    for x1, x2, y1, y2, d, n, z0 in fl:
        if d in ("N", "S"):  # seen end-on from the south: the stack of risers as one face
            e.rect(x1, x2, 0 if z0 < 2 else z0 - 0.6, z0 + n * rz, lw=0.4, fill=far if d == "S" else conc)
            continue
        sg = 1 if d == "E" else -1
        e.poly(profile(x1, x2, sg, n, z0, z0 == 0), lw=0.4, close=True, fill=far if y1 > 5 else conc)
    for x1, x2, y1, y2, z in STAIR["landings"]:
        if z > 0:
            e.rect(x1, x2, z - 0.5, z, lw=0.5, fill=conc)
            if z < U - 0.01:
                e.rect(x2 - 0.75, x2, 0, z - 0.5, lw=0.5, fill=conc)
    ys = min(l[2] for l in STAIR["landings"])  # the railing along the stair's south edge
    for ax, c, s_, e_ in STAIR["rails"]:
        if ax != "X" or abs(c - ys) > 0.01:
            continue
        pts = []
        x = s_
        while x <= e_ + 1e-6:
            z = None
            for x1, x2, y1, y2, d, n, z0 in STAIR["flights"]:
                if d in ("E", "W") and y1 <= ys + 0.25 <= y2 and x1 <= x <= x2:
                    sg = 1 if d == "E" else -1; s0 = x1 if sg > 0 else x2
                    z = z0 + rz * (1 + max(0, min(n - 1, (x - s0) * sg / tr)))
            for x1, x2, y1, y2, lz in STAIR["landings"]:
                if y1 <= ys + 0.25 <= y2 and x1 <= x <= x2:
                    z = lz if z is None else max(z, lz)
            if z is not None:
                pts.append((x, z))
            x += 0.25
        e.poly([(px, pz + 3.0) for px, pz in pts], lw=0.7, color=INK)
        e.poly([(px, pz + 0.3) for px, pz in pts], lw=0.3, color=INK)
        for i in range(0, len(pts), 2):
            px, pz = pts[i]
            e.line(px, pz + 0.3, px, pz + 3.0, lw=0.15, color=INK)
    e.text("OUTSIDE STAIR", 75, 14.6, 4.4, color=GREY)


def elevation(e, face):
    e_cur[0] = e
    f = FACES[face]
    u = f["u"]
    axis, c0 = f["line"]
    if face in ("S", "N"):
        _ground(e, u(8, 0) if face == "S" else u(77, 0), u(77, 0) if face == "S" else u(8, 0))
        lo, hi = sorted((u(12 - 0.375, 0), u(67 + 0.375, 0)))
        e.rect(lo, hi, 0, F, lw=0.6, fill=PLINTH)
        g = _wall_span("G", axis, c0); up = _wall_span("F1", axis, c0)
        ga, gb = sorted((u(g[0] - 0.375, 0), u(g[1] + 0.375, 0)))
        e.rect(ga, gb, F, F + H, lw=0.6, fill=WALLC)
        if face == "S":  # exposed brick kitchen front, wrapped round the corner
            e.rect(*sorted((u(61, 0), u(67.375, 0))), F, F + H, lw=0.6, fill=LAT)
        if face == "N":  # verandah and kitchen front, set back
            a, b = sorted((u(61, 0), u(67.375, 0)))
            e.rect(a, b, F, F + H, lw=0.3, fill=BACKC)
            for px, py in PILLARS:
                if py > 24:
                    e.rect(u(px, 0) - 0.33, u(px, 0) + 0.33, LEVELS["poomukham"], PILLAR_TOP, lw=0.5, fill=TEAK)
        ua, ub = sorted((u(up[0] - 0.375, 0), u(up[1] + 0.375, 0)))
        e.rect(ua, ub, U, UT, lw=0.6, fill=WALLC)
        terrace_open = up[1] < 60  # this side of the front is open terrace, not wall
        if terrace_open:  # back wall of the covered terrace, seen through the open front
            a, b = sorted((u(up[1] + 0.375, 0), u(61, 0)))
            e.rect(a, b, U, UT - 0.75, lw=0.3, fill=DARK)
        e.line(min(ga, ua), F + H, max(gb, ub), F + H, lw=0.4, color=GREY)  # band at first-floor level
        with on_floor("F1"):
            for ax, cc, s_, e_ in RAILS:
                if (ax, cc) == (axis, c0):
                    a, b = sorted((u(s_ - (0.375 if s_ < 40 else 0), 0), u(e_ + (0.4 if e_ > 60 else 0), 0)))
                    _rail_band(e, a, b, U, UT - 0.75, is_jali_rail(ax, cc, s_))
        _posts(e, lambda x, y: u(x, 0), [p for p in TERRACE_POSTS if abs(p[1] - c0) < 0.5])
        if terrace_open:
            e.rect(*sorted((u(up[1] + 0.375, 0), u(61.4, 0))), UT - 0.75, UT, lw=0.5, fill=colors.HexColor("#7A7A7A"))  # steel edge beam
        _openings_on(face, u, True)
        _roof_long(e, u, face)
        if face == "S" and STAIR.get("outside"):
            _outside_stair_south(e)
        _levels(e, min(u(10, 0), u(71, 0)) - 1.0)
        e.hdim(lo, hi, -2.4, f"{fmt_ft(67 - 12 + 0.75)} incl. walls", 5)
    else:
        east = face == "E"
        _ground(e, u(0, -1) if east else u(0, 28), u(0, 28) if east else u(0, -1))
        lo, hi = sorted((u(0, 3 - 0.375), u(0, 25 + 0.375)))
        e.rect(lo, hi, 0, F, lw=0.6, fill=PLINTH)
        if east:
            ly = max(w[3] for w in WALLS_F1 if (w[0], w[1]) == ("Y", 61)) if any((w[0], w[1]) == ("Y", 61) for w in WALLS_F1) else 3 - 0.375
            ta, tb = sorted((u(0, ly), u(0, 25.375)))
            e.rect(ta, tb, U, UT, lw=0.4, fill=DARK)  # covered terrace, open to the east behind its railing
            _rail_band(e, *sorted((u(0, ly), u(0, 25.4))), U, UT - 0.75)
            for ax, cc, s_, e_ in RAILS_F1:
                if (ax, cc, s_) in FULL_JALI_RAILS:  # full-height teak jali in front of the terrace laundry
                    e.rect(*sorted((u(0, max(s_, ly)), u(0, e_))), U, UT - 0.75, lw=0.5, fill=JALI)
            e.rect(ta, tb, UT - 0.75, UT, lw=0.5, fill=TEAK)  # edge beam cased in a teak fascia
            if KERB_F1:
                e.rect(*sorted((u(0, KERB_F1[2]), u(0, KERB_F1[3]))), U, U + KERB_F1[4], lw=0.5, fill=WALLC)  # solid kerb wall over the kitchen lean-to (its flashing)
            if ly > 3:  # the theatre's east wall and window
                e.rect(*sorted((u(0, 3 - 0.375), u(0, ly))), U, UT, lw=0.6, fill=WALLC)
                for w in WINDOWS_F1:
                    if (w[1], w[2]) == ("Y", 61):
                        _window(e, *sorted((u(0, w[3]), u(0, w[4]))), w, U, True)
            _posts(e, lambda x, y: u(0, y), [p for p in TERRACE_POSTS if p[0] > 60])
            a, b = sorted((u(0, 3 - 0.375), u(0, 12.5)))
            e.rect(a, b, F, F + H, lw=0.6, fill=LAT)
            a, b = sorted((u(0, 12.5), u(0, 25.375)))
            e.rect(a, b, F, F + H, lw=0.3, fill=BACKC)
            for d in DOORS:
                if d[0] == "D01":
                    e.rect(u(0, d[3]), u(0, d[4]), F, F + 7, lw=0.5, fill=TEAK); e.text("D01", u(0, (d[3] + d[4]) / 2), F + 7.7, 4.2, color=ACC)
            for w in WINDOWS:
                if w[0] in ("W08", "W17", "W46"):
                    _window(e, *sorted((u(0, w[3]), u(0, w[4]))), w, F, shade=w[0] == "W08")
            for fid in ("F69",):
                ar = next(x for x in FURNITURE if x[0] == fid)
                e.rect(u(0, ar[5]), u(0, ar[6]), LEVELS["poomukham"], LEVELS["poomukham"] + 1.5, lw=0.4, fill=PLINTH)
            for px, py in PILLARS:
                if px > 66:
                    e.rect(u(0, py) - 0.33, u(0, py) + 0.33, LEVELS["poomukham"], PILLAR_TOP, lw=0.5, fill=TEAK)
            stp = next(x[3] for x in SITE_FEATURES if x[0] == "STEPS")
            sy = (stp[2] + stp[3]) / 2
            for ch in [x[3] for x in SITE_FEATURES if x[0] in ("CHEEK1", "CHEEK2")]:  # brick cheek walls with black granite tops
                e.rect(*sorted((u(0, ch[2]), u(0, ch[3]))), 0, 1.35, lw=0.4, fill=LAT)
                e.rect(*sorted((u(0, ch[2] - 0.08), u(0, ch[3] + 0.08))), 1.35, 1.55, lw=0.4, fill=colors.HexColor("#2E3236"))
            for i, hw in enumerate((3.0, 2.5, (stp[3] - stp[2]) / 2)):  # the steps flare: 6 ft at the bottom, 5 ft, then 3'-7" between the pillars
                e.rect(*sorted((u(0, sy - hw), u(0, sy + hw))), i * LEVELS["riser"], (i + 1) * LEVELS["riser"], lw=0.4, fill=colors.HexColor("#CFC8BC"))
            _front_gable(e, u)
        else:
            e.rect(lo, hi, F, F + H, lw=0.6, fill=WALLC)
            up = _wall_span("F1", "Y", 12)
            a, b = sorted((u(0, up[0] - 0.375), u(0, up[1] + 0.375)))
            e.rect(a, b, U, UT, lw=0.6, fill=WALLC)
            with on_floor("F1"):
                for ax, cc, s_, e_ in RAILS:
                    if (ax, cc) == ("Y", 12):
                        a, b = sorted((u(0, s_), u(0, e_ + 0.375)))
                        _rail_band(e, a, b, U, UT - 0.75)
            _openings_on(face, u, False)
            px1, px2, py1, py2 = next(x[3] for x in SITE_FEATURES if x[0] == "PERGOLA")
            a, b = sorted((u(0, py1), u(0, py2)))
            e.rect(a, b, 8.5, 9.1, stroke=colors.HexColor("#6F8E4A"), lw=0.5, dash=(2, 1))
            for yy in (py1, (py1 + py2) / 2, py2):
                e.line(u(0, yy), 0, u(0, yy), 8.5, lw=0.5, color=colors.HexColor("#6F8E4A"), dash=(2, 1))
            e.text("CREEPER PERGOLA (IN FRONT)", (a + b) / 2, 9.7, 4.2, color=colors.HexColor("#4F6E34"))
        _roof_end(e, u, east)
        _levels(e, min(u(0, 0.5), u(0, 27.5)) - 1.0)
        e.hdim(lo, hi, -2.4, "22'-9\" incl. walls", 5)


def sheet_elev_long(c):
    s = Sheet(c, "A-201", "North and south elevations", "1:100")
    for i, face in enumerate(("N", "S")):
        e = Elev(s, 100, 22 * mm, (166 - i * 128) * mm)
        elevation(e, face)
        s.note(FACES[face]["title"].upper(), 22 * mm, (166 - i * 128 + 106) * mm, 9, INK, "Helvetica-Bold")
    s.note("Two-tier roof: the main hipped roof on steel trusses over the slab (a ventilated attic), the low hipped poomukham roof over the 8 ft verandah, and the chaipu along the south and west walls. The kitchen front has a flat roof terrace, reached by the outside stair. Brown line = fascia with gutter.", 22 * mm, 20 * mm, 7, GREY)
    c.showPage()


def sheet_elev_short(c):
    s = Sheet(c, "A-202", "East (road) and west elevations", "1:100")
    for i, face in enumerate(("E", "W")):
        e = Elev(s, 100, (60 + i * 140) * mm, 112 * mm)
        elevation(e, face)
        s.note(FACES[face]["title"].upper(), (40 + i * 140) * mm, 225 * mm, 9, INK, "Helvetica-Bold")
    tips = ["A single-storey house: one hipped tile roof on light steel trusses over the RCC slab, the poomukham's gable roof meeting it in valleys over the verandah. The kitchen front has a flat roof terrace with the solar panels, reached by the outside stair in front of it, plain MS railings on both.",
            "Plinth face clad 2 ft in rough stone: the splash zone stays clean and does not erode.",
            "West wall: only a high louvred jali vent over the master's wardrobe faces the afternoon sun; the creeper pergola and the chaipu shade the wall.",
            "Entrance: 3 even risers of 7-1/3 in, 12 in treads, flamed granite with a nosing, handrails both sides; foot-wash tap beside the steps."]
    s.bullets(tips, 40 * mm, 80 * mm, 285 * mm, 7)
    c.showPage()


# ---------- sections ----------
def _cut_walls(axis_cut, c0):
    """Walls of the floor being drawn crossed by a section line. axis_cut 'X' = cut at x=c0 (walls running along X are crossed)."""
    return [(w, w[1]) for w in WALLS if w[0] == axis_cut and w[2] - 0.4 <= c0 <= w[3] + 0.4]


def section(e, name):
    axis, c0, _ = SECTIONS[name]
    # u = y for A-A (cut at x), u = x for B-B (cut at y)
    if axis == "X":
        rng = (-1.0, SITE["w"] + 1)
        zfun = lambda u_: roof_z(c0, u_)
        span = lambda r: (r[4], r[5])
        inside = lambda r: r[2] <= c0 <= r[3]
        eaves = (ROOF["hip"][2], ROOF["hip"][3])
        hu1, hu2 = 3, 25
    else:
        rng = (8.0, SITE["l"] - 3)
        zfun = lambda u_: roof_z(u_, c0)
        span = lambda r: (r[2], r[3])
        inside = lambda r: r[4] <= c0 <= r[5]
        eaves = (ROOF["hip"][0], ROOF["gable"][1])
        hu1, hu2 = 12, 67
    _ground(e, *rng)
    e.rect(hu1, hu2, 0, F - 0.33, stroke=None, fill=colors.HexColor("#E6DDC8"))
    e.text("compacted moorum / gravel fill (no black soil)", (hu1 + hu2) / 2, F / 2 - 0.2, 4.4, color=GREY)
    # first-floor slab where the cut crosses it
    for x1, x2, y1, y2 in SLAB_F1:
        if (axis == "X" and x1 <= c0 <= x2) or (axis == "Y" and y1 <= c0 <= y2):
            a, b = (y1, y2) if axis == "X" else (x1, x2)
            e.rect(a, b, U - LEVELS["slab"], U, lw=0.5, fill=colors.HexColor("#9A9A9A"))
    for fl, base in FLOORS:
        with on_floor(fl):
            walls = _cut_walls(axis, c0)
            top = base + (H if fl == "G" else LEVELS["upper_wall_top"])
            if fl == "G":
                for w, c in walls:
                    t = wall_t(w)
                    e.rect(c - 1.4, c + 1.4, -4.5, -3.8, lw=0.4, dash=(2, 1))      # footing (engineer)
                    e.rect(c - t / 2, c + t / 2, -3.8, 0, lw=0.3, dash=(2, 1))
                    e.rect(c - t / 2 - 0.05, c + t / 2 + 0.05, F - 1.25, F - 0.33, lw=0.5, fill=colors.HexColor("#9A9A9A"))  # plinth beam
            rooms = [r for r in ROOMS if inside(r)]
            for r in rooms:
                a, b = span(r)
                fl_z = floor_level(r[0])
                if fl == "G":
                    e.rect(a, b, fl_z - 0.33, fl_z, lw=0.4, fill=colors.HexColor("#CFCFCF"))
                kind, v = CEILINGS[r[0]]
                if kind == "flat":
                    e.line(a + 0.2, base + v, b - 0.2, base + v, lw=0.6, color=BLUE)
                elif r[0] not in ("R06", "R61"):
                    pts = [(a + (b - a) * i / 20, zfun(a + (b - a) * i / 20) - 0.75) for i in range(21)]
                    e.poly(pts, lw=0.6, color=BLUE, dash=(2, 1))
                e.text(short_name(r[1]).upper(), (a + b) / 2, base + 4, 4.6, "Helvetica-Bold")
                e.text((f"ceiling {fmt_ft(v)}" if kind == "flat" else v), (a + b) / 2, base + 3.1, 4.0, color=BLUE)
            for w, c in walls:
                t = wall_t(w)
                a0, b0 = c - t / 2, c + t / 2
                hits = [(k, rec) for (s_, e_, k, rec) in openings_for(w[0], w[1], w[2], w[3]) if s_ <= c0 <= e_]
                gaps = [(base + (0 if k == "door" else rec[5]), base + (7 if k == "door" else rec[6])) for k, rec in hits]
                z = base
                for g1, g2 in sorted(gaps):
                    if g1 > z: e.rect(a0, b0, z, g1, lw=0.6, fill=HATCH)
                    z = g2
                e.rect(a0, b0, z, top, lw=0.6, fill=HATCH)
                e.rect(a0 - 0.05, b0 + 0.05, top - 0.75, top, lw=0.5, fill=colors.HexColor("#8A8A8A"))  # ring beam / band
            for ax, cc, s_, e_ in RAILS:
                if ax == axis and s_ - 0.2 <= c0 <= e_ + 0.2:
                    e.rect(cc - 0.15, cc + 0.15, base, base + 3.5, lw=0.5, fill=colors.HexColor("#8E6B4E"))
    # stair (section B crosses both flights)
    st = STAIR  # the outside stair, cut where the section line crosses it
    rz = st["rise"] / st["risers"]
    if axis == "Y":
        for x1, x2, y1, y2, dr, n, z0 in st["flights"]:
            if dr in ("E", "W") and y1 <= c0 <= y2:
                for k in range(n):
                    a = x1 + (k - 1) * st["tread"] if dr == "E" else x2 - k * st["tread"]
                    a, b = (max(a, x1), min(a + st["tread"], x2)) if dr == "E" else (max(a - st["tread"], x1), min(a, x2))
                    if b > a:
                        e.rect(a, b, z0 + k * rz + rz - 0.5, z0 + (k + 1) * rz, lw=0.4, fill=colors.HexColor("#CFC8BC"))
            if dr in ("N", "S") and y1 <= c0 <= y2:  # cut across a north-south flight: one step and its waist
                s0 = y1 if dr == "N" else y2
                k = max(0, min(n - 1, int(abs(c0 - s0) / st["tread"])))
                e.rect(x1, x2, (0 if z0 < 2 else z0 + k * rz - 0.5), z0 + (k + 1) * rz, lw=0.4, fill=colors.HexColor("#CFC8BC"))
        for x1, x2, y1, y2, z in st["landings"]:
            if y1 <= c0 <= y2 and z > 0:
                e.rect(x1, x2, z - 0.5, z, lw=0.4, fill=colors.HexColor("#CFC8BC"))
        if any(f[2] <= c0 <= f[3] for f in st["flights"]):
            e.text("OUTSIDE STAIR", 70.9, 3.2, 4.0)
        stp = next(x[3] for x in SITE_FEATURES if x[0] == "STEPS")
        if stp[2] <= c0 <= stp[3]:
            for i in range(3):
                e.rect(stp[0] + i * 0.8, stp[0] + 2.4, i * LEVELS["riser"], (i + 1) * LEVELS["riser"], lw=0.3, fill=colors.HexColor("#CFC8BC"))
    # roof profile and trusses
    n = 160
    us = [eaves[0] + (eaves[1] - eaves[0]) * i / n for i in range(n + 1)]
    pts = [(u_, zfun(u_)) for u_ in us if zfun(u_) is not None]
    e.poly(pts + [(p, z - 0.45) for p, z in reversed(pts)], lw=0.6, close=True, fill=TILE)
    blocks = [((3, 25) if axis == "X" else (12, 61), UT)]
    if axis == "Y":
        blocks.append(((61, 67), F + H))
    for (wa, wb), zc in blocks:
        e.line(wa, zc, wb, zc, lw=0.5, color=BROWN)  # truss bottom chord
        k = 4
        while k < (wb - wa):
            uu = wa + k
            zt = zfun(uu)
            if zt is not None and zt - 0.45 > zc:
                e.line(uu, zc, uu, zt - 0.45, lw=0.3, color=BROWN)
            k += 4
    if axis == "Y":
        e.text("solar panels on the terrace", 64, U + 3.2, 4.2, color=GREY)
    for edge, sgn in ((hu1 - 0.375, -1), (hu2 + 0.375, 1)):
        e.poly([(edge, 0.25), (edge + sgn * 3, 0.05), (edge + sgn * 3, -0.2), (edge, -0.2)], lw=0.4, close=True, fill=colors.HexColor("#CFCFCF"))
    _levels(e, rng[0] - 0.3)


SECTION_NOTES = [
    "Clay tiles on battens, membrane, 50 mm insulation, cement-fibre deck on purlins; the attic between the slab and the roof ventilated at the gablets and soffits.",
    "Main roof trusses bolted to a 1'-6\" RCC kerb on the slab (re-erected on the first floor when it is built); poomukham and chaipu trusses to the ground-floor ring beam (cyclone uplift).",
    "RCC slab over the whole ground floor, the future first floor; the frame and footings are sized for it. Over the kitchen front it is an open roof terrace, waterproofed.",
    "RCC lintel band at door-head level (seismic zone III). AAC walls in an RCC frame; mesh over every block-to-concrete joint.",
    "Rooms have a plastered slab soffit at about 9'-5\" (blue); baths have moisture-resistant false ceilings at 8'-6\".",
    "Outside RCC dog-leg stair from the verandah, 17 risers of about 7.2 in, 10 in treads; MS railings with handrails both sides.",
    "Plinth beam with DPC; plinth fill of compacted moorum, never black soil; anti-termite treatment at every layer.",
    "Footings dashed and indicative only: type and depth by the engineer after the soil test (sized for two storeys).",
]


def sheet_sections(c):
    s = Sheet(c, "A-301", "Sections A-A and B-B", "1:100")
    e = Elev(s, 100, 22 * mm, 158 * mm)
    section(e, "B")
    s.note("SECTION B-B: " + SECTIONS["B"][2].upper(), 32 * mm, 272 * mm, 8, INK, "Helvetica-Bold")
    e = Elev(s, 100, 40 * mm, 36 * mm)
    section(e, "A")
    s.note("SECTION A-A: " + SECTIONS["A"][2].upper(), 32 * mm, 146 * mm, 8, INK, "Helvetica-Bold")
    s.bullets(SECTION_NOTES, 160 * mm, 140 * mm, 165 * mm, 6.8, title="Section notes")
    c.showPage()
