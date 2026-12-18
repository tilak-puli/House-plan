import math
from model import *

EPS = 1e-6
TAN = math.tan(math.radians(ROOF["pitch"]))


def wall_type(w):
    axis, c, s, e = w
    if (axis, c) in EXTERIOR or w in EXTRA_EXT_WALLS:
        return "EXT"
    return "WET" if w in WET_WALLS else "INT"


def wall_t(w):
    return WALL_TYPES[wall_type(w)][0]


def openings_for(axis, c, s, e):
    out = []
    for d in DOORS:
        if d[1] == axis and abs(d[2] - c) < EPS and d[3] >= s - EPS and d[4] <= e + EPS:
            out.append((d[3], d[4], "door", d))
    for w in WINDOWS:
        if w[1] == axis and abs(w[2] - c) < EPS and w[3] >= s - EPS and w[4] <= e + EPS:
            out.append((w[3], w[4], "window", w))
    return sorted(out, key=lambda o: o[0])


def seg_rect(axis, c, a, b, t=T):
    t = t / 2
    if axis == "X":
        return (a, b, c - t, c + t)
    return (c - t, c + t, a, b)


def wall_rects(with_type=False):
    """Solid wall pieces (x1,x2,y1,y2) after removing door/window openings."""
    rects = []
    for w in WALLS:
        axis, c, s, e = w
        t = wall_t(w)
        ops = openings_for(axis, c, s, e)
        cur = s - t / 2
        end = e + t / 2
        pieces = []
        for a, b, _, _ in ops:
            if a > cur:
                pieces.append(seg_rect(axis, c, cur, a, t))
            cur = max(cur, b)
        if end > cur:
            pieces.append(seg_rect(axis, c, cur, end, t))
        rects += [(p, wall_type(w)) for p in pieces] if with_type else pieces
    return rects


def opening_rects():
    out = []
    for w in WALLS:
        axis, c, s, e = w
        for a, b, kind, rec in openings_for(axis, c, s, e):
            out.append((seg_rect(axis, c, a, b, wall_t(w)), kind, rec, axis, c, a, b))
    return out


def fmt_ft(v):
    neg = v < 0
    v = abs(v)
    ft = int(v + 1e-6)
    inch = round((v - ft) * 24) / 2  # nearest half inch
    if inch >= 12:
        ft, inch = ft + 1, inch - 12
    inch = int(inch) if inch == int(inch) else inch
    return ("-" if neg else "") + f"{ft}'-{inch}\""


def fmt_lvl(v):
    return ("+" if v >= 0 else "") + fmt_ft(v)


def room_dims(r):
    _, _, x1, x2, y1, y2, _ = r
    return x2 - x1, y2 - y1


def _edge_t(axis, c, s, e):
    """Half-thickness of the wall along a room edge (0 if the edge is open)."""
    best = 0
    for w in WALLS:
        if w[0] == axis and abs(w[1] - c) < EPS and w[2] < e - EPS and w[3] > s + EPS:
            best = max(best, wall_t(w) / 2)
    return best


def clear_dims(r):
    """Clear (wall-face to wall-face) room size, ft."""
    _, _, x1, x2, y1, y2, _ = r
    L = x2 - x1 - _edge_t("Y", x1, y1, y2) - _edge_t("Y", x2, y1, y2)
    W = y2 - y1 - _edge_t("X", y1, x1, x2) - _edge_t("X", y2, x1, x2)
    return L, W


def room_of(rid):
    return next(r for r in ROOMS if r[0] == rid)


def plot_area():
    """Plot area (sq ft), from the boundary polygon."""
    pts = PLOT + PLOT[:1]
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:]))) / 2


def plot_perimeter():
    pts = PLOT + PLOT[:1]
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def floor_level(rid):
    return LEVELS["FFL"] + (LEVELS["upper_ffl"] if rid in F1_ROOM_IDS else 0) + ROOM_FLOOR.get(rid, 0)


def upper_wall_top_z():
    """Top of the first-floor walls (main roof ring beam) above finished ground."""
    return LEVELS["FFL"] + LEVELS["upper_ffl"] + LEVELS["upper_wall_top"]


# ---- roof: heights above finished ground (FGL = 0) ----
def eave_z():
    """Main (hipped) roof eaves, over the two-storey block."""
    return upper_wall_top_z() - ROOF["overhang"] * TAN


