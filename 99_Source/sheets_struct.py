"""Structural sheet S-101: preliminary column and beam layout for both floors, from COLUMNS and BEAMS in model.py."""
from sheetlib import *

BEAM_COL = {"first floor": BLUE, "roof": RED}
GRID_X = [12, 20.5, 28, 34.5, 42, 49, 53, 61]
GRID_Y = [3, 12.33, 15, 25]
LABEL_AT = {  # column label offsets (dx, dy, anchor) where the default (up and right) would clash
    "C1": (0.7, 0.9, "l"), "C8": (-0.6, -0.5, "r"), "C9": (0.6, -0.8, "l"),
    "C10": (0.75, -0.8, "l"), "C11": (-0.6, -0.1, "r"), "C12": (0.6, -0.55, "l"), "C13": (-0.6, 0.35, "r"),
    "C14": (0.6, 0, "l"), "C15": (0.7, -0.95, "l"), "C16": (0.7, -0.95, "l"),
    "C17": (0.7, -0.95, "l"), "C18": (-0.7, -0.95, "r"), "C19": (-0.7, -0.95, "r"),
}


def _mm(ft):
    return {0.75: "230", 1.0: "300", 1.5: "450"}.get(ft, f"{ft * 304.8:.0f}")


def _runs(cid):
    return COLUMN_RUNS.get(cid, "G+F1")


def _post(pl, x, y, h=0.3):
    """Steel terrace post: open square with a cross."""
    pl.rect(x - h, x + h, y - h, y + h, stroke=BROWN, lw=0.6, fill=WHITE)
    pl.line(x - h, y - h, x + h, y + h, lw=0.4, color=BROWN); pl.line(x - h, y + h, x + h, y - h, lw=0.4, color=BROWN)


def _pillar(pl, x, y):
    pl.circle(x, y, 0.4, lw=0.6, color=BROWN, fill=colors.HexColor("#C8A97E"))


def _grid(pl, y_top, x_left):
    for i, gx in enumerate(GRID_X):
        pl.line(gx, 1.2, gx, y_top - 0.9, lw=0.2, color=GREY, dash=(4, 1, 1, 1))
        pl.circle(gx, y_top, 0.75, lw=0.4, color=GREY, fill=WHITE)
        pl.text(str(i + 1), gx, y_top, 5.5, "Helvetica-Bold", GREY)
    for j, gy in enumerate(GRID_Y):
        pl.line(x_left + 0.9, gy, 68.5, gy, lw=0.2, color=GREY, dash=(4, 1, 1, 1))
        pl.circle(x_left, gy, 0.75, lw=0.4, color=GREY, fill=WHITE)
        pl.text("ABCD"[j], x_left, gy, 5.5, "Helvetica-Bold", GREY)


def _walls_light(pl):
    for x1, x2, y1, y2 in wall_rects():
        pl.rect(x1, x2, y1, y2, stroke=None, fill=LIGHT)
    for (x1, x2, y1, y2), *_ in opening_rects():  # openings as thin outlines, so the gaps read as doors and windows
        pl.rect(x1, x2, y1, y2, stroke=colors.HexColor("#B8B8B8"), lw=0.2)


def _column(pl, c, solid=True):
    cid, x, y, w, d, _ = c
    if solid:
        pl.rect(x - w / 2, x + w / 2, y - d / 2, y + d / 2, stroke=INK, fill=INK, lw=0.2)
    else:
        pl.rect(x - w / 2, x + w / 2, y - d / 2, y + d / 2, stroke=GREY, lw=0.5, dash=(1, 0.8))
    dx, dy, an = LABEL_AT.get(cid, (0.6, 0.75, "l"))
    pl.text(cid, x + dx, y + dy, 5.2, "Helvetica-Bold", INK if solid else GREY, an)