def gable_eave_z():
    """Poomukham roof eaves, over the single-storey front."""
    return LEVELS["FFL"] + LEVELS["wall_top"] - ROOF["front_overhang"] * TAN + ROOF["gable_lift"]


def gablet_d():
    """How far in from each hip-end eave the gablet's jali triangle stands (ft)."""
    return (ridge_z() - ROOF["gablet"] - eave_z()) / TAN


def hip_z(x, y):
    """Main roof: hipped, with a gablet at each end (the ridge runs on to the gablets)."""
    x1, x2, y1, y2 = ROOF["hip"]
    dx, dy = min(x - x1, x2 - x), min(y - y1, y2 - y)
    if min(dx, dy) < 0:
        return None
    return eave_z() + (dy if dx >= gablet_d() else min(dx, dy)) * TAN


def chaipu_z(x, y):
    """Low lean-to roofs (chaipu) along the south and west walls; a hip where they meet."""
    zs = []
    for x1, x2, y1, y2, side in ROOF["chaipu"]:
        if x1 <= x <= x2 and y1 <= y <= y2:
            zs.append(gable_eave_z() + ((y - y1) if side == "S" else (x - x1)) * TAN)
    return min(zs) if zs else None


def porch_gablet_d():
    """Poomukham roof: how far in from its east eave (and from each side eave) the gablet's jali triangle stands (ft)."""
    return (gable_ridge_z() - ROOF["porch_gablet"] - gable_eave_z()) / TAN


def gable_z(x, y):
    """Poomukham roof: a low hip sloping east, north and south (its west end against the house), with a gablet at the top of the east hip."""
    gx1, gx2, ya, yb = ROOF["gable"]
    if not (gx1 <= x <= gx2 and ya <= y <= yb):
        return None
    dx, dy = gx2 - x, min(y - ya, yb - y)
    return gable_eave_z() + (dy if dx >= porch_gablet_d() else min(dx, dy)) * TAN


def wing_eave_z():
    """Kitchen-front wing eaves: level with the gable's, so one eave line runs across the whole front (and the tiles clear the wall tops)."""
    return gable_eave_z()


def wing_tan():
    return math.tan(math.radians(ROOF.get("wing_pitch", ROOF["pitch"])))


def wing_valley_y(x):
    """North edge of the kitchen lean-to: it runs on under the poomukham roof to where the two slopes meet (a diagonal valley)."""
    wx1, wx2, ya, yb = ROOF["wing"]
    return yb + (wx2 - x) * wing_tan() / TAN  # only called when there is a wing


def wing_z(x, y):
    """Kitchen front: a single slope falling east from the house wall to the eaves."""
    if not ROOF.get("wing"):
        return None
    wx1, wx2, ya, yb = ROOF["wing"]
    if not (wx1 <= x <= wx2 and ya <= y <= wing_valley_y(x)):
        return None
    return wing_eave_z() + (wx2 - x) * wing_tan()


def wing_ridge_z():
    """The lean-to's high edge, against the house."""
    wx1, wx2, ya, yb = ROOF["wing"]
    return wing_eave_z() + (wx2 - wx1) * wing_tan()


def roof_z(x, y):
    zs = [z for z in (hip_z(x, y), gable_z(x, y), wing_z(x, y), chaipu_z(x, y)) if z is not None]
    return max(zs) if zs else None


def ridge_z():
    x1, x2, y1, y2 = ROOF["hip"]
    return eave_z() + (y2 - y1) / 2 * TAN


def gable_ridge_z():
    gx1, gx2, ya, yb = ROOF["gable"]
    return gable_eave_z() + (yb - ya) / 2 * TAN


def roof_area():
    """Sloped roof area (sq ft): plan area of the main hip, the front gable and the kitchen wing (beyond the hip) divided by cos(pitch)."""
    x1, x2, y1, y2 = ROOF["hip"]
    front = sum((r[1] - max(r[0], x2)) * (r[3] - r[2]) for r in (ROOF["gable"], ROOF.get("wing")) if r)
    low = sum((c[1] - c[0]) * (c[3] - c[2]) for c in ROOF["chaipu"]) - 2 * 2  # less the shared corner
    return ((x2 - x1) * (y2 - y1) + front + low) / math.cos(math.radians(ROOF["pitch"]))