def _beams(pl, level, tags=True):
    col = BEAM_COL[level]
    for b in BEAMS:
        bid, lv, x1, y1, x2, y2, _ = b
        if lv != level:
            continue
        pl.line(x1, y1, x2, y2, lw=0.7, color=col, dash=(3, 1.6))
        if tags:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            if bid in BEAM_TAG_AT:
                mx, my = BEAM_TAG_AT[bid]
            if x1 == x2:
                px, py = pl.p(mx - 0.45, my); c = pl.c; c.saveState(); c.translate(px, py); c.rotate(90)
                c.setFillColor(col); c.setFont("Helvetica", 4.4); c.drawCentredString(0, 0, bid); c.restoreState()
            else:
                pl.text(bid, mx, my + 0.5, 4.4, color=col)


BEAM_TAG_AT = {  # where a beam's tag would land on a column or another tag
    "FB1": (47.5, 3), "FB2": (45.5, 25), "FB3": (12, 20), "FB4": (61, 8), "FB5": (28, 17.5), "FB6": (34.5, 8), "FB7": (42, 6),
    "FB8": (39, 12.33), "FB9": (57.5, 12.33), "FB11": (49, 17), "FB12": (24.5, 15), "FB13": (20.5, 20), "FB14": (31.25, 18),
    "RB1": (47.5, 3), "RB2": (45.5, 25), "RB3": (12, 20), "RB4": (28, 17.5), "RB5": (34.5, 7.5), "RB6": (34.5, 22), "RB7": (42, 6),
    "RB8": (39, 12.33), "RB9": (61, 6), "RB10": (49, 17), "RB11": (24.5, 15), "RB12": (20.5, 20), "RB13": (31.25, 11.5), "RB14": (31.25, 18),
    "RB15": (64, 3), "RB16": (67, 7.5), "RB17": (64, 12.5),
}


def sheet_structure(c):
    s = Sheet(c, "S-101", "Structural frame (preliminary)", "1:100")
    x_left = 9.0
    # ---------- first floor: columns, roof ring beams, terrace posts ----------
    pf = Plan(s, 100, 30 * mm - 12 * 304.8 / 100 * mm, 182 * mm)
    with on_floor("F1"):
        for x1, x2, y1, y2 in SLAB_F1:
            pf.rect(x1, x2, y1, y2, stroke=None, fill=colors.HexColor("#F4F4F4"))
        sx1, sx2, sy1, sy2 = 34.5, 42, 3, 12.33
        pf.rect(sx1, sx2, sy1, sy2, stroke=None, fill=WHITE)
        pf.void(sx1, sx2, sy1, sy2)
        pf.text("STAIR WELL", (sx1 + sx2) / 2, 5.0, 4.4, "Helvetica-Bold", GREY)
        _grid(pf, 27.6, x_left)
        _walls_light(pf)
        _beams(pf, "roof")
        for col in COLUMNS:
            run = _runs(col[0])
            if run == "G":
                _column(pf, col, solid=False)
            elif run == "G+F1":
                _column(pf, col)
        for col in COLUMNS:
            if _runs(col[0]) in ("G+stub", "stub"):
                _column(pf, col)
        for x, y in TERRACE_POSTS:
            _post(pf, x, y)
        pf.text("COVERED TERRACE", 55.5, 19.5, 4.6, "Helvetica-Bold", GREY)
        pf.text("THEATRE", 48.5, 8.0, 4.6, "Helvetica-Bold", GREY)
        pf.text("KITCHEN FRONT", 64.0, 8.6, 4.0, color=GREY)
        pf.text("ROOF BELOW", 64.0, 7.8, 4.0, color=GREY)
    s.note("FIRST FLOOR: columns, roof ring beams (dashed red) at " + fmt_lvl(floor_base("F1") + LEVELS["upper_wall_top"])
           + ", steel posts for the terrace roof", 30 * mm, 176 * mm, 8, INK, "Helvetica-Bold")

    # ---------- ground floor: columns, first-floor beams above, verandah pillars ----------
    pg = Plan(s, 100, 30 * mm - 12 * 304.8 / 100 * mm, 82 * mm)
    with on_floor("G"):
        _grid(pg, 27.6, x_left)
        _walls_light(pg)
        _beams(pg, "first floor")
        for col in COLUMNS:
            if _runs(col[0]) != "stub":
                _column(pg, col)
        for x, y in PILLARS:
            _pillar(pg, x, y)
        pg.text("TIMBER PILLARS", 70.4, 11.4, 4.4, color=BROWN)
        pg.text("ON PLINTH BEAM", 70.4, 10.5, 4.4, color=BROWN)
        pg.text("VERANDAH", 66.0, 19.5, 4.6, "Helvetica-Bold", GREY)
        pg.text("KITCHEN", 63.8, 7.5, 4.6, "Helvetica-Bold", GREY)
        pg.text("LIVING", 52.0, 19.5, 4.6, "Helvetica-Bold", GREY)
        pg.text("DINING", 47.5, 8.0, 4.6, "Helvetica-Bold", GREY)
        pg.text("STAIR", 38.25, 8.0, 4.6, "Helvetica-Bold", GREY)
        pg.text("MASTER", 20.5, 9.0, 4.6, "Helvetica-Bold", GREY)
        pg.text("DEN", 17.0, 21.0, 4.6, "Helvetica-Bold", GREY)
    for a, b in zip(GRID_X, GRID_X[1:]):
        pg.hdim(a, b, -0.4, size=4.6)
    s.note("GROUND FLOOR: columns, first-floor beams above (dashed blue) at " + fmt_lvl(floor_base("F1")) + ", cast with the slab",
           30 * mm, 70 * mm, 8, INK, "Helvetica-Bold")

    # ---------- column schedule ----------
    rows = [["ID", "Centre x, y (ft)", "Size (mm)", "Runs"]]
    for cid, x, y, w, d, _ in COLUMNS:
        lo, hi = column_span(cid)
        run = {"G+F1": "Footing to roof ring beam", "G": "Footing to ground-floor ring beam",
               "G+stub": "Footing to slab + stub for steel post", "stub": "Stub on beam FB2 for steel post"}[_runs(cid)]
        rows.append([cid, f"{x:g}, {y:g}", f"{_mm(w)} x {_mm(d)}", f"{run}, top {fmt_lvl(hi)}"])
    tx = 224 * mm
    h = s.table(rows, [9, 23, 17, 58], tx, PH - 22 * mm, "Column schedule (preliminary; size = along x by along y)", size=6.2)

    # ---------- legend ----------
    k = 304.8 / 100 * mm
    ly = PH - 22 * mm - h - 8 * mm
    s.note("Legend", tx, ly, 9, INK, "Helvetica-Bold"); ly -= 5 * mm

    def swatch(kind):
        def fn(x, y):
            cv = s.c
            if kind == "col":
                cv.setFillColor(INK); cv.rect(x + 1.5 * mm, y - 1.1 * mm, 0.75 * k, 1.0 * k, stroke=0, fill=1)
            elif kind == "below":
                cv.setStrokeColor(GREY); cv.setLineWidth(0.5); cv.setDash(1, 0.8); cv.rect(x + 1.5 * mm, y - 1.1 * mm, 0.75 * k, 1.0 * k, stroke=1, fill=0); cv.setDash()
            elif kind in ("first floor", "roof"):
                cv.setStrokeColor(BEAM_COL[kind]); cv.setLineWidth(0.7); cv.setDash(3, 1.6); cv.line(x, y + 0.4 * mm, x + 6 * mm, y + 0.4 * mm); cv.setDash()
            elif kind == "post":
                h_ = 0.3 * k; cx, cy = x + 3 * mm, y + 0.4 * mm
                cv.setStrokeColor(BROWN); cv.setFillColor(WHITE); cv.setLineWidth(0.6); cv.rect(cx - h_, cy - h_, 2 * h_, 2 * h_, stroke=1, fill=1)
                cv.setLineWidth(0.4); cv.line(cx - h_, cy - h_, cx + h_, cy + h_); cv.line(cx - h_, cy + h_, cx + h_, cy - h_)
            elif kind == "pillar":
                cv.setStrokeColor(BROWN); cv.setFillColor(colors.HexColor("#C8A97E")); cv.setLineWidth(0.6); cv.circle(x + 3 * mm, y + 0.4 * mm, 0.4 * k, stroke=1, fill=1)
            elif kind == "wall":
                cv.setFillColor(LIGHT); cv.rect(x, y - 0.4 * mm, 6 * mm, 1.6 * mm, stroke=0, fill=1)
        return fn
    ly = s.legend([(swatch("col"), "RCC column, solid (230 x 300 mm unless scheduled)"),
                   (swatch("below"), "RCC column below only (first floor plan): stops at the slab"),
                   (swatch("first floor"), "First-floor beam (FB), cast with the slab"),
                   (swatch("roof"), "Roof ring beam (RB) on top of the walls"),
                   (swatch("post"), "Galvanised steel terrace post on an RCC stub"),
                   (swatch("pillar"), "Timber verandah pillar on the plinth beam (not RCC)"),
                   (swatch("wall"), "AAC infill walls (not load-bearing), openings outlined")], tx, ly, 6.4)
    s.note("Plinth beams (PB) run under every ground-floor wall and the verandah edge, tying every", tx, ly - 1 * mm, 6.4, GREY)
    s.note("footing column both ways; not drawn, they follow the walls on A-102.", tx, ly - 4.5 * mm, 6.4, GREY)

    # ---------- notes ----------
    notes = [
        "<b>Preliminary.</b> Column positions are set from the architecture so that no column stands in a door or a window on either floor; "
        "sizes are indicative only (columns 230 x 300 mm, first-floor beams about 230 x 380-450 mm, plinth and ring beams 230 x 300 mm). "
        "The structural engineer analyses the frame and sizes and details every member (IS 456, IS 1893 zone III, IS 13920 ductile detailing).",
        "<b>Footings follow the soil test.</b> Black cotton soil is likely: isolated footings taken below the active zone (often 1.5-2.5 m) "
        "on a sand / moorum cushion, or under-reamed piles, as the engineer decides; no footing left on black soil; plinth beams tie every column.",
        "<b>Theatre columns.</b> C5 at (42, 3) as the stage-1 note; C9 sits 0.3 ft east of (42, 12.33) to clear the stair-well jali W58. "
        "The theatre runs the full width to x 61 (the east balcony was dropped), so its east wall stands on columns C7 and C11 at the corners and on edge beam FB4 between them; C6 and C10 on the kitchen-dining wall break its long walls into 11 and 8 ft spans.",
        "<b>Long spans.</b> North wall C17-C18, 14.5 ft (the windows W51, W55 and W47 leave no pier); x 28 line: one column (C13) between the master and den doors, the four doors leaving no other pier; cross beams at y 11.5 and y 18 tie it to the x 34.5 columns. The y 15 beam spans 16 ft from C12 to C13 and the north wall 16 ft from C15 to C16; the x 20.5 wall beam rests on both. "
        "Beams FB4 and FB11-FB13 carry the upstairs walls that have no wall below; the store wall (y 11.5) stands on the slab over the master bath wall.",
        "<b>Terrace roof.</b> One steel post at its north-east corner, on column stub C19; the theatre corner column C11 carries its south-east corner "
        "and the upstairs living's corner (C18) its north-west one, so the north edge beam spans 12 ft with no mid post. Kitchen front and verandah are single storey: the kitchen front has no columns, its 9 in load-bearing brick walls carry an RCC bond beam "
        "and the light lean-to roof; the verandah has its four timber pillars on the plinth beam.",
    ]
    s.bullets(notes, 20 * mm, 63 * mm, 200 * mm, 6.3)
    pg.scalebar(tx, 20 * mm)
    c.showPage()
