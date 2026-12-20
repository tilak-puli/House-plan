"""Kerala home, Phase 1 (option C: single storey, slab ready for a first floor): single data model used for every drawing and schedule.
Plan coordinates in feet: x from the west, y from the south boundary. The plot runs from x 6 (its back, west boundary)
to x 176 (the east road): 170 ft deep, 27 ft wide at the back, 30 ft half-way and 40 ft at the road. House x 12-67.
Built now: the ground floor (G) under an RCC slab; "F1" holds the roof slab level (the attic under the tiled roof and the
roof terrace over the kitchen front). Lists for the floor being drawn are swapped in by set_floor() at the end.
Site: Guntur, Andhra Pradesh. Hot-dry summers (42-45 C), ~850-1000 mm rain (Jun-Oct, cyclonic bursts Oct-Nov),
likely expansive black cotton soil, hard / high-fluoride groundwater, seismic zone III, high cyclone wind speeds.
"""
from contextlib import contextmanager

PROJECT = {
    "name": "Kerala Home, Phase 1",
    "stage": "Draft for review (option C)",
    "plot": "170 ft deep, 27 ft wide at the back to 40 ft at the east road; 6 ft behind the house, 109 ft of front land",
    "location": "Guntur, Andhra Pradesh (agricultural land: conversion to be confirmed)",
    "road": "East",
    "rev": "C-option C (study)",
    "date": "20 Dec 2026",
}
SITE = {"w": 27, "l": 79, "strip": 0, "trial": 6}  # frame of the house sheets (the plot runs on to the road); "trial" = the plot's back (west) boundary
# The whole plot: 170 ft deep (west to the east road), 27 ft wide at the back, 30 ft at the half-way point and 40 ft at the road.
# The south boundary is straight; the north boundary is the slanted one. 8 ft is kept behind the house.
PLOT = [(6.0, 0.0), (176.0, 0.0), (176.0, 40.0), (91.0, 30.0), (6.0, 27.0)]
PLOT_X1, PLOT_X2 = 6.0, 176.0
# Vastu: the gate and the way for cars on the right-hand (north) side as you face the house from the road.
# The shops make the road frontage south of the gate; only a short wall closes the road side between them and the gate.
SHOP_WALL = [(176.0, 25.0), (176.0, 27.6)]
DRIVE = {"x1": 109.0, "x2": 176.0, "off": (0.4, 10.4)}  # 10 ft drive hugging the slanted north boundary, from the gate to the car porch


def plot_north(x):
    """y of the north boundary at x (piecewise straight through the three measured widths)."""
    if x <= 91.0:
        return 27.0 + (x - 6.0) * 3.0 / 85.0
    return 30.0 + (x - 91.0) * 10.0 / 85.0


# Vegetable beds (raised, 4 ft wide, running north-south for even sun) and fruit trees on the north side of the front land
GARDEN_BEDS = [(x, x + 4.0, 1.5, round(plot_north(x + 4.0) - 15.6, 2)) for x in range(112, 131, 6)]  # on the sunny south side, below the drive and its tree row


def drive_poly():
    """Outline of the drive: its north edge follows the boundary, 10 ft wide."""
    xs = [DRIVE["x1"], 120.0, 140.0, 160.0, DRIVE["x2"]]
    a, b = DRIVE["off"]
    return [(x, plot_north(x) - a) for x in xs] + [(x, plot_north(x) - b) for x in reversed(xs)]  # a 6 ft strip left on the north for the fruit trees
T = 0.75  # outer wall thickness, ft (9 in finished)

# ---------- ground floor ----------
ROOMS = [  # id, name, x1, x2, y1, y2, zone
    ('R01', 'Master bedroom', 12, 27.5, 11, 25, 'Master suite'),
    ('R51', 'Work corner', 12, 19.5, 3, 11, 'Master suite'),
    ('R40', 'Master bath', 19.5, 27.5, 3, 11, 'Master suite'),
    ('R08', 'Common bath', 27.5, 35.5, 3, 11, 'Service'),
    ('R09', 'Passage', 27.5, 35.5, 11, 14.5, 'Circulation'),
    ('R42', 'Bedroom 2', 27.5, 42, 14.5, 25, 'Private'),
    ('R43', 'Dining (west end)', 35.5, 42, 3, 14.5, 'Living'),
    ("R10", "Dining", 42, 53, 3, 12.5, "Living"),
    ("R15", "Kitchen", 53, 67, 3, 12.5, "Service"),
    ("R48", "Kitchen north bay", 53, 67, 12.5, 14, "Service"),
    ("R16", "Living", 42, 63, 12.5, 25, "Living"),
    ("R11", "Pooja", 59, 63, 21, 25, "Living"),
    ("R18", "Genkan (shoe-off foyer)", 59, 63, 14, 21, "Entry"),
    ("R17", "Poomukham (verandah)", 63, 71, 14, 25, "Entry"),
]

# Walls: (axis, coordinate, start, end). axis "X" = runs along x at y=c; "Y" = runs along y at x=c.
WALLS = [
    ("X", 3, 12, 67), ("Y", 12, 3, 25), ("X", 25, 12, 63), ("Y", 67, 3, 14), ("Y", 63, 14, 25),
    ("X", 11, 19.5, 35.5), ("Y", 19.5, 3, 11), ("Y", 27.5, 3, 11), ("Y", 35.5, 3, 11),  # 2 BHK (20 Dec 2026): the master bath and the common bath (8 x 8 ft each) side by side on the south wall, back to back on one wet wall (x 27.5); the work corner west of them is open to the master
    ("Y", 27.5, 11, 25), ("X", 14.5, 27.5, 42), ("Y", 42, 14.5, 25),  # master | bedroom 2 (on the wet wall's line); bedroom 2's south wall on the passage and the dining's west end; bedroom 2 | living
    ("Y", 53, 3, 12.5), ("Y", 53, 12.5, 14), ("X", 14, 53, 67),  # kitchen: west wall (dining opening) and one straight north wall at y 14 (15 Dec 2026), 1'-6" north of the theatre's north wall upstairs
    ("Y", 59, 21, 25), ("X", 21, 59, 63),  # pooja in the north-east corner of the living
]
EXTERIOR = {("X", 3), ("Y", 12), ("X", 25), ("Y", 67), ("Y", 61), ("Y", 63)}
# Wall types (finished thickness, ft). AAC blocks in an RCC frame; walls carrying concealed plumbing are thicker
# so pipe chases do not cut a 4 in block in half.
WALL_TYPES = {
    "EXT": (0.75, "200 mm AAC + 20 mm external plaster + 12 mm internal plaster (~9 in)"),
    "WET": (0.58, "150 mm AAC + plaster both faces (~7 in): concealed plumbing walls"),
    "INT": (0.42, "100 mm AAC + plaster both faces (~5 in)"),
}
EXTRA_EXT_WALLS = {("X", 14, 53, 67)}  # kitchen north wall faces the living, the pooja and the open poomukham
WET_WALLS = {("Y", 27.5, 3, 11)}  # the two baths back to back: WCs, showers and the soil stack on one wall

# Levels and heights, ft. 0 = finished ground level (FGL) around the house.
LEVELS = {
    "FGL": 0.0,
    "FFL": 2.0,          # plinth: ground floor finished level
    "poomukham": 1.8333,  # verandah 2 in below the house: a bevelled 2 in threshold at the main door, no step
    "wash_deck": 1.5,    # wash deck outside the kitchen door: one 6 in step down, falls to a gully
    "wet_area": 1.96,    # wet area 1/2 in below the house, falls to its trap (no step)
    "bath_drop": 0.04,   # bathrooms 1/2 in (12 mm) below adjoining floor, no raised threshold
    "door_head": 7.0,    # above floor level; continuous RCC lintel band at this level
    "wall_top": 10.0,    # above FFL: ground-floor ring beam / first-floor slab level; poomukham and kitchen wing trusses bolted to it
    "upper_ffl": 10.0,   # first floor finished level above FFL (floor to floor)
    "upper_wall_top": 1.5,   # option C: the main roof's light steel trusses stand on a 1'-6" RCC kerb on the slab (taken down and re-erected on the first floor when it is built)
    "slab": 0.5,         # RCC slab + screed + finish at the first floor
    "false_ceiling": 9.5,
    "bath_ceiling": 8.5,
    "riser": 0.6111,     # entrance steps: 3 even risers of 7-1/3 in, 12 in treads
}
FLOOR_FINISH = {  # room: floor finish key
    "R10": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R16": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R11": "Rajasthan green marble, honed and sealed (or local green granite)", "R43": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R50": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)",
    "R60": "Bare RCC slab, waterproofed (attic)", "R61": "Terracotta anti-skid tile, waterproofed", "R09": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R38": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R39": "Anti-skid ceramic, waterproofed", "R07": "Anti-skid ceramic, waterproofed", "R34": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R41": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R35": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)",
    "R01": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R04": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R31": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R45": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R46": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)",
    "R40": "Anti-skid ceramic, waterproofed", "R51": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R42": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R08": "Anti-skid ceramic, waterproofed", "R33": "Anti-skid ceramic, waterproofed",
    "R15": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R48": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)",
    "R17": "Flamed granite", "R18": "Flamed granite, darker than the living (the doma: the shoes-on zone, level with the living; a flush teak strip marks the shoe-off line, no step)", "R36": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)", "R37": "Terracotta anti-skid tile, waterproofed", "R49": "Terracotta anti-skid tile, waterproofed", "R47": "Terracotta anti-skid tile, waterproofed", "R44": "Kota stone, honed and sealed (or Cuddapah / Tandur locally)",
}
ROOM_LABEL_AT = {"R01": (19.0, 23.6), "R51": (15.75, 9.6), "R40": (22.5, 8.9), "R08": (31.5, 8.6), "R42": (34.0, 23.8), "R43": (39.5, 11.0), "R09": (31.5, 12.75), "R60": (36.0, 14.0), "R61": (64.0, 8.0), "R11": (61.0, 23.4), "R18": (61.0, 18.0), "R16": (47.0, 21.4), "R17": (67.0, 19.0), "R10": (48.0, 4.6),
                 "R31": (21, 11.5), "R37": (55.0, 21.0), "R44": (39.6, 16.4), "R36": (47.0, 8.4), "R45": (24.3, 21.6), "R46": (31.25, 8.2), "R33": (17.0, 20.4), "R34": (31.25, 15.6), "R41": (40.0, 13.2)}  # label points for rooms whose centre is crowded
ROOM_FLOOR = {"R08": -0.04, "R40": -0.04, "R39": -0.04, "R33": -0.04, "R11": 0.25, "R18": 0.0, "R17": -0.1667, "R37": -0.08, "R49": -0.08}  # offset from the floor level
# ceiling: ("flat", height above the room's floor level) or ("sloped", note)
CEILINGS = {
    "R01": ("flat", 9.4), "R04": ("flat", 9.4), "R43": ("flat", 9.4), "R51": ("flat", 9.4), "R40": ("flat", 8.5), "R42": ("flat", 9.4), "R08": ("flat", 8.5),
    "R09": ("flat", 9.4), "R60": ("sloped", "the tiled roof on steel trusses"), "R61": ("sloped", "open to the sky"), "R38": ("flat", 9.5), "R39": ("flat", 8.5), "R15": ("flat", 9.4), "R48": ("flat", 9.4),
    "R10": ("flat", 9.4), "R18": ("flat", 9.4), "R16": ("flat", 9.4), "R11": ("flat", 9.0),
    "R17": ("sloped", "exposed rafters"), 
    "R31": ("flat", 9.5), "R45": ("flat", 9.5), "R46": ("flat", 9.5), "R33": ("flat", 8.5), "R34": ("sloped", "follows roof"), "R41": ("sloped", "follows roof"),
    "R35": ("flat", 9.5), "R36": ("flat", 9.5), "R37": ("sloped", "steel trusses, tiled roof above"), "R49": ("sloped", "steel trusses, tiled roof above"), "R44": ("flat", 9.5),
}
ROOF = {
    "pitch": 30,          # degrees
    "front_overhang": 2.0,  # the poomukham roof, kitchen wing and chaipu roofs keep 2 ft eaves (the plot is wider there)
    "overhang": 1.5,      # main-roof eaves beyond the wall centreline: 1'-6" (1'-1" past the wall face), so on the north side, where the plot is only 27 ft wide, the eave and its gutter stay inside the boundary
    "hip": (10.5, 62.5, 1.5, 26.5),    # main hipped roof over the two-storey block: eaves outline x1, x2, y1, y2
    "gable": (57.0, 73.0, 10.5, 27.0),  # option C: run 4 ft into the (now low) main roof, so the two roofs meet in valleys instead of a gap  # poomukham roof (14 Dec 2026): a low hip, sloping east, north and south, its west end against the house; a small gablet at the top of its east hip, centred on the main door (y 18.75)
    "porch_gablet": 0.0,   # poomukham roof: a plain hip, no gablet or kalasham (15 Dec 2026, after a photo of a Kerala house); a value here would add a jali gablet this high
    "wing": None,  # option C: the kitchen front gets a flat RCC roof terrace (the outside stair lands on it) instead of the lean-to    # kitchen front: a single-slope (lean-to) roof falling east to the road from the house, eaves level with the poomukham's; its north edge runs on under the poomukham roof to a diagonal valley
    "wing_pitch": 25,    # degrees: the lowest comfortable pitch for clay tiles on a membrane; its high edge meets the theatre's east wall about 2'-10" above the upstairs floor, under the window W60
    "gablet": 3.5,        # Kerala gablet at both hip ends of the main roof: a jali triangle this high under the ridge lets the hot roof air out
    "chaipu": [(10.0, 61.0, 1.0, 3.0, "S"), (10.0, 12.0, 1.0, 25.375, "W")],  # low lean-to roofs on the south and west walls, eaves level with the front roofs
    "gable_lift": 0.24,   # gable eaves sit just above a plain eave line at ground-floor wall top
    "downpipes": [(10.0, 1.0), (38.0, 1.0), (60.0, 1.0), (67.4, 12.3), (73.4, 10.9), (10.5, 26.4), (38.0, 26.4), (73.0, 26.9)],  # (67.4, 12.3): the roof terrace outlet; (73.4, 10.9): the poomukham roof's south-east corner
}

# Site features: id, label, kind ("rect"/"circle"), geometry (x1, x2, y1, y2) or (x, y, r)
SITE_FEATURES = [
    ("SPARE", "Back garden, 6 ft behind the house: herb and kitchen beds, a pulley clothes line on the pergola, the engawa deck outside the master under the pergola", "rect", (6.3, 11.6, 0.3, 26.9)),
    ("OTTA", "Engawa: a raised teak deck 2'-7\" wide and 1'-6\" high under the creeper pergola, outside the master bedroom's garden door (one 6 in step down from the bedroom), running north to the laundry platform; sit on its edge, feet on the grass, over the herb beds at sunset; slatted, on laterite piers", "rect", (9.0, 11.6, 9.6, 22.0)),
    ("GSTEP", "Two stone steps from the south end of the engawa down to the garden", "rect", (9.0, 11.6, 8.5, 9.6)),
    ("PERGOLA", "Creeper pergola along the west wall (shades the master window; no big trees near walls)", "rect", (9.4, 11.4, 4.5, 24.0)),
    ("PARIJAT", "Parijat (night-flowering jasmine) at the forecourt's north edge: white flowers on the stone at dawn", "circle", (79.0, 24.6, 1.2)),
    ("JASMINE", "Jasmine (mulla) trained up the poomukham's north-east pillar and along its beam: scent at the swing at dusk", "circle", (71.6, 25.4, 0.4)),
    ("TULSI", "Tulsi thara on the door axis in the forecourt", "circle", (76.4, 18.75, 0.6)),
    ("PATH", "Stone-paved forecourt in front of the poomukham, round the tulsi thara; a stone path from its north-east corner to the car porch", "rect", (73.0, 82.0, 16.8, 26.5)),
    ("CARPORT", "Car porch 18 x 10 ft at the end of the drive on the north side, under a steel pergola grown with vegetable creepers (bottle, ridge and bitter gourd, flat beans) for shade and food; its south 4 ft (where you get out of the car) has a solid clay-tile roof (two-wheelers alongside)", "rect", (91.0, 109.0, 19.8, 29.6)),
    ("PATH2", "Stone path from the forecourt to the car porch, under the neem", "rect", (82.0, 91.0, 17.5, 20.5)),
    ("DRIVE", "Drive 10 ft wide along the slanted north boundary, from the road gate in the north-east to the car porch (vastu: the way in on the right as you face the house), gravel with paver wheel strips", "poly", (109.0, 176.0)),
    ("GATE", "Sliding gate 12 ft at the north-east of the road front with a 3 ft wicket for people", "rect", (176.0, 176.5, 27.6, 39.6)),
    ("SEPTIC", "Septic tank, 2 chambers, sealed RCC, in the plot's north-west quadrant between the forecourt and the car porch behind a hedge; the tanker reaches it from the car porch", "rect", (84.0, 90.0, 22.5, 28.5)),
    ("SOAK", "Lined soak pit for septic effluent and bath grey water (the kitchen's grey water goes to the banana circle), on the south side about 23 ft from the house and 60 ft from the borewell", "circle", (90.0, 6.0, 1.6)),
    ("HEDGE1", "Hedge screening the septic tank from the forecourt", "rect", (82.6, 83.2, 20.5, 29.0)),
    ("RECHARGE", "Rainwater recharge pit (roof run-off), between the workshop verandah and the drive", "rect", (147.5, 152.5, 18.5, 23.5)),
    ("HERBS", "Kitchen garden (permaculture zone 1), shortened for the outside stair (option C): a raised bed 2 ft wide along the south boundary east of the outside stair, for daily greens (gongura, thotakura, palak, methi) and the kitchen herbs (curry leaf, mint, coriander, chilli) in pots on its edge", "rect", (74.6, 81.5, 0.9, 2.9)),
    ("BANANA", "Banana circle on the kitchen's grey water (a grease trap, then a pipe to a 3 ft mulch pit filled with straw and leaves): banana, papaya and colocasia round it; no septic effluent", "circle", (86.0, 8.6, 2.8)),
    ("GUILD", "Fruit guilds (permaculture zone 2) south of the car porch: guava, sapota, lemon, pomegranate, custard apple and a drumstick tree, each ringed with pigeon pea, chilli and brinjal, sweet potato or pumpkin as ground cover and turmeric and ginger in the shade; mulched and on drip; the plot centre (about x 97, y 16) is left as an open clearing (vastu); no big-rooted trees (mango, jamun) near the house or the septic tank", "rect", (91.5, 109.0, 1.0, 19.0)),
    ("VEG", "Vegetable garden (permaculture zone 2) on the sunny south side: raised beds 4 ft wide on 6 ft centres with 2 ft paths, built up with compost, red soil and sand over the black cotton soil (never dug in), a thick straw mulch and drip lines fed from the sump (roof rain); crops rotated (tomato, okra, beans, onion, greens); a 35-50% shade net on GI hoops over the beds in April-May; a row of fruit trees along the drive to the north", "rect", (110.0, 135.0, 1.0, 20.0)),
    ("COMPOST", "Two compost pits, shaded by the fruit guilds, south of the car porch: kitchen scraps, leaves and the living-fence cuttings go back to the beds", "rect", (102.0, 105.0, 2.0, 5.5)),
    ("WORM", "Worm bin (vermicompost), shaded, beside the compost pits", "rect", (105.5, 108.0, 2.0, 4.5)),
    ("FENCE", "Living fence along the south boundary inside the compound wall: gliricidia and pigeon pea, cut back three or four times a year and the cuttings dropped on the beds as mulch and nitrogen; shelters the beds from the hot west wind", "rect", (74.6, 135.5, 0.2, 0.9)),
    ("WORKSHOP", "Carpentry workshop 16 x 12 ft, built cheap and demountable: bolted steel frame (galvanised SHS posts on pad footings with anchor bolts), precast RCC post-and-panel walls (the compound-wall system: panels lift out), an insulated metal sandwich roof screwed to steel purlins, a PCC floor on compacted fill; every part unbolts or lifts out for reuse; 3-phase power on a surface-run sub-board, 8 ft double doors on the steel frame, dust extraction, a lockable timber store at the west end", "rect", (136.0, 152.0, 1.0, 13.0)),
    ("WVERANDAH", "Covered work verandah 16 x 4 ft on the north side facing the drive, for unloading and working timber; the roof sheet carried on to extra steel posts, a paver floor (lifts out)", "rect", (136.0, 152.0, 13.0, 17.0)),
    ("SUMP", "Sump in the north-east quadrant beside the drive (tanker access from the drive), filled from the road main", "rect", (154.5, 159.5, 19.5, 24.5)),
    ("BORE", "Borewell (if any), north-east quadrant beside the drive, about 60 ft from the soak pit", "circle", (153.0, 25.8, 0.5)),
    ("SHOPS", "Two small rental shops on the road front south of the gate (the south-east), built cheap and demountable (bolted steel frame, precast post-and-panel walls, an insulated sheet roof); they face the road directly and their rear doors open to the yard they share with the workshop; own meters; the toilet is shared with the workshop", "rect", (159.5, 176.0, 0.5, 25.6)),
    ("SHOP1", "Rental shop 1, 12 x 14'-6\", a rolling shutter bolted to the steel frame under a 1'-6\" sheet canopy, a rear door to the work yard", "rect", (160.0, 174.5, 1.0, 13.0)),
    ("SHOP2", "Rental shop 2, 12 x 14'-6\", a rolling shutter bolted to the steel frame under a 1'-6\" sheet canopy, a rear door to the work yard", "rect", (160.0, 174.5, 13.0, 25.0)),
    ("SITEWC", "Shared toilet for the workshop and the shops: a ready-made FRP cabin (WC and basin) in the yard between them, door to the north (the drive side); a sealed pipe to the main septic tank; it lifts out for reuse", "rect", (153.0, 157.5, 6.0, 11.0)),
    ("OSTAIR", "Outside stair to the roof terrace (option C, 20 Dec 2026): an RCC dog-leg in front of the kitchen, 17 risers of about 7.2 in and 10 in treads, 3'-6\" flights, on small footings; you step off the verandah's south end onto its foot (at verandah level, beside the entrance steps), climb 13 risers south along the kitchen front, turn right at the half landing and come 4 risers back north to the top landing, then step west onto the terrace, rising clockwise; the south walkway passes under the half landing (about 9 ft clear) and the gas cage sits under it; plain MS railings and handrails on both sides", "rect", (67.4, 74.4, 0.5, 15.75)),
    ("STEPS", "Entrance steps (3 even risers of 7-1/3 in), between the pillars, SS handrails both sides; they flare out: the top step 3'-7\" between the pillars, the next 5 ft, the bottom step 6 ft wide in flamed granite, a welcoming spread at the foot", "rect", (71.375, 73.0, 16.95, 20.55)),
    ("STEPB", "Bottom step, 6 ft wide (the steps flare out from the pillars)", "rect", (72.2, 73.8, 15.75, 21.75)),
    ("CHEEK2", "Brick cheek wall beside the steps, north side, 1'-6\" high with a thick black granite top: a place for a nilavilakku or an urli of flowers (the south side is the outside stair's foot)", "rect", (72.2, 73.8, 21.75, 23.15)),
    ("PROOF", "Solid clay-tile roof over the car porch's south 4 ft, where you get out of the car", "rect", (91.0, 109.0, 19.8, 23.8)),
    ("FEET", "Foot-wash tap + drain, north of the steps", "circle", (74.6, 23.6, 0.35)),
    ("WSTEP", "Wash deck outside the kitchen door, filling the south walkway under the chaipu: flamed granite 6 in below the kitchen floor, falling to a gully; a low teak stool, a tap with a hand shower 1'-6\" above the deck, a 3 ft stone dado on the house wall and a grab bar, where the vessels are washed sitting down; the compound wall screens it; 2 steps with a handrail down to the walkway at each end; its water goes through the grease trap to the banana circle", "rect", (53.0, 59.6, 0.2, 2.6)),
    ("LAUNDRY", "Laundry platform at the north end of the engawa, at its level (1'-6\" above the garden), under the west chaipu: the washer, a tap with a washing stone to scrub sitting down, a floor gully; 3 steps with a handrail down to the clothes line", "rect", (9.0, 11.6, 22.0, 25.0)),
    ("LSTEP", "Three stone steps with a handrail from the laundry platform down to the clothes line", "rect", (8.0, 9.0, 22.4, 24.4)),
    ("APRON", "Plinth protection apron 3 ft, sloped away", "apron", (9, 72, 0, 27)),
]
# Fruit guild trees and bananas (x, y, canopy radius, kind), kept 25 ft+ from the house, 9 ft+ from the septic tank and 4 ft+ clear of the plot centre (97, 16)
FOOD_TREES = [(93.5, 11.5, 2.0, "guava"), (103.5, 16.3, 2.4, "sapota"), (107.5, 14.0, 1.5, "lemon"), (95.0, 6.0, 1.5, "pomegranate"),
              (98.5, 10.5, 1.6, "custard apple"), (107.5, 10.0, 1.3, "drumstick")] + [(round(86.0 + 2.8 * c, 2), round(8.6 + 2.8 * s, 2), 1.1, k) for c, s, k in
              ((1, 0, "banana"), (0, 1, "banana"), (-1, 0, "papaya"), (0.6, -0.8, "banana"), (-0.6, 0.8, "banana"))]
TREES = [(float(x), round(plot_north(x) - 12.8, 2), 2.2) for x in (113, 120, 127, 134)] + [(86.5, 16.0, 3.2), (84.5, 2.4, 1.8), (110.4, 1.9, 1.8)]  # coconut palms 15 ft or more from the tiled roofs (falling nuts and fronds in a cyclone); a fruit-tree row along the drive (it shades the drive, not the beds); a neem by the forecourt; two coconut palms south of the forecourt, 9 ft+ from the house  # fruit trees on the north boundary, far from the house
JALI_SCREENS = [("X", 24.9, 63.4, 66.0)]  # free-standing timber jali screens: the poomukham's open north side (the neighbour is 2 ft away)
FUTURE_WALLS = []

# Doors: id, axis, c, s, e, swing (+1 toward +y/+x, -1 toward -y/-x, 0 = sliding), name, type
DOORS = [
    ("D01", "Y", 63, 16.75, 20.75, -1, "Main entrance, 4 ft: one opening with a pair of 2 ft leaves meeting in the middle (the traditional Kerala door; each leaf folds back clear of the 4 ft deep genkan), on the entry axis y 18.75: gable, door, steps, path, tulsi and gate on one line; a 2 in bevelled teak threshold, the only level change from the verandah into the house", "Teak panelled, double leaf, jali panel above: the widest and tallest threshold in the house"),
    ("D57", "X", 3, 53.45, 55.95, -1, "Kitchen garden door to the wash deck in the south walkway (opens outward and folds flat against the outside wall to the west, so nothing swings inside the kitchen); one 6 in step down to the deck, a grab bar on the outside jamb", "Steel, lockable, security hinges with hinge bolts (cannot be lifted off from outside), glazed upper half behind a grille, louvred lower panel"),
    ('D04', 'Y', 27.5, 11.25, 14.0, -1, 'Master bedroom (from the passage, 2\'-9"), opens into the master south of the bed', 'Flush, teak veneer'),
    ('D45', 'Y', 12, 10.4, 12.9, 1, 'Garden door from the master bedroom onto the engawa deck (opens inward), in the middle of the west wall (vastu: the good west padas, to confirm); one 6 in step down to the deck, a grab bar on the outside jamb; the glass shaded by the pergola (west sun)', "Teak frame, solid lower half, small glazed upper panel under the pergola's shade, steel grille shutter outside, a good lock"),
    ('D07', 'X', 11, 20.0, 23.0, 1, 'Master bath (from the bedroom, 3 ft, facing the bed: about 4\'-6" from the bed\'s south side; opens outward into the bedroom so a fall behind it never blocks it, hinged on the west jamb)', 'Flush, waterproof (WPC/FRP), lift-off hinges, emergency-release lock'),
    ('D02', 'X', 14.5, 29.6, 32.1, 1, 'Bedroom 2 (from the passage, 2\'-6"), hinged on the east jamb, a jali vent over it so the room breathes into the passage', 'Flush, teak veneer'),
    ('D08', 'X', 11, 32.55, 35.05, 0, 'Common bath (from the passage, 2\'-6"; serves bedroom 2 and visitors): a surface sliding door on the passage side, so nothing swings inside the bath and it opens from outside in an emergency; at the passage\'s east end, so you do not look from bedroom 2\'s door at the WC', 'Flush, waterproof (WPC/FRP) on a top-hung track, emergency-release lock'),
    ("D11", "Y", 59, 21.55, 24.35, 1, "Pooja (north-east corner of the living); the carved shutters fold flat against the side walls, so the altar keeps about 2 ft clear in front for the lamp", "Carved teak, bi-fold double leaf (opens inward and folds back in two; faces west, family faces east)"),
    ('D17', 'Y', 53, 9.0, 11.75, 1, 'Kitchen entry from the dining, 2\'-9" (the kitchen no longer opens to the living: the sofa backs onto that wall); opens into the kitchen\'s west aisle, a floor door holder keeps it open while carrying hot dishes', 'Teak frame, reeded-glass panel, closer: shut while frying'),
]
# Vents above inner doors (7'-6" to 9'-0", above the lintel band): air moves between rooms with doors shut
TRANSOM_TYPES = {
    "jali": "Teak jali vent in a frame: air passes freely (rooms with no sound-privacy need)",
    "jali_closable": "Teak jali with a sliding timber shutter on the room side: open for air, shut for sound privacy",
    "louvre": "Fixed louvres angled down: air for the exhaust fan, no view in",
    "glazed": "Top-hung glazed vent with seals: open for air, closed for calls",
}
TRANSOMS = {"D11": "jali", "D01": "jali", "D02": "jali_closable", "D04": "jali_closable", "D07": "louvre", "D08": "louvre"}  # rooms breathe into the passage with doors shut
HINGE_AT_END = {"D02"}  # doors hinged at their far (e) jamb
DOUBLE_LEAF = {"D01"}  # a pair of leaves hinged at both jambs, meeting in the middle
TRANSOM_LABELS = {"jali": "Open jali", "jali_closable": "Closable jali", "louvre": "Louvres", "glazed": "Sealed glazed flap"}
TRANSOM_Z = (7.5, 9.0)  # sill and head above the floor

# Windows: id, axis, c, s, e, sill, head, room, type (sill and head above the floor the window serves)
WINDOWS = [
    ('W04', 'X', 25, 20.0, 24.0, 3, 7, 'Master bedroom', "Teak casement, glazed (4 ft), north, beside the bed's foot: soft north light; fixed jali on the lower 2 ft (privacy from the neighbour)"),
    ('W05', 'X', 3, 38.0, 41.5, 3, 7, 'Dining (west end)', 'Timber jali + glazed shutters (3\'-6"), south, the dining\'s west end, east of the store'),
    ("W11", "X", 3, 42.7, 45.3, 3, 7, "Dining wash alcove", "Timber jali + glazed shutters (2'-7\" room window) centred on the alcove: daylight for the dining"),
    ('W48', 'X', 3, 15.1, 18.1, 3, 7, 'Work corner', 'Timber jali + glazed shutters, 3 ft, south, over the desk; an external sunshade over it (glare and heat on the desk)'),
    ('W49', 'X', 3, 21.5, 24.0, 5, 7, 'Master bath', 'Louvred frosted vent, 2\'-6", south, at 5 ft sill; an exhaust fan beside it'),
    ("W59", "Y", 12, 5.5, 9.5, 7.5, 9.0, "Work corner", "High louvred teak jali vent, 4 ft, over the work corner under the shaded west chaipu: hot air out"),
    ("W12", "X", 3, 46.6, 50.6, 3, 7, "Dining", "Timber jali + glazed shutters (4 ft): the dining's own south light, over the passage along the south wall"),
    ("W07", "X", 3, 61.5, 64.4, 3.5, 7, "Kitchen", "Timber jali + glazed shutters (2'-11\"), over the prep counter between the column C7 and the corner larder, looking out to the side walkway while chopping; moved east (15 Dec 2026) so the dish-drying cabinet can hang straight over the sink"),
    ("W08", "Y", 67, 10.1, 12.0, 3.5, 7, "Kitchen", "Window over the counter looking east over the forecourt to the path from the car porch, so whoever is in the kitchen sees who arrives; teak casement, glazed, jali shutters; the exhaust fan in a louvred transom above it"),
    ("W09", "X", 25, 42.4, 48.4, 3, 7, "Living", "Teak casement, glazed (6 ft), fixed jali on the lower 2 ft (privacy from the neighbour), hood above; over the diwan at the living's west end (it swapped places with the TV)"),
    ('W43', 'X', 3, 31.4, 33.9, 5, 7, 'Common bath', 'Louvred frosted vent, 2\'-6", south, at 5 ft sill, beside the shower (steam out); an exhaust fan beside it'),
    ("W61", "X", 25, 30.4, 33.6, 3, 7, "Bedroom 2", "Teak casement, glazed (3'-2\"), fixed jali on the lower 2 ft (privacy from the neighbour 2 ft away), hood above; over the bed's foot and the easy chair"),
    ('W51', 'X', 25, 38.8, 40.8, 3, 7, 'Bedroom 2', 'Teak casement, glazed (2 ft), north, the second window over the easy chair; fixed jali on the lower 2 ft'),
    ('W62', 'X', 25, 13.0, 16.0, 3, 7, 'Master bedroom', 'Teak casement, glazed (3 ft), north, over the easy chair in the north-west corner (it was the darkest corner); fixed jali on the lower 2 ft'),
    ("W44", "Y", 53, 5.6, 8.6, 3.0, 7, "Kitchen / dining", "Opening (3 ft, beside the kitchen door) between the kitchen and the dining at counter height, glazed sliding shutters up to the lintel: the kitchen borrows the dining's light and the view through to the living; close the shutters while frying"),
    ("W17", "Y", 63, 21.6, 24.4, 7.5, 8.75, "Pooja", "High vent above the mandapam (lamp smoke out at the ceiling), jali + glazed flap"),
    ("W50", "X", 3, 61.5, 64.4, 7.5, 9.0, "Kitchen", "High jali ventilator above the window W07 (hot air out under the ceiling)"),
    ("W46", "Y", 63, 14.3, 16.3, 4.5, 7, "Genkan", "Timber jali + glazed shutters over the shoe bench (light from the poomukham)"),
    ("W47", "X", 25, 51.7, 55.7, 7.5, 9.0, "Living", "Glazed clerestory over the TV, top-hung: sky light above the neighbour's wall, hot air out under the slab (above the screen, so no glare on it)"),
]
OTHER_OPENINGS = [
    ("GV1", "Teak-boarded gable face with a 4 ft timber jali panel centred over the main door: vents the roof space over the verandah"),
]
PILLARS = [(70.4, 12.95), (70.4, 16.5), (70.4, 21.0), (70.4, 24.4)]  # timber verandah pillars on the plinth beam PB19 (not RCC columns; see COLUMNS); on the entry axis y 18.75; the north edge spans to the wall on a teak beam (room for the swing)

# Furniture: id, room, item, x1, x2, y1, y2, qty, material / spec, shape ("rect"|"circle"|"wc"|"glass")
FURNITURE = [
    ('F10', 'Master bedroom', 'King bed 6\' x 6\'6" + headboard, head to the east wall (the bedroom 2 wall), so both sides reach the bath door in 8-12 ft and no WC is behind the bed head', 20.79, 27.29, 15.5, 21.5, 1, 'Teak, head to east', 'rect'),
    ('F19', 'Master bedroom', 'Dressing table with a mirror and drawers on the west wall, north of the wardrobe', 12.4, 13.05, 20.2, 22.2, 1, 'Teak', 'rect'),
    ('F11', 'Master bedroom', 'Floating bedside shelf with a drawer, reading light and charging point (south side)', 26.29, 27.29, 14.4, 15.4, 2, 'Teak, wall-hung', 'rect'),
    ('F211', 'Master bedroom', 'Floating bedside shelf with a drawer, reading light and charging point (north side)', 26.29, 27.29, 21.6, 22.6, 2, 'Teak, wall-hung', 'rect'),
    ('F212', 'Work corner', 'Desk 4 ft x 2 ft on the south wall under the window (an external sunshade over it), a shelf over it', 14.6, 18.6, 3.4, 5.4, 1, 'Teak', 'rect'),
    ('F213', 'Work corner', 'Desk chair with arms', 15.85, 17.35, 5.6, 7.1, 1, 'Teak and cane', 'rect'),
    ('F221', 'Work corner', 'Second wardrobe 2 ft deep along the west wall, under the high vent: linen, suitcases, the out-of-season clothes', 12.4, 14.4, 3.4, 9.0, 1, 'Ply + laminate, sliding shutters', 'rect'),
    ("F215", "Master bedroom", "Easy chair in the north-west corner with a floor lamp: tea, the newspaper", 12.6, 14.6, 22.4, 24.4, 1, "Teak and cane", "rect"),
    ("F06", "Master bedroom", "Built-in wardrobe 6 ft along the west wall, north of the garden door", 12.4, 14.4, 14.0, 20.0, 1, "Ply + laminate, sliding shutters", "rect"),
    ('F16', 'Common bath', 'WC (EWC) on the north wall near the shared wet wall, you sit facing south (vastu); on the same soil stack as the master WC', 28.7, 29.9, 9.17, 10.79, 1, 'Vitreous china', 'wc'),
    ('F17', 'Common bath', 'Wash basin on the east wall, mirror over it', 33.79, 35.29, 4.6, 7.1, 1, 'Vitreous china, wall-hung', 'rect'),
    ('F117', 'Bedroom 2', 'Wardrobe 1\'-10" deep along the east wall, loft over', 39.95, 41.79, 14.71, 20.2, 1, 'Ply + laminate, teak veneer shutters', 'rect'),
    ('F48', 'Master bath', 'WC (EWC) on the north wall near the shared wet wall, you sit facing south (vastu); on the soil stack in that wall', 25.1, 26.3, 9.17, 10.79, 1, 'Wall-hung, concealed cistern', 'wc'),
    ('F49', 'Master bath', 'Vanity 2\'-6" wide x 1\'-6" deep on the west wall, a counter basin, mirror and cabinet over it', 19.71, 21.21, 4.2, 6.7, 1, 'Granite top, WPC carcass', 'rect'),
    ('F180', 'Master bath', 'Shower niche on the east wall inside the shower, above the fold-down seat', 27.06, 27.21, 5.85, 6.75, 1, 'Tiles, granite sill, glass shelf, waterproofed', 'rect'),
    ('F181', 'Master bath', 'Towel rail with two robe hooks on the west wall (the dry side), north of the vanity', 19.71, 19.86, 8.0, 10.0, 1, 'SS 304', 'rect'),
    ('F50', 'Master bath', 'Fixed glass panel on the north side of the walk-in shower in the south-east corner; you step in from the west, no kerb', 24.5, 27.21, 6.85, 7.0, 1, '8 mm toughened glass', 'rect'),
    ('F222', 'Master bath', 'Fold-down shower seat with a grab bar over it, on the wet wall inside the shower (mother sits to wash)', 25.9, 27.21, 4.2, 5.7, 1, 'SS 304 frame, teak-look slats', 'rect'),
    ('F24', 'Dining', 'Dining table 6 x 3 ft toward the stair wall (1\'-6" from it), leaving 3\'-6" clear in front of the kitchen door, set 6 in north of centre so the south chairs clear the water counter; 6 chairs with backs daily; extends to about 8 ft for festivals', 43.5, 49.5, 7.25, 10.25, 1, 'Teak, extending', 'rect'),
    ('F130', 'Dining', 'Dining chair with a back and arms, seat 18 in high (easy to sit down and get up for the elders)', 43.8, 45.2, 5.75, 7.15, 1, 'Teak, woven cane seat', 'rect'),
    ('F131', 'Dining', 'Dining chair with a back', 45.8, 47.2, 5.75, 7.15, 1, 'Teak, woven cane seat', 'rect'),
    ('F132', 'Dining', 'Dining chair with a back', 47.8, 49.2, 5.75, 7.15, 1, 'Teak, woven cane seat', 'rect'),
    ('F133', 'Dining', 'Dining chair with a back and arms', 43.8, 45.2, 10.35, 11.75, 1, 'Teak, woven cane seat', 'rect'),
    ('F134', 'Dining', 'Dining chair with a back', 45.8, 47.2, 10.35, 11.75, 1, 'Teak, woven cane seat', 'rect'),
    ('F135', 'Dining', 'Dining chair with a back', 47.8, 49.2, 10.35, 11.75, 1, 'Teak, woven cane seat', 'rect'),
    ("F33", "Dining", "Granite ledge 9 in deep the width of the kitchen opening (dining side), for serving and a morning cup", 52.0, 52.75, 5.6, 8.6, 1, "Granite top on brackets", "rect"),
    ('F220', 'Dining (west end)', 'Full-height store 2 ft deep along the west end, teak shutters: crockery and glass, the RO purifier (its tap through a slot in the shutter), provisions, linen, the mop and broom cupboard; a ventilated section at its north end holds the DB, the router and the inverter (central, dry), so nothing stands in the way to the bedrooms', 35.71, 37.71, 3.375, 10.6, 1, 'Ply + laminate, teak veneer shutters, ventilated', 'rect'),
    ("F21", "Dining", "Hand-wash basin with a mirror above, on the south wall's solid pier east of the dining window, reached along the passage behind the south chairs", 51.25, 52.65, 3.4, 4.1, 1, "Wall-hung, ceramic", "rect"),
    ("F112", "Kitchen", "LPG cylinder cage against the south boundary wall just past the kitchen's south-east corner, at the corner of the kitchen garden (main + spare upright, louvred teak front, shaded, locked): a fixed copper line along the wall and in through the kitchen's south wall to the hob, with an isolation valve at the counter; off the road-facing kitchen wall, delivery without entering the house", 69.7, 71.9, 0.35, 1.75, 1, "Teak-louvred cage on a raised stone plinth", "rect"),
    ("F31", "Back garden", "Pulley clothes line: three lines along the shaded pergola, lowered and raised from the laundry platform with a rope cleat, so clothes are hung standing on the platform without going down the steps (the 6 ft back garden has no room for a rotary airer)", 9.7, 10.3, 5.0, 21.8, 1, "SS wire, teak pulleys on the pergola", "glass"),
    ("F129", "Back garden", "Back laundry: a front-loading washer in a teak-louvred cabinet on the raised laundry platform against the west wall, under the chaipu; reached from the master bedroom's garden door along the engawa on one level", 9.8, 11.55, 23.0, 25.0, 1, "Teak louvres, SS legs", "rect"),
    ("F124", "Dining", "Pocket garden (tsuboniwa) in the south walkway outside the alcove window W11: an 8 in bed of ferns and moss stones against the lime-washed compound wall, a small stone lantern and a water bowl, an uplight; it stops short of the wet-area steps so the walkway keeps about 1'-9\" clear", 40.4, 46.0, 0.1, 0.8, 1, "Laterite edging, ferns, stone lantern", "rect"),
    ("F123", "Kitchen", "Garden rinse shower in the kitchen garden against the south boundary wall (off the road-facing kitchen wall): a stone platform with a slatted teak duckboard, a hand shower and tap on a teak post, hooks for towels and garden hats, a bamboo screen on its open sides; wash off garden or workshop dirt before going in; its water goes to the banana circle", 76.0, 77.8, 0.4, 2.2, 1, "Granite platform, teak duckboard, bamboo screen", "rect"),
    ("F34", "Kitchen", "L-counter, south run: prep sink under the dish-drying cabinet, a 5 ft clear prep run under the window W07 from the sink to the corner unit, deep drawers for vessels (stops clear of the garden door D57)", 56.1, 64.6, 3.4, 5.4, 1, "Granite top, ply carcass", "rect"),
    ("F60", "Kitchen", "Utensil rail with hooks beside the hob (ladles, tongs, strainers)", 66.45, 66.6, 5.6, 6.9, 1, "SS rail and S-hooks", "glass"),
    ("F35", "Kitchen", "L-counter, east run, now running to the north wall (hob centred at y 8.6 on solid wall, about 2 ft landing south and 4'-6\" north of it for the mixer and wet grinder; pull-out masala drawer beside the hob)", 64.6, 66.6, 5.4, 13.6, 1, "Granite top, cook faces east", "rect"),
    ("F68", "Kitchen", "Full-height corner unit in the south-east corner (pull-out larder; no blind corner)", 64.6, 66.6, 3.4, 5.4, 1, "Ply + laminate, full height", "rect"),
    ("F65", "Kitchen", "Prep sink, one deep 24 x 18 in bowl, drainboard on its east side, under the dish-drying cabinet", 57.6, 59.4, 3.6, 5.2, 1, "SS 304, under-mount", "rect"),
    ("F199", "Kitchen", "Dish-drying cabinet over the sink (the Nordic astiankuivauskaappi): 3 ft wide, 1 ft deep, its bottom open and 1'-8\" above the counter; a slatted stainless plate rack at the bottom and a cup and bowl rack above (about 4'-8\" and 5'-6\" from the floor), so washed things go straight up wet and drip into the sink, nothing to wipe or put away; open front in a teak frame so air moves through", 57.0, 60.0, 3.4, 4.4, 1, "Teak frame, SS 304 wire racks", "rect"),
    ("F37", "Kitchen", "Tall pantry unit 2 ft on the north wall east of the column, microwave inside at counter height, pull-outs (tall storage away from the hob)", 61.4, 63.4, 11.6, 13.6, 1, "Ply + laminate, full height, pull-outs", "rect"),
    ("F198", "Kitchen", "Shallow 9 in cupboard boxing in the column C11 between the dishwasher tower and the pantry, full height, flush with them: trays, chopping boards and pressure-cooker lids on edge", 60.6, 61.4, 11.6, 13.6, 1, "Ply + laminate, full height", "rect"),
    ("F197", "Kitchen", "Raised dishwasher tower on the north wall east of the fridge, 2'-1\" wide, full height, straight across the aisle from the sink (turn round with a plate and load it): a 60 cm built-in dishwasher (12-14 place, Indian-vessel programme, built-in water softener) set with its door bottom 1'-6\" above the floor so both racks load at hip height without bending; a drawer under it for detergent and softener salt, a cupboard above to 7 ft; panel front to match the cabinets", 58.5, 60.6, 11.6, 13.6, 1, "Ply + laminate tower, panel-front dishwasher", "rect"),
    ("F115", "Kitchen", "Corner counter between the pantry and the east run, 1'-2\": the back-up induction plate's place", 63.4, 64.6, 11.6, 13.6, 1, "Granite top on a ply base", "rect"),
    ("F36", "Kitchen", "Refrigerator at the west end of the straight north wall, beside the way to the dining door", 56.0, 58.5, 11.6, 13.6, 1, "Double-door, 2'6\" wide", "rect"),
    ("F53", "Living", "Floating TV console 4'-7\" x 1'-4\" wall-hung at 1'-3\" on the north wall opposite the sofa, under the clerestory, clear of the space in front of the pooja (set-top box and router inside, the floor below clear); 55 in TV above it, seen from the sofa about 7 ft away", 51.4, 56.0, 23.3, 24.6, 1, "Teak veneer, wall-hung", "rect"),
    ("F38", "Living", "Sofa 5' (2-3 seats) backed onto the kitchen wall (where the kitchen's living door was), facing north to the TV; the genkan just to its right, so whoever sits sees who comes in; the way from the main door to the dining and the bedrooms passes north and west of it, clear of chairs", 52.2, 57.2, 14.3, 16.9, 1, "Teak frame, cotton cushions", "rect"),
    ("F39", "Living", "Side table at the sofa's west end, 1 ft square, the reading lamp on it (no coffee table: the floor in front of the sofa stays open for whoever walks in from the genkan)", 51.0, 52.0, 14.6, 15.6, 1, "Teak", "rect"),
    ("F165", "Living", "Side table at the sofa's east end, for tea and the remote, beside the genkan step", 57.3, 58.1, 14.6, 15.4, 1, "Teak", "rect"),
    ("F114", "Living", "Built-in teak diwan 4'-10\" with storage under the north window, facing the room and the entrance (bolsters, floor mats for festival overflow seating); 1'-6\" clear of the pooja wall", 43.0, 47.8, 23.1, 24.6, 1, "Teak, cushions, storage below", "rect"),
    ('F59', 'Living', 'Large framed art piece, 3\'-3" wide x 4 ft high, on the living side of bedroom 2\'s east wall (the vista from the main door), with a picture light', 42.21, 42.36, 17.5, 20.8, 1, 'Teak frame, canvas or print under glass', 'rect'),
    ("F138", "Genkan (shoe-off foyer)", "Agari-kamachi line: a 4 in teak strip set flush in the floor along the genkan's west edge (kitchen wall to pooja wall) where the darker stone meets the living floor; it marks where shoes come off, with no step to trip on", 58.85, 59.35, 14.2, 20.9, 1, "Solid teak, oiled, flush", "rect"),
    ('F139', 'Genkan (shoe-off foyer)', 'Shoe cabinet (getabako) at seat height, 1\'-6", along the kitchen wall, louvred doors: you sit on its cushioned teak top to take shoes off; keys and a small vase at its end', 59.4, 62.6, 14.2, 15.4, 1, 'Teak, louvred, granite top', 'rect'),
    ("F140", "Genkan (shoe-off foyer)", "Grab post at the north end of the step, by the pooja corner: a slim teak post with a brass hand ring, to steady yourself stepping up or sitting down on the edge", 58.95, 59.25, 20.45, 20.75, 1, "Teak, brass ring", "rect"),
    ("F120", "Genkan (shoe-off foyer)", "Display niche (tokonoma) against the pooja's south wall, the first thing beside you as you step in: a low teak plinth 9 in high with a brass uruli of water and floating flowers, one seasonal object, a hidden picture light above; NE of the house, so water here suits vastu", 59.4, 60.9, 20.0, 21.0, 1, "Teak plinth, brass uruli", "rect"),
    ("F26", "Pooja", "Pooja mandapam on the east wall (idols face west; family faces east)", 62.0, 62.6, 21.6, 24.4, 1, "Carved teak", "rect"),
    ("F41", "Poomukham (verandah)", "Oonjal (swing) 3'6\", north side of the verandah, hung from the mid beam, in the middle of the north half: its arc clear of the entrance walk, the wall and the charupadi", 64.6, 67.9, 22.2, 23.7, 1, "Teak, chains to beam", "rect"),
    ("F118", "Poomukham (verandah)", "Louvred guest-shoe cabinet 3 ft high on the verandah side of the genkan wall, under W46", 63.4, 64.6, 14.4, 16.3, 1, "Teak, louvred", "rect"),
    ("F121", "Poomukham (verandah)", "Kolam stone at the main door: a smooth flamed-granite slab set flush in the verandah floor in front of the door, for the morning kolam", 63.4, 65.2, 17.25, 20.25, 1, "Black granite, honed, flush", "rect"),
    ("F122", "Poomukham (verandah)", "Stone lamp pedestal 2'-6\" high beside the door's north jamb for the nilavilakku, lit at dusk (sandhya deepam), facing east to the road", 63.4, 64.0, 20.95, 21.55, 1, "Granite, brass nilavilakku", "rect"),
    ("F125", "Poomukham (verandah)", "Rain-chain basin: a copper rain chain from the gutter outlet into a granite basin of pebbles at the north-east corner (you see and hear the rain); the basin overflows into the rain line to the sump", 72.5, 73.5, 26.0, 27.0, 1, "Copper chain, granite basin", "rect"),
    ("F149", "Poomukham (verandah)", "Cane easy chair with a high back and arms (easy to get up from), facing the other across a side table: the parents' daily sit-out, in the shade, looking out to the forecourt and the gate", 64.8, 66.4, 14.4, 16.1, 1, "Cane on a teak frame, cushion", "rect"),
    ("F150", "Poomukham (verandah)", "Small teak side table for tea and the newspaper", 66.5, 67.3, 14.7, 15.7, 1, "Teak", "rect"),
    ("F151", "Poomukham (verandah)", "Second cane easy chair, facing the first", 67.4, 69.0, 14.4, 16.1, 1, "Cane on a teak frame, cushion", "rect"),
    ('F154', 'Master bath', 'Grab bar on the east wall beside the WC, on blocking', 27.06, 27.21, 8.6, 10.6, 1, 'SS 304', 'glass'),
    ('F155', 'Common bath', 'Grab bar on the west wall beside the WC, on blocking', 27.79, 27.94, 8.6, 10.6, 1, 'SS 304', 'glass'),
    ("F69", "Poomukham (verandah)", "Charupadi: built-in teak seat with a sloping backrest between the pillars, north of the steps", 69.6, 70.9, 21.45, 23.95, 1, "Laterite base, teak seat and backrest", "rect"),
    ('F203', 'Bedroom 2', 'Double bed 4\'-6" x 6\'-6", head to the west wall (the master\'s wall), about 2\'-7" to 2\'-10" clear on both sides', 27.71, 34.21, 17.5, 22.0, 1, 'Teak', 'rect'),
    ('F204', 'Bedroom 2', 'Floating bedside shelf with a reading light (north side)', 27.75, 28.85, 22.1, 22.7, 1, 'Teak, wall-hung', 'rect'),
    ('F218', 'Bedroom 2', 'Floating bedside shelf with a reading light (south side)', 27.75, 28.85, 16.8, 17.4, 1, 'Teak, wall-hung', 'rect'),
    ('F205', 'Bedroom 2', 'Easy chair with arms in the north-east corner by the window, a lamp beside it', 39.6, 41.6, 22.4, 24.4, 1, 'Teak frame, cotton cushions', 'rect'),
    ('F209', 'Common bath', 'Fixed glass panel on the north side of the walk-in shower in the south-west corner, no kerb', 27.79, 30.3, 6.85, 7.0, 1, '8 mm toughened glass', 'rect'),
    ('F223', 'Common bath', 'Fold-down shower seat with a grab bar over it, on the wet wall inside the shower', 27.79, 29.1, 4.2, 5.7, 1, 'SS 304 frame, teak-look slats', 'rect'),
    ('F210', 'Common bath', 'Towel rail with two robe hooks on the east wall, north of the basin', 35.14, 35.29, 8.2, 9.2, 1, 'SS 304', 'rect'),
]
# extra placements (same item, additional copies drawn on plan)
EXTRA_DRAW = []

# ---------- roof slab level ("F1"): option C builds no first floor yet ----------
# The RCC slab over the ground floor is the future first floor. On it now: the attic under the tiled roof (light steel trusses on a
# 1'-6" kerb, re-erected on the first floor's walls when that is built) and an open roof terrace over the kitchen front, reached by
# the outside stair. The frame and footings are sized for the future first floor.
ROOMS_F1 = [
    ("R60", "Attic (future first floor)", 12, 61, 3, 25, "Roof"),
    ("R61", "Roof terrace", 61, 67, 3, 12, "Roof"),
]
WALLS_F1 = [("X", 3, 12, 61), ("X", 25, 12, 61), ("Y", 12, 3, 25), ("Y", 61, 3, 25)]  # the truss kerb round the slab
EXTERIOR_F1 = {("X", 3), ("Y", 12), ("X", 25), ("Y", 61)}
EXTRA_EXT_WALLS_F1 = set()
WET_WALLS_F1 = set()
# Railings at the roof terrace (axis, c, s, e): 3'-6" MS railing, vertical bars at 100 mm or less; open to the stair's top landing at x 67, y 3-6.5
RAIL_H = 3.5
RAILS_F1 = [("X", 3, 61, 67), ("Y", 67, 3, 6.5), ("Y", 67, 10, 12), ("X", 12, 61, 67)]
JALI_RAILS = set()


FULL_JALI_RAILS = set()


def is_jali_rail(axis, c, s):
    return (axis, c) in JALI_RAILS or (axis, c, s) in JALI_RAILS
TERRACE_POSTS = []
# Outside stair (option C): flights (x1, x2, y1, y2, the way it rises, risers, z at its foot above finished ground) and
# landings (x1, x2, y1, y2, z). 17 risers of about 7.2 in from the verandah (1'-10" up) to the slab top (12 ft), 10 in treads, 3'-6" flights.
# Clockwise going up (20 Dec 2026, owner): from the verandah the first flight climbs south along the kitchen front, turns right at the half landing, the second comes back north to the top landing, then west onto the roof terrace.
STAIR = {
    "risers": 17, "tread": 10 / 12, "rise": 12.0 - 1.8333, "outside": True, "base": 1.8333,
    "flights": [(70.9, 74.4, 4.0, 14.0, "S", 13, 1.8333), (67.4, 70.9, 4.0, 6.5, "N", 4, 1.8333 + 13 * (12.0 - 1.8333) / 17)],
    "landings": [(70.4, 74.4, 14.0, 15.75, 1.8333), (67.4, 74.4, 0.5, 4.0, 1.8333 + 13 * (12.0 - 1.8333) / 17), (67.4, 70.9, 6.5, 10.0, 12.0)],
    "rails": [("Y", 74.4, 0.5, 15.75), ("X", 0.5, 67.4, 74.4), ("Y", 67.4, 0.5, 3.0), ("Y", 70.9, 4.0, 14.0), ("X", 10.0, 67.4, 70.9)],  # MS railings with handrails, both sides of each flight
}
# First-floor slab outline (pieces) and the voids it leaves
SLAB_F1 = [(12, 61, 3, 25), (61, 67, 3, 14)]  # option C: the whole ground floor, the kitchen front as the roof terrace

# ---------- structural frame: PRELIMINARY, for the structural engineer to size and confirm (sheet S-101) ----------
# Columns: id, x, y (centre), w (along x), d (along y), note. Sizes in ft: 0.75 x 1.0 = 230 x 300 mm, 1.0 set along the wall.
# Kept clear of every door and window on both floors; corners on outer walls set in so their outer faces are flush.
COLUMNS = [
    ("C1", 12.125, 3, 1.0, 0.75, "South-west corner"),
    ('C2', 20.5, 3, 1.0, 0.75, 'South wall, in the master bath west of its window'),
    ('C3', 27.5, 3, 1.0, 0.75, 'South wall, on the wet wall between the baths (x 27.5)'),
    ('C4', 34.5, 3, 1.0, 0.75, 'South wall in the common bath, east of its window'),
    ("C5", 42, 3, 1.0, 0.75, "South wall where the dining's west end meets the dining"),
    ("C6", 53, 3.125, 0.75, 1.0, "On the kitchen-dining wall, south end"),
    ("C7", 61, 3.125, 0.75, 1.0, "South wall at the main slab's east edge, in the kitchen; clear of the kitchen window W07"),
    ('C8', 35.5, 11.0, 0.75, 0.75, "At the common bath's north-east corner, where the passage opens to the dining's west end"),
    ("C9", 42.3, 12.33, 0.75, 1.0, "Free-standing at the meeting of the dining, its west end and the living (the den's walls are gone)"),
    ("C10", 53, 12.33, 1.0, 0.75, "On the kitchen-dining wall, north end"),
    ("C11", 61, 12.9, 0.75, 1.0, "At the main slab's east edge, standing in the kitchen 3 in off its north wall (boxed in by a shallow cupboard between the dishwasher and the pantry); clear of W46"),
    ('C12', 12, 14.5, 0.75, 1.0, "West wall in the master, north of the garden door, in line with bedroom 2's south wall"),
    ('C13', 27.5, 14.5, 1.0, 0.75, 'At the corner of the master, bedroom 2 and the passage'),
    ('C14', 34.5, 14.5, 1.0, 0.75, "In bedroom 2's south wall, by the wardrobe-free stretch west of the DB cupboard"),
    ("C15", 12.125, 25, 1.0, 0.75, "North-west corner"),
    ('C16', 27.5, 25, 1.0, 0.75, 'North wall, between the master and bedroom 2'),
    ("C17", 34.5, 25, 1.0, 0.75, "North wall of bedroom 2, east of its window"),
    ("C18", 49, 25, 1.0, 0.75, "North wall of the living, west of the living window W09"),
    ("C19", 60.875, 25, 1.0, 0.75, "North-east corner of the main block"),
    ("C20", 66.875, 3, 1.0, 0.75, "Kitchen front, south-east corner: carries the roof terrace and the stair's top landing (option C)"),
    ("C21", 66.875, 14, 1.0, 0.75, "Kitchen front, north-east corner, under the roof terrace (option C); clear of the window W08"),
]
# How far each column runs; any id not listed runs from the footing to the first-floor ring beam.
#   "G": footing to the ground-floor ring beam / slab; "G+stub": footing to the slab plus a stub for a steel post;
#   "stub": a stub on a first-floor beam only.
COLUMN_RUNS = {}  # option C: every column runs from its footing to the truss kerb on the slab, with starter bars left for the first floor
STUB_H = 1.5  # RCC stub above the terrace floor; the steel post's base plate bolts on top, clear of standing water


def column_span(cid):
    """(bottom, top) of a column above finished ground, ft. Footing columns are drawn from finished ground."""
    run = COLUMN_RUNS.get(cid, "G+F1")
    U = LEVELS["FFL"] + LEVELS["upper_ffl"]
    return {"G+F1": (0.0, U + LEVELS["upper_wall_top"]), "G": (0.0, LEVELS["FFL"] + LEVELS["wall_top"]),
            "G+stub": (0.0, U + STUB_H), "stub": (U, U + STUB_H)}[run]


# Beams: id, level, x1, y1, x2, y2, note. Levels: "plinth" (top at FFL), "first floor" (cast with the slab),
# "roof" (ring beam at the top of the first-floor walls; over the single-storey kitchen front it is the ground-floor ring beam).
BEAMS = [
    # plinth beams: under every ground-floor wall and the verandah edge, tying every footing column both ways
    ("PB1", "plinth", 12, 3, 67, 3, "South wall"),
    ("PB2", "plinth", 12, 25, 63, 25, "North wall"),
    ("PB3", "plinth", 12, 3, 12, 25, "West wall"),
    ("PB4", "plinth", 67, 3, 67, 14, "Kitchen front east wall, C20-C21"),
    ("PB5", "plinth", 63, 14, 63, 25, "Front wall of the living, 2 ft out under the poomukham roof (9 in load-bearing brick)"),
    ("PB6", "plinth", 61, 14, 67, 14, "Kitchen north wall to the genkan and the verandah, to C21"),
    ('PB7', 'plinth', 19.5, 3, 19.5, 11, 'Work corner / master bath wall'),
    ('PB8', 'plinth', 34.5, 3, 34.5, 25, 'Tie C4-C14-C17, under the common bath floor and bedroom 2'),
    ('PB9', 'plinth', 42, 3, 42, 12.33, "Tie C5-C9 (the dining's west end runs open into the dining)"),
    ("PB10", "plinth", 53, 3, 53, 14, "Kitchen / dining wall"),
    ('PB11', 'plinth', 19.5, 11, 35.5, 11, 'North wall of the two baths'),
    ('PB12', 'plinth', 12, 14.5, 42, 14.5, "Tie C12-C13-C14 under the master, then bedroom 2's south wall"),
    ('PB13', 'plinth', 27.5, 3, 27.5, 25, 'Tie C3-C13-C16: the wet wall between the baths, then the master / bedroom 2 wall'),
    ('PB14', 'plinth', 42, 14.5, 42, 25, 'Bedroom 2 / living wall'),
    ('PB21', 'plinth', 35.5, 3, 35.5, 11, 'Common bath east wall, to C8'),
    ("PB15", "plinth", 53, 14, 61, 14, "Kitchen north wall"),
    ("PB16", "plinth", 57, 21, 57, 25, "Pooja west wall"),
    ("PB17", "plinth", 59, 21, 63, 21, "Pooja south wall"),
    ("PB18", "plinth", 63, 25, 70.4, 25, "Verandah north edge (timber pillars, not RCC)"),
    ("PB19", "plinth", 70.4, 12.5, 70.4, 25, "Verandah front edge under the four timber pillars"),
    ("PB20", "plinth", 67, 12.5, 70.4, 12.5, "Verandah south edge"),
    # slab beams (cast with the slab), sized for the future first floor: on every column line, round the edges and the terrace
    ("FB1", "first floor", 12, 3, 67, 3, "South edge, on to the roof terrace"),
    ("FB2", "first floor", 12, 25, 61, 25, "North edge"),
    ("FB3", "first floor", 12, 3, 12, 25, "West edge"),
    ("FB4", "first floor", 61, 3, 61, 25, "East edge of the main slab, on C7, C11 and C19: the future first floor's east wall"),
    ('FB5', 'first floor', 27.5, 3, 27.5, 25, 'C3-C13-C16'),
    ("FB6", "first floor", 34.5, 3, 34.5, 25, "C4-C14-C17"),
    ("FB7", "first floor", 42, 3, 42, 12.33, "C5-C9 (a downstand where the den wall was)"),
    ('FB8', 'first floor', 34.5, 12.33, 42.3, 12.33, "From FB6 to C9, over the dining's west end"),
    ("FB9", "first floor", 42.3, 12.33, 61, 12.33, "C9-C10-C11"),
    ("FB11", "first floor", 49, 12.33, 49, 25, "Secondary beam over the living, to C18"),
    ('FB12', 'first floor', 12, 14.5, 34.5, 14.5, "C12-C13-C14: across the master's ceiling, then over bedroom 2's south wall"),
    ("FB16", "first floor", 67, 3, 67, 14, "Roof terrace east edge, on the kitchen's load-bearing east wall; the outside stair's top landing bears on it"),
    ("FB17", "first floor", 61, 14, 67, 14, "Roof terrace north edge, on the kitchen's north wall"),
    # roof: the 1'-6" truss kerb on the slab edge (the main roof trusses bolted to it), and the bond beam on the living's front strip
    ("RB1", "roof", 12, 3, 61, 3, "South kerb"),
    ("RB2", "roof", 12, 25, 61, 25, "North kerb"),
    ("RB3", "roof", 12, 3, 12, 25, "West kerb"),
    ("RB4", "roof", 60.9, 3, 60.9, 25, "East kerb, on FB4"),
    ("RB18", "roof", 63, 14, 63, 25, "Front wall of the living, single storey: RCC bond beam on its 9 in load-bearing brick wall, under the poomukham roof"),
    ("RB19", "roof", 61, 25, 63, 25, "North wall of the 2 ft strip: bond beam"),
]


def beam_z(b):
    """Top of a beam above finished ground, ft."""
    _, level, x1, _, x2, _, _ = b
    F, U = LEVELS["FFL"], LEVELS["FFL"] + LEVELS["upper_ffl"]
    if level == "plinth":
        return F
    if level == "first floor" or min(x1, x2) >= 61:  # the single-storey kitchen front's ring beam is at the slab level
        return U if level == "first floor" else F + LEVELS["wall_top"]
    return U + LEVELS["upper_wall_top"]
# A west balcony was tried and dropped (22 Nov 2026); kept as None so the drawing code skips it
BALCONY = None
# Planter box grilles outside windows: window id -> depth in ft (galvanised MS box grille with a planter tray, watered from inside)
PLANTER_GRILLES = {}
# Light well over the dining table (slab void): rail round it, walk-on jali grating and a closable glazed lid for AC and monsoon
LIGHT_WELL = None  # the light well over the dining was dropped (the dining has its own south window)

DOORS_F1 = []
WINDOWS_F1 = []
FURNITURE_F1 = [
    ("F200", "Attic (future first floor)", "Water tank 1,000 L on a steel platform off the slab, near the ridge over the master (south-west, vastu), filled from the sump by pump; reached by a 2'-6\" hatch in the passage ceiling with a fold-down loft ladder", 21.0, 24.6, 10.0, 13.6, 1, "Food-grade LLDPE tank, insulated", "rect"),
    ("F201", "Roof terrace", "Solar PV, two large panels (about 1.1 kW, all the small terrace holds) on a galvanised frame tilted south, its low edge at 1 ft, its high edge at 2'-8\", cleaned from the top landing and the gap round it; a bigger system (3 kW needs about 160 sq ft) would go on the south slope of the main roof; wired down to the inverter in the den", 61.6, 66.6, 3.4, 11.6, 1, "Mono PERC panels, GI frame", "rect"),
]
EXTRA_DRAW_F1 = []

FINISHES = [  # spaces, floor, walls (incl. skirting / dado), ceiling, notes
    ("Living, dining", "Kota stone 2 x 2 ft, honed matt and sealed, never mirror-polished (grip for bare feet); if a Guntur / Vijayawada yard has no good Kota, honed Cuddapah (Kadapa) stone or Tandur stone", "4 in flush skirting and door thresholds in Rajasthan green marble (or local green granite); lime-finish or mineral paint", "RCC slab soffit at 9'-5\", plastered (the ventilated attic above keeps the sun off it)", "Stone hides dust better than glossy white tile"),
    ("Bedrooms, dressing", "Kota stone, honed and sealed, as the living (or Cuddapah / Tandur)", "4 in flush Rajasthan green skirting; putty + washable emulsion", "RCC slab soffit at 9'-5\", plastered", "The ventilated attic over the slab keeps the sun off it, so the rooms stay cool"),
    ("Pooja", "Rajasthan green marble, honed and sealed (or local green granite): the one room in the house floored in the accent stone", "Teak panelling behind idol; 4 in green marble skirting", "Teak / board at 9'-6\"", "Idols on the east wall facing west (family faces east); lamp niche with heat-proof back"),
    ("Kitchen", "Kota stone, honed (not polished) and sealed against oil, as the rest of the house (or Cuddapah / Tandur); turmeric and tamarind wiped up the same day", "Tile / stone full height between counter and wall cabinets", "Moisture-resistant board at 9'-6\", storage loft above", "Counter granite (local Ongole / Chimakurthy), 2 ft deep; deep drawers for vessels, pull-out masala drawer by the hob, utensil rail on the wall beside it"),
    ("Master bath, common bath", "Anti-skid ceramic (R11), falls 1:60 to drain", "Tiles to 7 ft; full height in shower; waterproofing 12 in up all walls, 7 ft in shower", "Moisture-resistant board / PVC at 8'-6\"", "Recessed tiled shower niche with a sloped sill; mirror cabinet over the basin; towel and clothes hooks at the dry end; 12 mm step down, no raised threshold; the master bath door opens outward, the others inward, all on lift-off hinges with emergency-release locks; SS grab bars by the WC and in the shower."),
    ("Wash deck and back laundry", "Flamed granite (anti-skid), falls 1:60 to a gully", "3 ft granite dado on the house wall behind the taps", "Open, under the chaipu", "Grab bars by the stool and the kitchen door; one 6 in step from the kitchen; handrails at every step; no slippery polish"),
    ("Outside stair", "RCC treads and landings with a flamed granite (or Kota) top, two grooved anti-slip lines at each nosing; 10 in treads, 7.2 in risers", "Plain MS railings on both sides of both flights and round the landings, square bars at 4 in gaps, a round handrail at 3 ft above the nosings carried 1 ft past the top and bottom steps; zinc primer and enamel", "Open to the sky", "Lights at the foot and the top landing, 2-way; the stair is for the tank, the solar panels and the roof, not for daily use"),
    ("Hall, landing, passage", "Kota stone, honed and sealed (or Cuddapah / Tandur)", "4 in flush Rajasthan green skirting; washable paint", "Slab soffit / board", ""),
    ("Attic (on the slab)", "Bare RCC slab with a waterproof coat; a timber walkway from the hatch to the tank", "The 1'-6\" RCC kerb the trusses stand on", "The tiled roof's underside: membrane and 50 mm insulation", "Meshed vents at the eaves and the ridge keep it ventilated; a light at the tank and one at the hatch"),
    ("Roof terrace (over the kitchen front)", "Terracotta anti-skid tile on a waterproofed slab, falls 1:80 to the outlet in the north-east corner", "Plain MS railing 3'-6\" on the south and north sides, open to the stair's top landing", "Open to the sky", "Slab waterproofing and a 48 h flood test before tiling: it sits over the kitchen; the solar panels on a galvanised frame"),
    ("Poomukham, steps", "Flamed / leather-finish granite (not polished)", "Granite skirting; plinth face clad 2 ft (splash zone)", "Exposed rafters + board", "Polished stone is slippery when wet"),
    ("Exterior", "Plinth apron: PCC 3 ft wide sloped away", "AAC + 20 mm plaster with waterproof additive; elastomeric paint", "-", "Drip grooves under every sill and sunshade"),
    ("Roof (all)", "Mangalore clay tiles, every edge tile clipped / screwed", "Membrane + 50 mm insulation on cement-fibre deck", "Light steel trusses on a 1'-6\" RCC kerb on the slab for the main roof, on the ground-floor ring beam for the poomukham gable", "Cyclone winds: tie trusses down with holding-down bolts"),
]

OPEN_ISSUES = [
    ("Roof", "Option C roof: the main hip now sits low on the slab, and the poomukham roof runs 4 ft into its east end with two valley gutters; the main roof's east eave overhangs the roof terrace by 1'-6\". Check the valleys and the eave over the terrace with the roofer", "Architect / roofer", "Open"),
    ("Option", "Option C (single storey now, slab and frame ready for a first floor, outside stair) against option A (duplex, SE kitchen) and option B (north band): choose before structural design", "Owner", "Open"),
    ("Stair", "Outside stair north-south from the verandah (17 risers, a 13-riser first flight: within the code, tiring for daily use): confirm with the structural engineer the half landing's posts beside the south walkway and the top landing bearing on the kitchen's east wall; confirm its look from the road", "Owner / structural engineer", "Open"),
    ("Master bed", "Bed head east in the master (owner's choice): mention it to the vastu consultant", "Owner / vastu consultant", "Open"),
    ("Wash deck", "How mother washes utensils on the south wash deck (tap height, a platform or the floor); the walkway there is about 2'-9\"; is there a south compound wall, and its exact clear width", "Owner", "Open"),
    ("Finishes", "Colour and material scheme to choose: five looks to compare in the 3D model (As drawn, Classic Kerala refined, Chettinad ochre, Modern tropical, Lime and green); decide before ordering floor tiles, paint and door finishes", "Owner", "Open"),
    ("Land", "Survey the plot (170 ft deep, 27 / 30 / 40 ft wide) and confirm the setbacks for a house that may get a first floor: 6 ft at the back (the house grew 2 ft west) and 2-4 ft at the sides are tight; the front setback is ample (109 ft)", "Architect / surveyor", "Open"),
    ("Site", "Workshop and shops as a demountable kit (bolted steel frame, precast post-and-panel walls, insulated sheet roof, a shared toilet cabin): confirm the panel supplier (the same as the compound wall), the anchor-bolt footings and the wind bracing for cyclone gusts; rough cost Rs 1.5-2 L for the workshop and Rs 3.5-5 L for both shops", "Engineer / owner", "Open"),
    ("Site", "Future rental shops on the road front: commercial setback and permission, separate meters, a shared toilet; decide whether to cast their plinth and service sleeves with the compound wall", "Architect / panchayat", "Open"),
    ("Site", "Septic tank in the plot's north-west quadrant between the forecourt and the car porch (tanker access from the porch), the soak pit on the south side 60 ft from the borewell; the plot centre (about x 97, y 16) stays open in the vegetable garden; the vastu consultant to confirm the septic position for the whole plot", "Vastu consultant / engineer", "Open"),
    ("Structure", "RCC frame, footings and slab sized for a future first floor (columns with starter bars at slab level); the roof terrace slab over the kitchen front on new corner columns C20 and C21; the outside stair on its own small footings", "Structural engineer", "Open"),
    ("Layout", "TV at the west end of the living's north wall under a clerestory on a floating console, sofa facing north about 7 ft away (door to its right): confirm screen size (55 in suggested; 65 in is the most at this distance), a concealed HDMI/data conduit, and blinds on the dining windows behind the sofa if they glare on the screen", "Owner", "Open"),
    ("Land", "Agricultural land: confirm conversion to non-agricultural use with the gram panchayat / collector (AP repealed the NALA Act in 2025; new process to be confirmed)", "Owner / surveyor", "Open"),
    ("Land", "Building permission route (panchayat vs DTCP / APCRDA via APDPMS) and setbacks under AP Building Rules 2017, including any height rule for two storeys", "Architect", "Open"),
    ("Soil", "Soil test (bore holes to 3 m min): black cotton soil is common in Guntur. Foundation type (isolated footings below active zone, under-reamed piles, or soil replacement) depends on it; two storeys raise the column loads", "Structural engineer", "Open"),
    ("Services", "Groundwater: test TDS, hardness, fluoride. Plan RO for drinking and a softener for bathrooms if hardness is high", "Plumber / owner", "Open"),
    ("Services", "Septic tank in the front land between the forecourt and the car porch, soak pit on the south side (percolation test for the soak pit size); the vastu consultant to confirm the tank position", "Engineer", "Open"),
    ("Vastu", "Pooja shutters D11 are now bi-fold, opening inward and folding flat against the side walls: confirm with the vastu consultant (outward opening is the other choice)", "Owner / vastu consultant", "Open"),
    ("Vastu", "Kitchen garden door D57 on the south wall near the south-east corner: confirm with the vastu consultant (it serves the wash deck)", "Owner / vastu consultant", "Open"),
    ("Services", "Water tank: 1,000 L in the attic on the slab near the ridge over the master (south-west, vastu), reached by a hatch in the passage ceiling; or on the roof terrace (easier to reach by the outside stair, but the terrace is in the south-east). Decide with the vastu consultant", "Owner / vastu consultant", "Open"),
    ("Services", "Electrical load (with ACs), service connection size, earthing, inverter / solar PV", "Electrical engineer", "Open"),
    ("Vastu", "Option C: master in the south-west (bed head east), both baths on the south wall, kitchen in the south-east, pooja in the north-east, outside stair in the south-east rising clockwise, no toilet beside or above the kitchen: confirm with the vastu consultant", "Owner / vastu consultant", "Open"),
    ("Levels", "Survey road and field levels; plinth at 2 ft above finished ground (raise if site floods)", "Surveyor / architect", "Open"),
]

DUPLEX_DECISIONS = [
    "Main door and the way to the bedrooms (20 Dec 2026, owner): the main door is one 4 ft opening with a pair of 2 ft leaves meeting in the middle (it had been drawn as two separate 2 ft doors, which read as two gaps); the shallow DB cupboard at the mouth of the passage goes, so the way from the living to the bedrooms is clear (about 3'-11\" past the store's corner), and the DB, the router and the inverter move into a ventilated section at the north end of the dining's full-height store.",
    "Plan revised from the working draft (20 Dec 2026, owner, after an architect's review): both baths grow to 8 x 8 ft (master bath x 19.5-27.5, common bath x 27.5-35.5, back to back on the wet wall at x 27.5, the WCs on the north wall, walk-in showers with a fold-down seat and a grab bar, louvred 2'-6\" vents at 5 ft sill with exhaust fans); the family sitting goes and its space becomes the dining's west end, with a full-height 2 ft store along it (crockery, the RO purifier, provisions, linen, mops); the master / bedroom 2 wall moves onto the wet wall's line (x 27.5). The master bed's head turns to the east wall (both sides 8-12 ft from the bath door, no WC behind the bed head; vastu accepts head east, to mention to the vastu consultant), the 2 ft stub wall goes, the master bath door moves to the bath's north wall facing the bed (3 ft, opening out into the bedroom), a second wardrobe goes in the work corner and the desk shifts east under its window (an external sunshade over it), a new north window W62 lights the easy chair. Bedroom 2's east wall moves from x 40 to x 42 and the 2 ft reading nook goes: bedroom 2 is 14'-6\" x 10'-6\", the bed has 2'-7\" to 2'-10\" clear each side, the wardrobe is on the east wall, a jali vent over its door; the art piece hangs on the living side of the new wall. The common bath gets a sliding door at the passage's east end (it no longer clips the WC or faces bedroom 2's door). The main door becomes a pair of 2 ft leaves and the genkan shoe cabinet is built at seat height. The dining's crockery counter goes into the store, so there is about 2'-4\" behind the south chairs. A door holder on the kitchen-dining door; the west garden door's glass shaded.",
    "Outside stair north-south (20 Dec 2026, owner): you step off the verandah's south end onto a landing at verandah level beside the entrance steps (it replaces the south cheek wall) and climb 13 risers south along the kitchen front to a half landing, turn right and climb 4 risers back north to the top landing, then step west onto the roof terrace. 17 risers of about 7.2 in from the verandah, 10 in treads, 3'-6\" flights, still rising clockwise in the south-east. It ends at x 74.4 instead of 81; the top landing stops short of the verandah roof's eave, so there is full headroom; the south walkway passes under the half landing, with the gas cage beneath it.",
    "Baths moved 2 ft east, bedroom 2 longer (20 Dec 2026, owner): the master bath (x 19.5-25.5) and the common bath (x 25.5-32.5) shift 2 ft east so the work corner in the south-west grows to 7'-6\" x 7 ft; the master widens to 17 ft (x 12-29) to keep a 3'-6\" strip beside the bed; bedroom 2 grows to 11 x 11'-6\" (x 29-40), with a second north window; the reading nook narrows to 2 ft (bookshelf and art); the family sitting is 9'-6\" wide. Both WCs turn to the north wall so you sit facing south (vastu). By the 16-zone method measured from the house centre the baths are still in the west-south-west / south-west zones: a 2 ft shift does not change that, and reaching the south-south-west would mean detaching the master bath.",
    "Option C made a 2 BHK (20 Dec 2026, owner): the bedroom on the south (the den with its daybed) goes and its walls come down, so the dining runs on into a family sitting (TV, sofa) and the reading nook widens to 5 ft; no walk-in: the master runs the full depth (x 12-27) with its wardrobe on the west wall and its bed head south on the master bath's wall; the master bath (6 x 7 ft) moves to the south wall, with the work corner (desk under the south window) beside it in the south-west, open to the bedroom; a common bath (7 x 7 ft) sits just east of it on the south wall, back to back on one wet wall and soil stack, and serves bedroom 2 from a 3'-6\" square passage (bedroom 2, the master and the common bath all open off it); bedroom 2 (10 x 12 ft) is on the north. The baths drain straight south; the soil line runs west and up the back to the north line. Columns C8, C13, C14 and C16 moved onto the new walls.",
    "Option C (20 Dec 2026, owner): option A's front half kept as it is (living, pooja, genkan, dining, the SE kitchen, the poomukham); the internal stair dropped and the west half re-planned as a single storey: the master bedroom 18 ft wide (x 12-30) in the south-west, bed head south; the master bath in the north-west corner (the old guest bath, 2 ft longer), reached from the bedroom through a 6'-6\" walk-in wardrobe (bed, dressing, bath); a den (TV and day room, 12 x 9 ft) on the old stair with a sliding door to the passage and a jali to the dining; the old den a guest bedroom (9'-6\" x 9'-8\"); the powder room grown into a guest bath with a shower, off the passage, serving the guest bedroom and visitors; the reading nook kept, open to the living. A passage (x 30-39.5, y 12-15.35) from the living reaches the master, the guest bedroom, the guest bath and the den without passing through a bedroom. No first floor for now: an RCC slab over the whole ground floor, sized with the frame and footings for a future first floor, under the same tiled hip roof on light steel trusses on a 1'-6\" kerb (a ventilated attic); the kitchen front's lean-to replaced by a flat roof terrace (solar PV) reached by an outside RCC dog-leg stair in the south-east, 20 risers of 7.2 in, rising clockwise (first flight east along the kitchen garden, the second back west to the kitchen's south-east corner); the kitchen garden shortened to a bed along the south boundary and the herb spiral dropped. Water tank in the attic over the master (south-west).",
    "Floors in Kota stone with Rajasthan green accents (18 Dec 2026, owner): every dry room on both floors (living, dining, nook, stair hall, bedrooms, wardrobes, den, kitchen, upstairs living, lobby, store, theatre) in Kota stone 2 x 2 ft, honed matt and sealed, never mirror-polished, for grip; Rajasthan green marble, honed and sealed, for the pooja floor, the stair treads (grooved anti-slip nosings, Kota risers), the skirting and the door thresholds. Both are bought in Andhra through Vijayawada / Hyderabad yards; if either is scarce or dear, the local options are honed Cuddapah (Kadapa) or Tandur stone for the Kota and a local green granite (Prakasam belt) for the green. Bathrooms stay anti-skid ceramic, the verandah and genkan flamed granite, the terraces terracotta; kitchen counters stay granite (marble etches under lemon and tamarind).",
    "Master shower bench and half wall (15 Dec 2026, owner, after checking published guidance): in the master bath a 2'-6\" long, 3'-6\" high half wall of 3 in solid block with a 4 in granite ledge stands beside the WC and the bench, on the old glass line (glass above it to 6'-6\"), with full-height clear glass continuing west; the shower keeps about 2'-9\" clear depth (30 in is the usual minimum). The fold-down seat becomes a fixed bench 18 in high, 14 in deep, 2'-6\" wide at the shower's east end under the mixer, so the parents wash sitting down with the ledge in reach; the WC moves 3 in north. The guest bath's shower (2'-6\" wide) is too narrow for this and keeps its glass and fold-down seat.",
    "Theatre + work room zoned (15 Dec 2026, owner): the columns at x 53 split it into a cinema end (west, 11 ft) and a work end (east, 8 ft). Cinema: the 65 in screen stays on the solid west wall, the sofa-cum-bed sits on the south side about 7'-6\" away facing it, a 2'-4\" walkway runs along the north wall, and the door moves 2'-7\" east so you come in at the side of the seats, not beside the screen. Work: an L counter, a 7 ft desk on the south wall turning up the east wall under the window as the hobby counter, one swivel chair at the corner of the L; the desk power, data and lights move with it. The desk no longer sits in the viewing zone under the south window.",
    "Theatre colours (15 Dec 2026, owner): as most Indian media rooms do, the cinema end goes dark where the projector's light would bounce back onto the screen: the screen wall in dark teak-veneer panelling, charcoal fabric acoustic panels on the side walls within 3-4 ft of the screen, a dark rug under the sofa and charcoal blackout curtains on the south window; the ceiling (a light false ceiling with warm, dimmable cove light aimed away from the screen) and the work end stay in the house's light colours; matte finishes throughout, no gloss.",
    "Walk-in mirror on the suite door (15 Dec 2026, owner): the full-length mirror moves from the corner by the bath door (only about 3 ft to step back) to the walk-in face of the suite door D51 (solid-core, safety-backed mirror below the louvres), at the end of the aisle facing the north window, viewed from up to about 7 ft with the door shut for privacy; the corner keeps a hook rail and ledge.",
    "Walk-in wardrobe made a proper galley (15 Dec 2026, owner): with 2 ft hanging on both side walls the aisle to the bath was only about 2'-11\", the bare minimum for a two-sided walk-in and too tight for a room everyone walks through to reach the bath; the west run becomes 15 in open shelves for folded clothes (the usual galley pattern of 24 in rod opposite 12-18 in shelves, and how Indian wardrobes mostly keep saris and everyday clothes), the east run stays the only hanging side with a loft above it, the north drawer run stays; the aisle is now about 3'-8\".",
    "Dish-drying cabinet over the sink, window moved east (15 Dec 2026, owner): a Nordic drying cabinet (astiankuivauskaappi) hangs straight over the sink, 3 ft wide and 1 ft deep with its bottom open 1'-8\" above the counter, a slatted stainless plate rack at the bottom and a cup and bowl rack above, open-fronted in a teak frame, so washed things go up wet and drip into the sink with nothing to wipe or put away. To make room the south window W07 and its high vent move east past the column C7 to the prep counter (x 61.5 to 64.4, 2'-11\" instead of 4'-2\"): the cook looks out while chopping, where most standing time goes; the under-cabinet light moves under the drying cabinet. In the 3D the window had been hidden by its vent (same span, the wall under the vent filled it); the wall builder now keeps a band between stacked openings.",
    "Kitchen north wall straight, raised dishwasher (15 Dec 2026, owner): the kitchen's north wall, which stepped back from y 14 to y 12.5 east of x 61 and left the fridge and pantry sitting in a recess, now runs straight at y 14 from the dining to the east wall, taking 1'-6\" off the poomukham's south end between the genkan and the kitchen (the cane chairs, tea table and guest-shoe cabinet move north; the verandah keeps a 4 x 1'-6\" corner east of the kitchen). Along it one flush bank: the fridge, a 2'-1\" full-height tower with a 60 cm built-in dishwasher set with its door bottom 1'-6\" up so the parents load both racks at hip height without bending (straight across the aisle from the sink), a 9 in cupboard boxing in the column C11 (which stays, carrying the theatre's corner), the 2 ft pantry with the microwave, and a corner counter; the east run carries on to the wall, leaving 4'-6\" north of the hob for the mixer and wet grinder. The aisle becomes about 6'-2\" (4'-2\" with the dishwasher open). A model with an Indian-vessel programme and built-in softener (Guntur's hard water), phosphate-free detergent because the kitchen water feeds the banana circle; the wash deck stays for big vessels.",
    "Bedroom 2 furnished for living in (15 Dec 2026, owner): it had only the bed, one bedside shelf and the dresser; now a second bedside shelf (each side its own light and charging point), a reading corner in the north-west with an armchair, a floor lamp and a small side table, a 5 ft teak bench at the bed foot, a rug under the lower two-thirds of the bed, one framed piece above the headboard and a plant by the dresser; no TV or desk (the theatre and work room are next door).",
    "Theatre opens to the terrace (15 Dec 2026, owner): a 2'-10\" glazed teak door D58 from the work end onto the covered terrace just east of column C10, opening out beside the laundry corner, and a 2'-10\" north window W62 (between the door D36 and column C10) above the sofa's back onto the terrace; both get charcoal blackout curtains and sit behind or beside the seats, not facing the screen; the AC moves up above the window. The room now has windows south, east and north and its own way out to the terrace.",
    "Upstairs living as one sitting group (15 Dec 2026, owner): the south 4-5 ft stays a walkway from the stair to the lobby, the theatre and the terrace; north of it one group on a rug, open toward the stair: a 5 ft sofa on the east side with its back to the glazing (short enough to clear the terrace sliding door), a coffee table in front of it, a reading armchair facing it from the west with the bookshelf behind and a floor lamp, the window seat closing the north side, a lamp table in the corner; the fan over the group. Seats five or six, no TV.",
    "Theatre projector (15 Dec 2026, owner): the 65 in TV becomes a fixed 90 in ambient-light-rejecting screen with a 4K ultra-short-throw projector on the floating console (deepened to 1'-4\"), so there is no ceiling mount or cable run and the ceiling fan stays out of the beam. 90 in is the widest that leaves room for slim speakers on the 8'-7\" wall; at about 7'-6\" the sofa sits at roughly one screen diagonal, close and immersive.",
    "Powder room rearranged (15 Dec 2026, owner): the door moves to the east end of the south wall (hinged on the east jamb, the leaf flat against the east wall); the basin and mirror go on the west wet wall on your left just inside the door, and the WC goes to the far end on the same west wall (sitting facing east), with a grab bar on the north wall beside it. The stair hall in front has 5'-8\" of open floor before the stair.",
    "Shower entries clear of the WCs (15 Dec 2026, owner): in the upper toilet the shower's glass moves from its east side to its north side (facing the WC) and the shower grows to 2'-8\" x 2'-9\", opening east toward the door instead of straight at the WC. In the guest bath the WC and the shower swap corners: the WC to the north-west under the window (still sitting facing south, soil pipe still straight out north), the shower to the north-east (about 3'-3\" x 3') behind glass on its west side, opening south into the middle of the room; the vanity moves 1 ft south so the WC has about 2'-10\" in front; the door (hinged on its south jamb) stays.",
    "Guest bath and upper toilet by use (15 Dec 2026, owner): the guest bath (visiting relatives, a caregiver, the parents' second bath) gets a 2 ft vanity with a drawer in place of the wall basin, a shower niche with a glass shelf south of the mixer, a towel rail with robe hooks on the dry south wall and a motion-sensor night footlight; the upper toilet (the upstairs living, theatre and work room, guests at functions) gets a 2'-5\" basin counter with a cupboard for supplies, a shower niche on the south wall (not the west wall, which backs onto the walk-in's clothes), a towel rail with hooks on the east wall and a night footlight. No WC, shower, drain or door moves.",
    "Bedroom 2 bath niches (15 Dec 2026, owner): a 12 in shower niche with a glass shelf on the north wall of the walk-in shower (3'-6\" to 5 ft, clear of the corner column and the window), and a 14 in bath niche on the east wall just above the tub (2'-3\" to 3'-3\", 3 in deep, membrane unbroken because the walk-in's clothes are behind it); granite sills sloped to drain and small precast lintels over both.",
    "Bathtub upstairs (15 Dec 2026, owner, after research): the Bedroom 2 bath gets a 1700 x 750 mm acrylic tub in its north-east corner, running north-south against the east and north walls under the frosted window, and keeps a separate 3' x 3' walk-in shower in the north-west corner (glass on its south side, open to the east), so nobody has to shower standing in the tub. Tub taps on the north wall (not the east wall, which backs onto the walk-in's clothes); a 6 in sitting rim at the tub's south end with a vertical grab bar there and an L bar over the tub; thermostatic mixers and slide-rail hand showers in both; a towel rail between them and a teak stool by the rim (no closed cupboard: steam makes it musty; linen lives in the walk-in). Acrylic to keep the load on the upper slab low; the engineer to confirm the slab under it, and the sunk floor ponding-tested before filling. A full bath takes about 100-150 litres of warm water: a 50 litre geyser or solar hot water. Vastu: water in the north-east is generally fine; some prefer no heavy load there, to confirm with the consultant. The parents' daily bath stays the master bath downstairs.",
    "Master shower niches (15 Dec 2026, owner): two recessed niches 3 1/2 in deep join the half wall's ledge: one 12 in wide beside the mixer at 4'-6\" to 5'-6\", one 14 in wide on the south wall at 3 ft to 4'-6\" with a glass shelf, beside the corner column with about 1'-2\" of solid wall to the window (not under it, not a thin pier beside it); small precast lintels over both, and the mixer's pipes kept out of the east niche.",
    "Den window clear of the wardrobe (15 Dec 2026, owner): the den's small north window W61 moves 2'-11\" west, off the tall wardrobe's end and over the low bookshelf, so nothing stands in front of it.",
    "Den opened up (15 Dec 2026, owner): the armchair and coffee table go, side tables at the daybed's ends instead; the 6'-6\" x 3 ft sofa-cum-bed becomes a 6 x 2'-6\" daybed with bolsters, so about 6 ft of open floor runs between it and the TV, from the den door to the guest bath.",
    "Den TV wall cleared (15 Dec 2026, owner): the two full-height cupboards either side of the den's TV go; the TV hangs on the plain wall over a slim floating console, so the room reads wider. Guests' clothes go in the den wardrobe on the east wall.",
    "Big framed art facing the main door (15 Dec 2026, owner): the slim lamp niche at the end of the entry view gives way to a large framed art piece, 3'-3\" x 4 ft, on the nook's back wall between its south corner and the bookshelf, with a brass picture light above.",
    "Reading-nook bookshelf halved (15 Dec 2026, owner): the bookshelf narrows from 5 ft to 2'-6\" in the north half of the nook's back wall, its upper shelves for a few decorative pieces (brass lamp, vases, a plant), the rest of the wall plain.",
    "Water counter slimmer, table north (15 Dec 2026, owner): the water and crockery counter becomes a freestanding unit 1'-3\" deep (was 1'-9\") with glass-door crockery below, against the full 9 in south wall (a recess was considered and dropped: it would thin the outside wall to 4 in); the dining table and chairs move 6 in north, leaving about 1'-5\" behind the south chairs. The RO purifier hangs on the pier east of the window, its tap over the counter's east end.",
    "Dining table toward the stair (15 Dec 2026, owner): the table and its six chairs move 1'-6\" west, toward the stair wall, so the way to the new kitchen door is 3'-6\" clear instead of about 2 ft.",
    "Side tables, no coffee table (15 Dec 2026, owner): the coffee table goes for two small side tables at the sofa's ends, so the floor in front of the sofa is open and whoever walks in from the genkan passes freely; nothing for the elders' knees to catch.",
    "Living refurnished (15 Dec 2026, owner: chairs blocked the way): the armchair and the two easy chairs go, so the way from the main door past the sofa to the dining, the stair hall and the bedrooms is clear; the sofa moves 1'-4\" east to sit fully on the kitchen wall, the TV and coffee table with it (the TV still clear of the space in front of the pooja). Seating is the sofa and the diwan under the west window; the west end stays open floor.",
    "Front wall 2 ft out, sofa by the kitchen (15 Dec 2026, owner): the living's front wall moves 2 ft east into the poomukham (x 61 to 63), taking the genkan, the pooja and the main door with it, so the verandah is 8 ft deep. The strip is single storey under the poomukham roof (9 in load-bearing brick with a bond beam, a timber ceiling at the slab's height); the upstairs terrace edge stays on x 61. The kitchen's living door closes and the kitchen opens from the dining (a 2'-9\" door at the north end of the counter opening). The sofa backs onto the kitchen wall facing a TV on the north wall (the TV and the north window swap places; the TV stays clear of the space in front of the pooja); the living's west end becomes the parents' quiet corner with two easy chairs (later cleared, see below).",
    "Living route opened (15 Dec 2026, owner: the plan felt 'half', the stair hall read as a separate little room): the 2'-6\" stub wall between the stair hall and the reading nook goes, so the nook becomes a corner of one passage running from the living to the master and den doors (about 8 ft wide at the nook instead of 5'-8\"); the stair's jali to the dining stays.",
    "One straight master / den wall (15 Dec 2026, owner, from the walk-through): the wall between the master and the den runs straight on y 15.35 from the guest bath to the stair hall (it had a 4 in jog at x 28, where it met the partition between the two doors); it sits 4 in north of the upstairs wall and its beam FB12, which the slab takes; C13 moves to y 15.25, inside the wall; the den's TV wall, the master's alcove wardrobe and the guest bath's south wall move with it (bath 6'-6\" x 7'-8\").",
    "Alcove sized to the wardrobe (15 Dec 2026, owner): the alcove was 3'-2\" deep but a wardrobe needs 2 ft, so 1'-2\" was dead floor; the guest bath's south wall moves 1'-1\" south (y 18.4 to 17.35), the wardrobe (5'-10\" x 2 ft, with a loft to the ceiling) fills the alcove flush with the master's north wall, and the guest bath grows to 6'-6\" x 8 ft with a roomier dry zone.",
    "Master wardrobe alcove (15 Dec 2026, owner: the den store was too narrow, and the corner by the master's garden door sat unused): the strip south of the guest bath opens into the master bedroom instead of the den (its 6'-6\" of the master's north wall goes; the upstairs wall above rests on the beam FB12 between C12 and C13). A 6 ft full-height wardrobe sets into it against the bath wall, so the master has 12 ft of wardrobe; the alcove front is the dressing corner beside the garden door. The den's side of the strip becomes solid wall. A master bath in the south-west corner was asked about and ruled out: the south-west (nairutya) is the one corner every vastu school keeps free of toilets.",
    "Garden door from the master (15 Dec 2026, owner): the back-garden door moves from the den to the middle of the master bedroom's west wall, so mom steps from her room onto the engawa, along it to the laundry platform and the clothes line; the engawa grows south to meet it. The master wardrobe shortens to 6 ft south of the door, the high vent and the AC outdoor unit shift south. The den's leftover strip beside the guest bath becomes a walk-in store with a sliding door (later given to the master, see below). Vastu: a west door in the middle padas is usually counted good; the consultant to confirm.",
    "No hall: bedroom doors off the stair hall (15 Dec 2026, owner): the hall between the bedrooms goes. The master door (3 ft) and the den door (2'-6\") open straight off the stair hall at x 34.5, beside the dining, where the bedroom-wing double door was; a partition at y 15.35 between them. The master entry (6'-6\" x 3'-6\") runs west past the bath into the bedroom. The guest bath moves into the den's north-west corner (vastu: north-west suits a toilet), stacked under Bath 2; the den runs east to x 34.5 with a wardrobe on the powder-room wall where the old bath was, and its garden door shifts south. The upstairs toilet's WC moves to its north wall so its soil pipe drops in a boxed duct at the den's north wall. The x 28 wall keeps only the master bath door, so the column C13 sits in solid wall; C14 is turned to clear the den door.",
    "Junction column (15 Dec 2026, owner): a column at the junction of the master / den wall and the x 28 wall, between the master and den doors (the den door narrows to 2'-6\", the master door keeps 3 ft), so the y 15 line is a full frame; the two columns on the x 20.5 line go, its upstairs wall beam resting on the y 15 beam and the north wall beam (16 ft spans each), and the den window returns over the sofa-bed. 19 columns, renumbered C1-C19 (ids in earlier entries are the old ones).",
    "Fewer columns (15 Dec 2026, owner: too many and too close): two columns on the x 28 wall go, its beams resting on short cross beams at y 11.5 and y 18 that carry it to the columns on x 34.5 (6'-6\" away); the kitchen front's two corner columns go, its walls built as 9 in load-bearing brick with an RCC bond beam (single storey, a light roof). 20 columns, renumbered C1-C19.",
    "Wall lines merged onto a cleaner grid (15 Dec 2026, owner): upstairs, the Bedroom 2 / bath / walk-in wall moves 6 in south from y 15.5 onto the master / den wall line (y 15), so it stands on the ground-floor wall instead of a beam beside it (Bedroom 2 is 12 ft deep, the bath and walk-in 10 ft); the column C10 and beam FB9 move 2 in south onto the theatre's north wall line (y 12.33), the kitchen-dining opening W44 narrowing 3 in to 6'-3\". The grid is now x 12, 20.5, 28, 34.5, 42, 49, 53, 61 by y 3, 12.33, 15, 25.",
    "Columns tidied (15 Dec 2026, owner): C13 and C16 move to x 20.5, under the upstairs Bath 2 / walk-in wall, so its beam spans column to column (the den's north window W04 slides 3'-2\" east to clear C16, still 6 ft; C13 stands in the back of the den's TV niche); the column at the pooja wall and its terrace post go, the terrace roof's north edge beam spanning 12 ft. 24 columns, two of them only to the ground-floor roof; the two on the x 28 wall stay where the four doors leave room (the master's door stays 3 ft wide).",
    "Theatre to the road side, east balcony dropped (15 Dec 2026, owner, after the column layout S-101): the theatre + work room runs the full width to x 61 (about 19 x 9'-4\", 177 sq ft, was 13 ft) so its east wall stands on corner columns C7 and C11 instead of a beam end cantilevering 2 ft from the kitchen-dining wall; the 6 ft east balcony goes, and the kitchen lean-to now meets the theatre wall (a simpler apron flashing than the 3 ft kerb wall). The theatre gets a 5 ft east window W60 over the kitchen roof and a hobby table under it (the work end); the upstairs laundry (washer, sink, drying rails, the AC outdoor unit) moves to the covered terrace's south-east corner against the theatre's north wall, behind the road-side jali; the terrace's south-east steel post goes (C11 carries that corner) and its north-west post moves to x 57 over the pooja wall, clear of the living window.",
    "Deeper verandah, hipped roof (15 Dec 2026, owner, after a photo of a Kerala house): the poomukham comes 2 ft forward to 10 ft deep (61-71), about 125 sq ft (12 ft was tried and felt too big), with the pillars, steps, cheek walls, charupadi, foot-wash tap, tulsi thara and forecourt moving 2 ft east with it; inside, the parents' chairs and table sit centred on the south half, the swing in the middle of the north half, and the two hanging brass lamps move to the front edge, one in each bay beside the steps, hung from the front beam; the front gable gives way to a plain low hipped poomukham roof sloping east, north and south (a jali gablet with the kalasham was tried at the top of its east hip and dropped, to match the photo); the kitchen front gets a single-slope roof falling to the road from the house, at 25 degrees, its north edge meeting the poomukham roof in a diagonal valley, and a 3 ft solid kerb wall on the upstairs balcony edge above it takes the flashing. The long, low line of tiles across the ground-floor front and the upper floor set back behind it is the look of the photo; the plot is only about 29 ft wide here, so the hip end, not a long side, faces the road (a long side would need a valley gutter against the house wall). A teak slat screen over the kitchen's road-facing wall was tried and dropped: the plain brick with its window and tile hood looks better. Not taken from the photo: the roof garden and flat concrete roof, bare concrete, built-in benches all round.",
    "Touches from a rendering (14 Dec 2026, owner, after an AI rendering of the front): (1) the front gable gets a scalloped fretwork valance under its barge boards with brass buds, and a carved jali frieze between the verandah pillars under the front beam; (2) the upstairs columns turned in teak round the steel posts, like the verandah pillars below; (3) turned teak balusters on the upstairs railing (clear gaps under 100 mm); (4) exposed teak rafter ends under the main roof's eaves, every 2 ft; (5) brick cheek walls with black granite tops beside the entrance steps, for a lamp or an urli (the foot-wash tap moves a little north); (6) brass lanterns either side of the main door and two hanging brass lamps on chains in the verandah. Not taken from the rendering: a gable end on the main roof (the hip resists cyclone wind better), built-in benches on both sides of the verandah (the parents' easy chairs stay), a large kitchen window on the road side, the tulsi beside the steps.",
    "Appearance review (14 Dec 2026, owner, after an outside review of the 3D model): (1) the upstairs posts, edge beam and railing in the same dark teak as the verandah pillars, so the two floors read as one house; (2) a full-height teak jali on the road railing's south 5 ft, in front of the balcony washer and drying rails; (3) the gas cylinder cage and the garden rinse shower moved off the road-facing kitchen wall to the south boundary at the kitchen garden; (4) small clay-tile hoods on teak brackets over the windows instead of white concrete sunshades; (5) the entrance steps flare out (3'-7\" between the pillars, then 5 ft, then a 6 ft bottom step) and the brick pillar bases get thick stone tops. Not taken: moving the middle upstairs post (it carries the roof), a bench-railing upstairs, reshaping the kitchen roof, removing the verandah chairs.",
    "Outside review fixes (14 Dec 2026, owner, after a second outside review of the sheets): (1) the main roof's eaves cut to 1'-6\" from the wall centreline, so on the north side, where the plot is only 27 ft wide, the eave and its gutter stay inside the boundary (the front roofs keep 2 ft); (2) the pooja's carved shutters become bi-fold, opening inward and folding flat against the side walls, so about 2 ft stays clear in front of the altar and the lamp; (3) the den door widened to 2'-8\", the guest bath to 2'-6\" and the powder room to 2'-6\", for a walker and furniture; (4) the kitchen chimney duct goes up through the kitchen wing roof, not out of the road-facing east wall; (5) the terrace's steel posts and edge beam cased in teak, the posts on stone bases with stepped teak capitals; (6) roof notes: a sealed bulkhead between the attic and the open terrace roof against cyclone uplift, rain baffles behind the gablet jalis, an 18 in stainless-steel valley gutter with an overflow; (7) the two coconut palms moved 15 ft or more from the tiled roofs; (8) the TV bay renamed the reading nook, and the apron note matched to the 2 ft side passages. Not taken: raising the first floor (the rooms already have 9'-4\" under the slab), a longer stair, moving the septic tank; the cramped wash deck, a car turning space and the budget stay open.",
    "Parents first (14 Dec 2026, owner, after a designer review of the sheets): (1) a kitchen window looking east to the forecourt and the car-porch path; (2) an easier entry: the verandah raised to 2 in below the house (3 even risers), a 2 in bevelled threshold at the main door, the genkan level with the living (a flush teak strip marks the shoe-off line), and handrails on both sides of the three front steps; (3) grab bars, a fold-down shower seat and hand showers in the master and guest baths, a grab bar in the powder room, hardwood blocking in every bathroom wall; (4) the master's south windows 3 ft wide and a high jali vent on the west wall over a lower wardrobe (no lofts); (5) the verandah 8 ft deep (pillars, steps and the front gable 2 ft east) with two cane easy chairs; (6) the car porch's south 4 ft gets a solid roof, where you get out of the car. Tried and dropped the same day: a ramp (not how a home is entered) and a utility with a drying bay east of the kitchen (it crowded the entrance and the vastu consultant would likely object to building out in the east); the south wash deck and the back laundry stay. The side setbacks stay an open issue for the architect.",
    "Landing nook dropped (14 Dec 2026, owner): the teak bay seat at the half landing goes; the stair window is a teak jali window again (glazed shutters behind, a deep sill for a plant and a lamp), the jali its own guard, and the landing stays its full 3'-6\" clear.",
    "House 2 ft longer to the west (14 Dec 2026, owner): the west wall moves from x 14 to x 12 on both floors (one wall, one roof line; no low roof over a ground-floor bump). The master grows to 16 x 12 ft and its wardrobe moves from the north side to a 10 ft full-height run along the west wall, freeing a 2 ft strip of floor; the west window W01 goes (two south windows remain, and no afternoon sun on the room). The den grows to 16 x 10 ft with the guests' wardrobe on its west wall; upstairs, Bedroom 2, its bath and the walk-in gain 2 ft. The house is 55 x 22 ft, about 90 sq ft more built-up area. The back garden shrinks from 8 to 6 ft: the engawa deck, pergola, laundry platform and steps move with the wall, and the rotary airer becomes a pulley line along the pergola worked from the laundry platform. Rear setback 6 ft to be confirmed under the AP rules.",
    "TV to the north wall (14 Dec 2026, owner): with the TV on the west wall the sofa sat with its back to the genkan and the main door, so the parents could not see who came in and guests met the back of the sofa. The TV hangs at the west end of the north wall under a clerestory, and the 6 ft north window moves east toward the pooja (the two swap places), with the diwan under it facing the room. The sofa sits in the west half facing north, its back to the dining and the door to its right, with one armchair beside its east end; the east half of the living, between the genkan step and the sofa group, stays open floor so the entrance is not blocked (a first try with the TV in the middle of the north wall put the sofa in the way of the entrance). The old TV bay becomes a reading and music nook with a floor-to-ceiling bookshelf; the lamp niche stays.",
    "Japanese genkan (14 Dec 2026, owner): walls close on both sides just inside the main door (the pooja wall on the right, the kitchen wall and shoe bench on the left). The genkan becomes a proper doma: darker stone 5 in below the house floor, the step up along the kitchen-wall-to-pooja line edged by a solid teak agari-kamachi you sit on to take shoes off, lit underneath. The shoe bench and its loft go; a low 2'-6\" louvred shoe cabinet runs along the kitchen wall, so the left side is open above waist height; a teak grab post with a brass ring at the step's north end steadies the parents. The step stays straight (not diagonal) and east of the kitchen's sliding door, so it never crosses the way to the kitchen.",
    "Kitchen grows north (14 Dec 2026, owner): west of x 61 the kitchen's north wall moves 1'-6\" north to y 14, under the upstairs east balcony's edge, so the kitchen is 11 ft deep at its west end (about 12 sq ft more); east of x 61 it stays at y 12.5 (the poomukham and its pillars stay centred on the main door). The fridge and the tall pantry move into the deeper part, the counter return grows to 4 ft; the kitchen side of the dining opening stays clear as the way between the two kitchen doors (a prep table and chair tried there blocked it). The genkan shortens to 4 x 7 ft (shoe bench 2'-5\", window W46 moved north with it); the living loses a 4 x 1'-6\" corner by the kitchen door.",
    "Kitchen opened up (14 Dec 2026, owner): the kitchen felt smaller after the garden door took part of its south wall and the window narrowed to 4'-2\" (the terrace post at x 61 stops it growing east). The serving hatch to the dining widens from 4'-2\" to 6'-6\" at counter height with glazed sliding shutters to the lintel, so the kitchen takes light from the dining's south windows and sees through to the living (shutters closed while frying), with a full-width granite ledge on the dining side; the garden door D57 opens outward on security hinges and folds flat against the outside wall, so no leaf swings inside the kitchen.",
    "Wet area out, dining in (14 Dec 2026, owner; the house is mainly for the elderly parents): mother washes heavy vessels sitting down, and the stair is hard for laundry. The wet area between the kitchen and the dining goes. Vessels are washed sitting on a granite wash deck in the south walkway, through a new kitchen garden door (D57) and one 6 in step down, under the chaipu, with a low tap, a stool, a grab bar and a gully to the grease trap; the kitchen counter, window and sink shift east to make room for the door. Laundry moves to a raised platform at the north end of the den's engawa (the washer in a teak-louvred cabinet, a tap and washing stone, under the west chaipu), on one level from the den's garden door, with the clothes line 3 steps down beside it in the afternoon sun. The dining takes the old wet area: 11 x 9'-6\" with the alcove, a 6 x 3 ft table and six chairs with backs (the backless stools and bench go: easier for the elders), the hand-wash basin on the south wall and a new 4 ft south window. The inverter moves to a ventilated cabinet in the dining's west wall.",
    "Soul of the house (23 Nov 2026, owner, after a look at Japanese, Nordic and Kerala ideas): a window seat (hyggekrog) under the upstairs north window; a tokonoma niche with a brass uruli of flowers where you step in from the genkan; a kolam stone at the main door and a stone pedestal for the nilavilakku lit at dusk; layered warm light (switched lamp sockets on the door switch, dimmable ceiling lights, low stair lights); a teak engawa deck replaces the stone sit-out outside the den; copper rain chains into pebble basins at the poomukham corners; a few clear glass Mangalore tiles in the roof over the stair well (moving patches of sun, as a nadumuttam gives, without its heat); a deep teak sill at the landing window to frame the garden (a seat there was dropped: the landing must stay 3'-6\" clear and a seat invites climbing); a pocket garden (tsuboniwa) seen from the dining alcove; a garden rinse shower on the kitchen's east wall; jasmine on the poomukham and terrace and a parijat in the forecourt; a low daybed facing east on the terrace for sunrise and moonrise.",
    "Bathrooms re-planned round the door (23 Nov 2026, owner, after a look at bathroom sightline guidance: the vanity faces the door, the WC never in line with it, a mirror never reflecting the WC; vastu: mirrors on north or east walls, WC seats facing north or south): every basin and mirror now sits straight opposite its door. Master bath: basin to the east wall, the WC stays beside it on the same wall, the geyser to the north wall. Guest bath: basin to the east wall, WC to the north-west corner facing south. Powder room: basin to the north wall, the window moved beside it, the WC behind the door leaf. Bath 2: the basin counter to the west wall, the WC stays on that wall a little north (the 4 in sunk slab keeps the soil pipe on the outer wall). Upper toilet: basin on the north wall, shower to the north-west corner under the moved window behind an east glass screen, WC on the south wall facing north behind the door leaf, its soil pipe down inside the wall; no plumbing now on the bookshelf wall. Bath 2's mirror is on the west wall (its door is on the east); some vastu sources also dislike a mirror facing the door, to confirm with the vastu consultant.",
    "Dining stools (23 Nov 2026, owner, instead of a table folding to the wall: that saves floor only while folded, is folded three times a day, is weaker under hot vessels and loses the festival extension): the two north chairs become backless teak stools that slide fully under the table, so between meals the bench, table and stools stay inside the dining and nothing stands in the living.",
    "Upstairs living becomes a reading room (23 Nov 2026, owner): the TV upstairs goes (the theatre next door and the living below both have screens); its west wall takes a floor-to-ceiling teak bookshelf 6'-2\" long with closed cupboards at the base and lit open shelves above, its back held off the upper toilet's wet wall; the sofa now faces the books, the armchair under the north window is the reading chair.",
    "Hotel-style suite (22 Nov 2026, owner): Bedroom 2's bath is now reached through the walk-in (bedroom, then dressing, then bath, so you bathe, dress and come out ready); the bedroom-to-bath door goes and that wall is solid; a 2'-4\" bath door in the walk-in's west wall at its south end, opening into the bath, with a drop seal and no louvre; the west hanging run is shortened to 4'-4\" to clear the path; a full-length mirror on the walk-in's south wall; the bath fan on a run-on timer and the walk-in fan on a humidistat keep steam off the clothes; a motion footlight and 2-way switching for night use; bath switches on the walk-in side. Guests use the upper toilet off the lobby.",
    "Review fixes, group 3 (22 Nov 2026, owner): the slim display unit at the stair hall goes (the hall mouth is about 5'-6\" again) and a lockable pair of teak jali doors at x 34.5 closes the bedroom wing (master, den) off from the stair hall, the powder room and guests; living sofa 3 ft west (TV about 9 ft, 6'-6\" clear before the pooja), armchairs south of the table, a 5 ft diwan under the north window (10 seats with mats); kitchen: the pantry moves west of the fridge and a counter return takes its place (landing beside the hob, mixer and grinder sockets), the wet-area door hinged, the kitchen door in reeded glass sliding on the living face, two dining chairs on the open north side; master: bath door 2'-9\" opening outward on lift-off hinges, bedroom door 3 ft, a walk-in shower across the south end, wardrobe 8'-4\" so the AC fits, bed-head windows narrowed clear of the bedside shelves with frosted lower panels, a night footlight and a call bell; den: a guests' hanging wardrobe, a 43 in TV for its niche, AC north of the garden door; guest bath and upper toilet showers re-glazed so the WCs stay dry, the upper toilet's mixer off the TV wall; the terrace swing 1'-7\" off the parapet; the upstairs TV 65 in with a curtain track along the glass; 1 in steps at the terrace sliders, the wet area level, the genkan 1 in above the verandah with a weather bar, a guest-shoe cabinet, the pooja vent raised over the mandapam, security grilles on the terrace doors, the kitchen planter grille and the walkway clothesline removed (a rotary airer in the back garden), the loft tank over the lobby near the ridge.",
    "Review fixes, groups 1 and 2 (22 Nov 2026, owner, after eleven room and whole-house reviews): (1) the theatre's north wall moves to y 12.33, onto a beam between columns at x 42 (the stair-well corner) and x 55 (over the kitchen wall), so no upstairs wall stands on the open living; the theatre is 13 x 9'-4\" and the strip in front of it joins the stair head; (2) railings and jali parapets go to 4 ft with 100 mm gaps, the balcony bench becomes a loose seat 2 ft off the rail and the terrace planters a 6 in trough; (3) stair: handrails both sides, contrasting anti-slip nosings, toughened glass and a guard bar at the landing window, the stair door with a thumb-turn upstairs and a glazed sash, and the open stair-well rail replaced by a full-height jali with closable glazing (W58) so the upstairs AC stays upstairs; 16 risers of 7.5 in are kept (17 would push the bottom step into the hall); (4) fire: the lithium inverter leaves the under-stair cupboard for the wet area, interlinked smoke alarms in the stair hall, upstairs living and lobby, a heat alarm in the kitchen, and Bedroom 2's east planter grille hinged as an escape window; (5) every geyser and the Bath 2 socket moved out of the shower zones, on RCDs; (6) an LPG cylinder cage outside the kitchen's east wall with a fixed line; (7) drains: the laundry downpipe moves off the kitchen window to the wall between the windows, the terrace floor outlet goes to the grey line (only roof gutters feed the sump), Bath 2's drops share one boxed duct clear of the den door, with an inspection chamber; (8) the slab under Bath 2 sinks 4 in, not 9, waterproofed with a temporary outlet in stage 1. Comfort: living AC point and switches, dining and kitchen fans, a kitchen exhaust fan, a ridge vent over the stair, the walk-in's hanging runs ventilated and off the wet walls with a bigger high jali and an extract fan (the ottoman goes; drawers run the full north wall), the upper toilet's wall made a proper 7 in wet wall, the washer in a closed cabinet with a monsoon blind and an IP55 socket, a second washer point in the wet area, and a louvre on Bedroom 2's west window.",
    "Bath beside the walk-in, store by the stair (22 Nov 2026, owner, after a look at walk-in design guidance: 24 in hanging depth, about 3 ft of aisle, a U needs 7 ft of width, a clear floor to dress, no sun on clothes, air against damp): Bath 2 moves to the north-west corner (6'-6\" x 9'-6\": WC on the west wall with its soil pipe straight down the outside of the wall into the existing soil line, a shower across the north end under a frosted window, a basin counter on the east wall); the walk-in sits beside it (7'-6\" x 9'-6\", a U: 2 ft hanging runs on both side walls, a chest of drawers under a high window, a 3 x 6 ft dressing floor with an ottoman, a mirror on the door, a louvred door top); both open from Bedroom 2 by their own doors, so steam never reaches the clothes. The old Bath 2 by the stair becomes the store (6'-6\" x 8'-6\"), entered from the lobby on your left at the top of the stair. Trade-off: the bath now sits over the den (dry) on a 9 in sunk, waterproofed and flood-tested slab rather than over a bath; the north-west suits a toilet for vastu.",
    "Walk-in and Bath 2 made usable (22 Nov 2026, owner): the walk-in becomes a galley 7'-6\" x 9'-6\" (its wall to the store moves 6 in east) with 2 ft deep full-height wardrobes on both long walls (about 16 ft of hanging), a clear aisle, its door centred on the aisle from the bedroom and a dressing table under a new north window at the end (the west window goes). Bath 2 lengthens 1 ft north to 6'-6\" x 8'-6\" (its new wall stands on the master bath wall below): a walk-in shower across the whole south end behind a glass screen open at the west, the WC kept on the east wall over the master WC, a 3'-5\" basin counter on the north wall; the lobby shortens to 6'-6\" and the bedroom door moves 1 ft north. The theatre's games cupboard is removed.",
    "Bigger terrace, shorter theatre (22 Nov 2026, owner): the theatre + work room shortens to 13 x 11 (x 42-55); the freed 6 x 11 ft strip along the road side becomes an east balcony that wraps round into the covered terrace (about 200 sq ft of terrace in all, from 132). The theatre opens onto it through a glazed sliding door in its new east wall (its north slider to the terrace goes, so one glazed door is all the theatre has to black out); its desks move under the south window. The laundry moves to the balcony's south end against the theatre's east wall, with its grey downpipe straight down the south wall to the south grey line; a bamboo chik on the railing screens it from the road. A teak bench along the road railing faces the morning sun. Trade-off accepted: the south-east corner is now open terrace (vastu prefers the north-east open; that stays open too).",
    "Upstairs refinements (22 Nov 2026, owner): (1) the washer and laundry sink get their own grey pipe and downpipe to the grey line, so no soapy water reaches the rain line that feeds the sump; (2) the drying rails move out of the view through the glazing behind the living sofa; (3) the theatre is soundproofed: a 9 in wall to the living and the terrace, its stair-side wall lined with 50 mm mineral wool and board, a solid-core door with seals; (4) the teak jali door at the top of the stair becomes a sliding leaf on a top track that parks in front of the stair-well railing, so nothing stands in the way when you arrive.",
    "First floor re-planned round an open arrival (22 Nov 2026, owner): the walls at the top of the stair come out, so from the top step you look straight into an open upstairs living (14'-6\" x 11' plus the stair-head strip) with the TV on the wall to your left and, through glazing behind the sofa, the covered terrace (12 x 11) in the north-east corner. A theatre + work room (19 x 11) takes the south-east, entered from the living with its own glazed door onto the terrace, so the living and the theatre share the terrace. Bedroom 2 stays in the south-west for vastu; the old fun room becomes its walk-in wardrobe (7 x 9'-6\") and a store room (7 x 9'-6\") opening from the lobby. Bath 2 and the upper toilet stay put over the ground-floor baths (one stack). The laundry room goes: the washer and a sink stand in a louvred cabinet in the terrace's south-east corner beside the drain and the drying rails. Rejected: moving the big bedroom to the south-east (vastu fire corner, its bed over the kitchen stove) and moving Bath 2 into the bedroom (a bathroom over a dry room below and new pipe drops).",
    "Teak jali door at the top of the stair (22 Nov 2026, owner): in place of the temporary grille gate, a lockable teak jali door with a fixed jali panel above it closes the stair at the stair head (x 34.5-38 on y 12.33) from stage 1. Until the first floor is built the house lives on the ground floor with the upstairs closed off but breathing: air rises from the house up the stair well and out through the jali onto the open deck. It stays afterwards as a feature door for AC zoning and child safety.",
    "Storage wall between the master and the den (22 Nov 2026, owner): with the pocket door gone, the wall between them becomes a storage wall for 6 ft (x 17.5-23.5): the master's wardrobe grows to 9 ft and stands back to back with the den's media wall (a 50 in TV in a niche between two full-height flush cupboards), a mineral-wool board between them for sound. The upstairs wall is no longer over a masonry wall here, which is fine in the RCC frame (it is light and the floor beam carries it).",
    "No connecting door between the master and the den (22 Nov 2026, owner): the pocket door is removed and the wall between them is solid; both rooms open only from the hall, so the den is a separate guest room with its own bath and the master gets a quieter, fully private wall.",
    "Cupboards into the walls and a slimmer display unit (22 Nov 2026, owner): upstairs, the wall between Bedroom 2 and the fun room becomes a storage wall for 5'-8\": Bedroom 2's 8 ft wardrobe and a full-height 1 ft cupboard in the fun room stand back to back in the wall line (a mineral-wool board between them), so neither sticks into its room as before and the fun room gains about 7 in. All four bathroom mirror cabinets are recessed 4 in into 9 in walls. Full wardrobes cannot go inside 6-9 in walls, and the ground-floor wall between the master and the den keeps its masonry for the pocket door and the den's TV. The display unit at the hall mouth slims from 2'-11\" x 1'-5\" to 2'-5\" x 10\", widening the way into the hall from 2'-7\" to 3'-1\"; the den's door stays screened from the main door (the master's door was always partly visible through the way in).",
    "First floor re-planned, option A (22 Nov 2026, owner): the south half of the covered terrace becomes an enclosed family lounge, 19 x 13 (sofa, armchairs, a teak oonjal, south and east windows, a jali to the stair), entered straight from the stair head; glazed sliding doors open from it onto the north half, which stays an open covered terrace in the north-east, 19 x 9 (vastu: the north-east open), with the diwan, chairs and drying rails. The box room becomes the laundry and store (the washer moves in from the terrace and sits over the powder room). Bedroom 2 (14 x 12, with its bath) and the fun room (14 x 10, theatre and work) stay as they are, and so does the upper toilet.",
    "Balcony dropped (22 Nov 2026, owner): after trying a west balcony (middle third, then 10 ft, then the full wall) it is removed for now because a west balcony sits badly with vastu and the north side is only 2 ft from the neighbour; the west wall, its windows, the chaipu and the pergola go back to how they were. The planter grilles, the fun room and the partition on y 15 stay. The first floor is to be re-planned next (a more spacious family living, one big bedroom, one work and theatre room).",
    "Full-length west balcony and a fun room (22 Nov 2026, owner): the balcony runs the whole first-floor west wall from the north-west corner to 3'-6\" short of the south-west corner (18'-6\" x 4'-6\"), shared by Bedroom 2 (glazed door and window) and the study, which becomes a fun room (a small theatre with a 65 in screen on the east wall and a sofa-cum-bed, a work desk under the north window, a games cupboard, its own glazed door to the balcony). The partition between them moves 1 ft north to y 15, so it stands on the ground-floor wall between the master and the den and Bedroom 2 becomes 14 x 12. The balcony roofs the den's garden sit-out and shades all the ground-floor west openings; the west chaipu now covers only the south-west corner and the pergola shrinks to that corner, creepers hanging from the balcony instead.",
    "Bigger balcony (22 Nov 2026, owner): Bedroom 2's balcony grows to 10 x 4'-6\" (y 6.5-16.5), reaching a little into the south-west third so that it shades the master's west window below; the master's west window widens to 4 ft and Bedroom 2's high west window becomes a 3 ft window onto the balcony; the west chaipu now runs only from the south-west corner to the balcony and from the balcony to the north-west corner.",
    "Planter grilles and a balcony (22 Nov 2026, owner): galvanised box grilles with planter trays outside the kitchen's south window (1 ft, herbs), Bedroom 2's two south windows (18 in) and the study's north window (15 in); not on the ground-floor bedroom or living windows (they would block the 2-3 ft side passages) or the baths, stair and vents. A private balcony for Bedroom 2, 6 x 3'-6\", on the west wall in its middle third (y 10.5-16.5) so the south-west corner stays solid for vastu: a glazed teak door from the bedroom, steel railing with a teak cap, the main roof's eave over most of it, overlooking the back garden; the west chaipu stops under it; the wardrobe shortens to 7 ft and moves 2 ft east.",
    "Permaculture food system on the front land (3 Nov 2026, owner): zone 1 is a kitchen garden south of the forecourt (a herb spiral and daily greens under the coconut palms) with a banana circle fed by the kitchen's grey water; zone 2 is fruit guilds south of the car porch (guava, sapota, lemon, pomegranate, custard apple, drumstick, each with pigeon pea, vegetables, ground cover and turmeric under it) round the compost pits and a worm bin, and the four raised beds, now mulched, on drip and under a shade net in April-May; vegetable creepers on the car porch pergola; a gliricidia and pigeon-pea living fence along the south boundary; the drip lines run from the sump, which already takes the roof rain through a first-flush filter (rainwater spares the greens the hard, high-fluoride bore water). About 800-900 sq ft of growing space and ten fruit trees; roughly Rs 40,000-70,000 to set up.",
    "No light well (3 Nov 2026, owner): the dining now has daylight from the wash alcove's south window and the stair jali, so the 5 x 4'-6\" light well over the dining table is dropped; the terrace floor is one unbroken waterproofed slab and the dining a flat 9'-5\" ceiling.",
    "Screen at the hall mouth (3 Nov 2026, owner): a tall teak display unit (2'-11\" x 1'-5\", 7 ft high) stands beside the TV bay at the hall mouth, open niches to the living and a closed back to the hall, so someone coming in at the main door does not look straight down the hall at the bedroom doors; a 2'-7\" way into the hall (a door's width) stays beside it.",
    "TV bay with a floating console (3 Nov 2026, owner: the TV is the most important thing in the living): the storage wall goes; the west side of the living becomes a 7 ft wide, 2'-6\" deep TV bay on the powder room and guest bath line (y 18 to 25), its back wall a plain matt mid-tone (no slats or pattern around the screen) with a dim bias light behind the TV, a 5 ft wall-hung console at 1'-3\" and a 65 in TV centred on the sofa about 10'-9\" away; the slim lamp niche stays at the end of the entry axis. The 2 ft of wall that ran past the powder room into the hall goes, so the hall opens to the living for 5'-8\" (y 12.33 to 18).",
    "Open hall (3 Nov 2026, owner): the lobby in front of the bedrooms and its wing door go; the lobby and the stair hall become one open hall, 14 ft from the den and master doors to the stair foot, with the powder room door off it. The master and the den keep their own doors.",
    "Shorter powder room, no lobby cupboard (3 Nov 2026, owner): the powder room is cut to 5 x 7 ft with its south wall on the guest bath's line (y 18), so the two rooms read as one row; the freed 5 x 2 ft joins the stair hall in front of the powder door. The coat, shoe and linen cupboard in the lobby goes, so the lobby is an open 6'-6\" square.",
    "Teak storage wall instead of the walk-in store (3 Nov 2026, owner): a 3'-9\" wide store with a 2 ft aisle was hard to use. The powder room widens to 5 x 9 ft (about 4'-6\" clear); the rest of the strip becomes a 9 ft teak storage wall 2 ft deep opening straight into the living: full-height cupboards in the south bay with the lamp niche set into their face on the entry axis, and a 4'-8\" TV alcove in the north bay with drawers below, cupboards above and the media wiring behind a lift-off panel. The lobby, the den's own bath and the bedroom-wing door stay. Grain bins go in the low store under the half landing.",
    "Stair to the south (3 Nov 2026, owner, for vastu: the stair is preferred in the south, west or south-west): the stair moves from the north side of the middle band to the middle of the south side (x 34.5-42 x 3-12.33), still rising clockwise, up the east flight going south to a half landing on the south wall and up the west flight going north. The stair hall in front of it (y 12.33-16) stays open to the living and keeps the bedroom-wing door. The powder room (3'-9\" x 9 ft) and the store (3'-9\" x 9 ft, sliding door, 2 ft aisle) move north of the hall. The master bath narrows to 6'-6\" x 8'-6\" (no dry zone or tall cupboard). Upstairs, Bedroom 2's bath moves over the master bath (every fitting stacked), the wardrobe alcove goes (an 8 ft wardrobe on the bedroom's north wall and a dresser on its east wall instead), the landing and toilet lobby become one landing west of the stair head, and the old stair well becomes a box room facing north. The stair jali now looks into the dining; the living's west wall is solid (TV, lamp niche). The stair-chimney clerestory is on the south wall under the main eave; section B now cuts the stair at y 9.5. The master bedroom, den, kitchen, living and terrace are unchanged.",
    "Vastu: the way for cars on the right (north) as you face the house from the road (3 Nov 2026). The gate moves to the north-east of the road front and a 10 ft drive hugs the slanted north boundary to a car porch beside the forecourt (x 91-109); a stone path under the neem joins it to the forecourt. The shops move to the road front south of the gate (the south-east), the workshop and the shared toilet to the south side with the workshop verandah facing the drive, the vegetable beds to the sunny south side with a fruit-tree row along the drive, the soak pit to the south side, and the sump, borewell and recharge pit beside the drive in the north-east. The septic tank stays in the plot's north-west quadrant.",
    "No separate wall round the shops (3 Nov 2026): the shops make the road frontage north of the gate, with a short wall north of them; their rear doors open to the yard they share with the workshop. One toilet cabin, shared by the workshop and the shops, stands in that yard (x 153-157.5) with its door to the drive, draining by a sealed pipe to the main septic tank. The back passage and the dividing wall are gone.",
    "Workshop and shops on a tight budget and demountable (3 Nov 2026): a bolted galvanised steel frame on anchor-bolt pad footings, precast RCC post-and-panel walls (the same system as the compound wall, so panels lift out and can be reused or moved), insulated metal sandwich roofs on steel purlins, PCC or paver floors, rolling shutters bolted to the frame, and a ready-made toilet cabin shared by the workshop and the shops. No brick, plaster or RCC slab, so nothing is wasted if they move or come down.",
    "Rental shops drawn (3 Nov 2026): two shops of 12 x 14'-6\" on the road front north of the gate, facing the road directly under a canopy, with rolling shutters, signboards and a tiled roof; a 4 ft back passage with a shared toilet. The house land's wall now runs behind them (gate post west to x 156, then north to the boundary) instead of along the road. The sump, borewell and recharge pit shift west behind the shops; six fruit trees on the north boundary and a neem shading the forecourt and car porch.",
    "Road frontage reserved for two small rental shops (3 Nov 2026): x 158-176 north of the gate, two shops of about 12 x 16 ft facing the east road, built later. To make room the workshop moves west to x 136-152 (about 70 ft from the house), the compost to 130-133, the sump, borewell and recharge pit to the north side behind the shops, and the vegetable garden to five beds (x 100-128).",
    "The whole plot planned (3 Nov 2026): 170 ft deep from the back boundary to the east road, 27 ft wide at the back, 30 ft half-way and 40 ft at the road (south side straight, north side slanting). 8 ft kept behind the house as a back garden. The 109 ft of front land: a stone forecourt with the tulsi thara; a car porch under a creeper pergola at the end of a 10 ft drive along the south boundary; the septic tank and soak pit in the plot's north-west quadrant beside the forecourt; a vegetable garden of eight raised beds with fruit trees on the north; compost pits; a 16 x 12 ft carpentry workshop with a covered verandah by the road gate (noise and deliveries away from the house); the sump, borewell and recharge pit in the north-east; a 12 ft sliding gate with a wicket; a compound wall right round, brick or stone on the road face. The old front gate, the scooter gate and the 64 ft trial-plot line are gone.",
    "Common bath becomes a powder room (2 Nov 2026, owner): three full baths on the ground floor are more than needed; anyone who needs a bath uses the guest room's bath, where they change anyway. The powder room (36-42 x 7.4-11.5) keeps the WC and basin, with a pocket door from the stair hall; its south end becomes a store (36-42 x 3-7.4) for grain and festival vessels, entered from the dining wash alcove, with the jali vent W03 and Bath 2's shower drain in its 8 ft ceiling. The alcove's hand-wash basin moves to its east wall.",
    "Dining wash alcove (2 Nov 2026, Noah's version 1N of the owner's idea): the utility shortened to 46-53 x 3-7.5; its west end 42-46 opens to the dining as a wash-and-water alcove with a hand-wash basin (back to back with the common bath basin, no new stack), the RO and crockery counter and the south window W11, which gives the dining daylight. The washing machine moves to the terrace laundry corner against Bath 2's wall, its supply, socket and trap cast in stage 1 (fallback: a front-loader under the utility counter). The dining's west-end chair is dropped to keep the way into the alcove clear (4 daily, 8 at festivals with the table extended west). Also fixed: three walls round the common bath had dropped out of the model in the M2b edit and are restored; the shower glass in the common bath and Bath 2 shortened for a 2'-2\" entry.",
    "Master dressing merged into the master bath (2 Nov 2026): one 8 x 8.5 ft bath entered from the bedroom, a dry zone at the north end (basin with a mirror cabinet on the north wall, clear of the door swing; tall linen and dressing cupboard) and the wet zone to the south (WC on the x 36 stack, shower under the frosted window).",
    "No master vestibule (2 Nov 2026): at about 2'-6\" deep it was too small to work as a suite vestibule. The master bedroom grows north to y 15 (14 x 12 ft, the largest bedroom, as vastu prefers for the south-west) and the den becomes 14 x 10 ft; y 15 rather than 15.5 so the den keeps a 2'-3\" door from the lobby. The master is entered straight from the lobby; the old vestibule is an open dressing bay leading to the bath; the connecting door becomes a pocket door; the dressing table moves to the bedroom's east wall. The ground wall at y 15 no longer sits under the upstairs wall at y 14 (a light partition on the slab: engineer to confirm).",
    "Noah review, small items (2 Nov 2026): the master vestibule deepened to 2'-6\" clear (bath wall on y 8.75) so its pocket door fits; the south-stack WCs set at y 7.2-8.4 (15 in from the shower glass, clear of the door jambs); door jambs moved at least 3 in off wall corners (D02, D07, D11, D33, D39, D42); south windows reduced to two families (2'-7\" room windows at a 3 ft sill, 2 ft bath and vent windows at 5 ft; the 6 ft kitchen window the one exception) and the west wall set on two axes symmetric about the hip apex (y 8.5: W01 under W36; y 19.5: the den's garden door under W41; W13 dropped), the ACs moved to solid wall beside them; the living's stair wall made one composed teak wall (jali, lamp niche and TV in one frame); under the stair a bench nook behind the jali and drawers under flight 1; the service door gets a landing and steps 1'-3\" deep along the wall so the walkway stays clear; the compound wall's road face in exposed brick or local stone.",
    "Noah review, remaining items (2 Nov 2026): a teak door with a jali panel closes the bedroom wing off the stair hall (D44); Kerala gablets with jali at both ends of the main hip let the hot roof air out; low chaipu roofs on the south and west walls (eaves +11'-1\", level with the front roofs) protect the ground-floor walls and windows, so those windows lose their hoods and the ground-floor north windows gain them; the kitchen east window becomes a high ventilator so the hob sits at y 8.6 with about 2 ft of landing each side, plus a high jali vent over the south window; the kitchen front is exposed local brick wrapped round the corner; the gable face is teak boarding with one 4 ft jali over the door; a jali screen closes the poomukham's north side; a 4 ft scooter gate by the two-wheeler bay; the back land becomes a garden court with the septic tank moved to its north-west corner (vastu) and a garden door from the den to a stone sit-out under the pergola. Laundry upstairs and closing the terrace's road side are left for the owner.",
    "Master option M2b chosen (2 Nov 2026): the west bay re-split on the y 14 line under the upstairs wall. Master bedroom 14 x 11 in the true south-west (bed head south between two windows stacked under Bedroom 2's) with its own vestibule and a new 8 x 6 bath on the south stack, back to back with the common bath; the north-west becomes a guest room / den with the old master bath as its guest bath, and a connecting door to the master, so it is the parents' sitting room most days and a guest suite when shut. The small room goes; one more bath (about Rs 1.2-1.8 lakh). The lobby cupboard shortened to 3'-4\" so the den door is clear.",
    "Seven-aspect review in the manner of Noah Daniel (2 Nov 2026, 01_Brief/Noah_Review_v2), suggested package applied with master option M1: common bath and Bedroom 2 bath re-planned in three bands (shower across the south end, WC mid-wall with 3'-6\" clear, basin opposite; doors open inward); terrace posts moved onto wall corners (x 53 / 61, y 3 / 12.5 / 25) with W07 moved clear; stair mirrored to rise clockwise; master zones swapped (bed in the true south-west under W14, 8 ft wardrobe on the y 14 line, TV / day bed zone in the north-west) and all AC units moved onto solid wall; poomukham north-edge pillars dropped so the swing clears; pooja moved to the living's north-east corner with a genkan shoe-off foyer (one step down) inside a 4 ft main door; entry axis set on y 18.75; dining nook folded into a linear utility and a 5 x 4'-6\" light well cut over the dining table; cross wall on y 11.5 on both floors; Bedroom 2 alcove made a vestibule with a linear closet and a pocket door to the bedroom; study re-furnished (one desk under the north window, library wall); terrace zoned (laundry SW, lounge NW, festival floor, planted east edge), terrace door 3'-6\"; stair-well chimney (clerestory W45, taller jali W10), living clerestory W47, genkan window W46, vents above doors; kitchen with a full-height corner unit and the fridge and pantry grouped at the north end. M2 (master suite with its own bath, NW guest room / den, no small room) was built as a separate study for comparison.",
    "Design review in the manner of Noah Daniel (2 Nov 2026, 01_Brief/Noah_Review_Duplex.md), all seven points applied: (1) upper toilet flipped: its door moved to the east end of the toilet lobby and opens inward, the basin moved to where the door was, so the WC is never the first view; (2) the front gable now spans the poomukham only and is centred on the main door, with a lower hipped wing (ridge about 2 ft lower) over the kitchen front and a valley gutter between them; (3) a prep sink under the kitchen window and a tall pantry beside the fridge, the SE counter corner a blind corner; (4) dining chairs moved to the table ends so no chair backs sit in the living path, the coffee table brought to 1'-6\" from the sofa and two armchairs added; (5) upper and lower windows stacked on the west and south walls (W36 over W01, W41 over W13, W02 under W35) and the Bedroom 2 wardrobe centred on the bed; (6) the terrace's north and south sides closed with teak jali parapets, the drying rails already on the south side away from the lounge; (7) a lit teak lamp shelf on the wall you face at the top of the stair.",
    "Duplex option (branch feature/duplex): the house is planned on the front 64 ft of the plot (the back 11 ft stays spare land) as a 53 ft x 22 ft two-level house, 1,166 sq ft on the ground floor and about 525 sq ft enclosed on the first floor plus a 19 x 22 ft covered terrace.",
    "House lengthened from 44 to 50 ft (after review: rooms felt small): 2 ft to the bedrooms (both now 14 ft wide), 3 ft to the bath strip (master, common and upper baths about 6 x 6'-5\" clear, dressing 6 ft wide, passage to the small bedroom 5'-6\"), 1 ft to the dining, living and wet area. Front yard unchanged at 8 ft; the trial plot grows from 55 to 61 ft.",
    "Then to 53 ft (rooms still felt tight on depth): the back half re-split so the master is 11'-6\" deep and the small bedroom 10'-6\" (about 13'-4\" x 10'-11\" and 13'-5\" x 9'-11\" clear); 2 ft added through the kitchen (about 13'-7\" x 9'-1\" clear, the living to 19 ft, the terrace to 19 ft); 1 ft added to the bath strip so all three baths are about 6'-5\" x 6'-4\" clear and the dressing 6'-6\". Trial plot now 64 ft, spare land 11 ft."
    "No double height (changed after review): a slab covers the whole two-storey block, so the living, dining, kitchen, pooja, store and wet area all have flat ceilings at about 9'-5\" and no dead space above the kitchen. Over the front half the first floor is a covered terrace, opening off the landing, with railings on three sides.",
    "Ground floor: master bedroom across the west bay (sleeping zone north-west next to its bath, sitting zone south-west), a small single-bed room off the lobby, the common bath beside the stair hall, dining by the kitchen hatch, living, kitchen and a dog-leg stair seen from the living through a timber jali. First floor: Bedroom 2 in the south-west with a wardrobe alcove and its bath, a closable study in the north-west, a toilet off the landing, a toilet off the landing, and the covered terrace.",
    "Roof: one hipped clay-tile roof over the two-storey block, carried on walls over the back rooms and on a light galvanised steel frame (posts and trusses) over the terrace, and a wide front gable (mukhappu) over the single-storey poomukham and kitchen front, so the house reads as a two-tier Kerala roof.",
    "No ridge ventilator (removed after review): with the terrace open on three sides, hot air under the main roof escapes at its open edges; the attic over the first-floor rooms is vented by meshed ridge and soffit vents.",
    "Review (2 Nov 2026): the store is folded into the dining as a nook with a 3 ft south window, so the dining has its own daylight (provisions go to the under-stair cupboard and a kitchen loft); a 3 ft window lights the end of the upper passage; a high south window above the ground master's bed head gives morning light and cross-breeze; the common bath door opens inward so it never blocks the lobby; the dresser is shortened clear of the upper bath door.",
    "Review (2 Nov 2026, no wasted space): the passage beside the stair becomes the small bedroom's entry with a wardrobe and an attached Bath 2 (6'-6\" x 7 ft, north window), entered straight from the lobby; the kitchen opens to the dining over a granite serving hatch with glazed sliding shutters, with its entry moved to a sliding door from the living, so the dining strip takes a 4-seat table and the nook a crockery unit.",
    "Review (2 Nov 2026, two baths on the ground floor): the north-west bedroom becomes the ground master (14 x 12'-6\", its own entry with a wardrobe and an attached bath); the south-west room becomes the second bedroom (14 x 9'-6\") and uses the common bath; the old master bath becomes its walk-in wardrobe and study alcove with a south window, entered from the lobby. Vastu: the upstairs south-west suite stays the main master; toilets now sit in the north-west and south only.",
    "Review (2 Nov 2026, dining and doors): the common bath moves west into the old walk-in alcove, so the old bath and the nook become a real dining room (11 x 7 ft with a 4 ft south window, open to the lobby and the serving side) with a 5 x 3 ft table; the second bedroom gets its own door from the lobby (bedroom split at 10'-6\" / 11'-6\"); the master bath door moves to its west wall, straight from the bedroom (beds now head south in both ground bedrooms); upstairs the bath moves over the common bath (one soil stack) and the old dressing becomes a study off the landing with a south window.",
    "Kitchen walls restored (2 Nov 2026): the kitchen's west wall (wet-area door, serving hatch) and north wall (sliding door to the living, solid on the poomukham side) had dropped out of the duplex model. With them back, the south counter now stops 2'-2\" short of the west wall and the utility sink moves west, so the wet-area door is clear on both sides.",
    "Roof-first phasing in three stages (2 Nov 2026): stage 1 (about Rs 30-34 lakh) is the ground floor with basic finishes under the full two-storey structure, roof and covered terrace, with upstairs an open, gated deck; stage 2 (Rs 7-11 lakh) adds the upstairs outer walls and windows, kitchen cabinets, wardrobes, ceilings and final finishes; stage 3 (Rs 7-10 lakh) fits out the first floor. Structure, waterproofing, the roof and buried services are never deferred (sheet A-002).",
    "Bedroom and study split (2 Nov 2026, from a fresh review): one huge room made the bedroom do three jobs and left two home workers with one corner desk. The west block now splits into Bedroom 2 in the south-west (bed head south between two 3 ft windows, an 8 ft sliding wardrobe on the north wall, entered through a wardrobe alcove so the bed is out of sight, its bath over the common bath) and a closable 14 x 11 study in the north-west (two desks 9 ft apart, sofa-cum-bed for guests, even north light, coolest room by day). The bath over the master bath becomes a toilet off the landing for the study, the terrace and guests. The terrace stays 19 x 22. Beams under the new walls at y 11.5 and y 14.",
    "Upper master opened up (2 Nov 2026): no dressing room and no inner walls. One open L-shaped room: sleeping zone north-west (king bed against the 6 ft divider wardrobe, wardrobe on the bath wall), sitting zone south-west (sofa under the south window, reading chair), a study corner in the south-east wing (desk on the east wall, window to the side, dresser by the window) and an entry zone off the top step with a 5 ft wardrobe screening the study. Only the bath and the landing toilet are walled.",
    "One room upstairs (2 Nov 2026): three bedrooms are enough (ground master, small room, one upstairs), so the first floor becomes a single upper master suite over the ground master: one 14 x 22 ft room with a sleeping zone north (king bed against a 6 ft divider wardrobe, as below) and a sitting/study zone south (desk under the south window, sofa, reading chair); a foyer straight off the top step with a linen cupboard; the bath over the master bath; the dressing with its south window. The old upstairs bath becomes a toilet off the landing for the terrace. The landing stays just the stair head (suite, toilet and terrace doors).",
    "No upstairs corridor (2 Nov 2026): the landing is just the stair head (7'-6\" x 5'-8\"). Both bedroom doors face east on its west wall: Bedroom 3's straight off the top step into its vestibule (6'-6\" x 5'), Bedroom 2's beside it into its own entry (6'-6\" x 3', open to the bedroom); the terrace door is opposite. The dressing gets a south window (wardrobes move to its north wall, dresser on the east wall), Bedroom 2 a high west window above the headboard for cross-ventilation, and the stair jali to the terrace gets glazed shutters and a grille. Bedroom 3's wardrobe moves from the vestibule to its east wall. The partition between the two doors sits on a beam over the lobby below",
    "Small room 10 x 9 (2 Nov 2026): the wall between the small room and the common bath moves 1 ft east on both floors, so the small room is 10 x 9 ft (a 4 ft bed and a 3 ft wardrobe) and the common bath 6 x 9 ft (WC and a 2'-10\" x 3'-3\" shower side by side at the south end, basin north). Upstairs the dressing grows to 10 x 7 and Bedroom 2's bath becomes 6 x 7, so the two WCs still share one stack.",
    "Bigger small room and common bath (2 Nov 2026): the space freed by the compact stair moved south: the lobby shifts 2 ft north and takes in the old dead-end vestibule (one 6'-6\" x 6' lobby with a coat and linen cupboard on its north wall), so the small room grows to 9 x 9 ft and the common bath to 7 x 9 ft (shower and WC south, basin north). The stair hall becomes a 3'-8\" passage from the dining to the lobby and stair. The first floor is unchanged (the bath stack still lines up).",
    "Compact stair (2 Nov 2026): 16 risers of 7.5 in (was 17 of about 7 in) and a 3'-6\" half landing (was 5'-8\"), keeping 3'-6\" flights: the stair shrinks from 7'-6\" x 11'-6\" to 7'-6\" x 9'-4\" and the freed 2'-2\" becomes a stair hall in front of it, open to the living; upstairs the landing gains the same strip.",
    "Suites arranged to suit the space (2 Nov 2026): the master sleeps in its north half next to its bath, with the king bed against the back of the divider wardrobe (head south) and the north window ahead; the sitting zone (day bed, sofa, TV) moves to the south half; the small room drops the desk and has its wardrobe on the east wall, with its door moved west.",
    "Small room widened (2 Nov 2026): 2 ft taken from the master's sleeping zone, so the small room is 9 x 7 ft (about 8'-5\" x 6'-5\" clear) with a single bed, a 4 ft wardrobe and a desk; the master keeps its king bed (centred, the west wardrobe dropped; the 6 ft divider wardrobe stays). Upstairs the dressing room grows to match (8'-3\" of wardrobes).",
    "Bath swap (2 Nov 2026): the common bath moves to the old dining spot beside the stair hall (7 x 7 ft); the old master bath becomes a small room with a single bed off the lobby; the north bath becomes the master bath, entered from the sitting zone; the dining goes back to the serving side by the kitchen hatch with the nook. Upstairs, Bedroom 2 gets a dressing room over the small room and its bath moves over the common bath (wet over wet); the study goes.",
    "Ground master (2 Nov 2026): the master moves downstairs and takes the full depth of the west bay, 14 x 22 ft: a sleeping zone in the south-west with its attached bath and a sitting zone in the north-west (day bed, sofa, TV), part-divided by a 6 ft wardrobe. Upstairs become Bedroom 2 (south-west, with its bath) and Bedroom 3 (north-west, with its own vestibule and bath).",
    "Clean redesign (option B, 2 Nov 2026): one bedroom downstairs (south-west, for elders or guests, with its attached bath) and a family room in the north-west behind a small vestibule with the common bath; two bedrooms upstairs (the south-west master with its bath, and Bedroom 2 in the north-west with its own vestibule and bath), the study and the 19 x 22 ft terrace kept. Walls line up on both floors and every bath sits over another (two soil stacks).",
    "All four bath fittings stack in the south band (two baths over two); the septic tank and soak pit move to the spare rear land behind the baths, freeing the front yard; the water tank goes into the roof space (no tank stand).",
]

_HISTORY = [
    "Site is in Guntur, Andhra Pradesh (farm land), not Kerala; Kerala style kept, construction adapted to local climate and soil.",
    "Plot 27 ft x 75 ft (5 ft longer than first assumed; confirm by survey), road on east; house 62 ft x 22 ft (lengthened 2 ft for Bedroom 2) with an 8 ft front yard and 5 ft rear garden; owner accepts local practice on side setbacks (to be checked).",
    "RCC frame with AAC block walls: 9 in outer, 5 in inner, 7 in where plumbing is concealed.",
    "Plinth 2 ft above finished ground; poomukham 6 in lower; bathrooms 12 mm lower with no raised threshold.",
    "AC provisions (points, sleeves, drain, outdoor-unit brackets) in both bedrooms, the office and living; passive cooling first.",
    "Flat insulated false ceilings in bedrooms, offices, baths and kitchen; sloped ceilings in living, dining and verandah.",
    "No glass skylight: the dining gets borrowed daylight from the living, the nook window and the hall; a louvred ventilator lantern above it lets hot air out (no glass, so no greenhouse heat).",
    "Courtyard removed; the dining hall at plot centre keeps the Brahmasthan open, with the ventilator above.",
    "Single storey, no internal stair; roof access by fixed ladder; water tank on stand in SW rear garden.",
    "Service band on south (heat buffer); bedrooms and living get north light.",
    "Kitchen in SE; stove on east wall; open wet area onto the walkway; provisions in bench drawers, kitchen cabinets and lofts (no separate store).",
    "Bedroom doors widened to 3 ft; bathroom, office and store doors 2 ft 6 in.",
    "Thirty-second review: TV back on the west wall of the hall (Bedroom 2's east wall), sofa facing west about 7'-6\" away in the dining bay, coffee table between, the window seat shortened to 4 ft as side seating; the dining space under the ventilator is open again.",
    "Thirty-first review (front facade): gate re-centred on the main door with a 6 ft stone forecourt and the tulsi thara on the axis (gate, tulsi, steps, door, hall, lamp niche in one line); charupadi seats with sloping backrests between the verandah pillars, flanking the steps; carved teak barge boards and a brass kalasham finial on the front gable; the kitchen front clad in exposed laterite with a deep projecting teak frame to its window; carved teak main door with brass studs, a stone surround and a nameplate niche; warm uplights at the pillars, a lantern by the door and gate-post lights; low hedges screening the sump and the two-wheeler bay; a pair of potted palms beside the steps.",
    "Thirtieth review (proportion clean-up): windows standardised to three sizes (6 ft rooms, 3 ft small, 2 ft baths) with every head at 7 ft and three sill levels (3 ft rooms, 3'-6\" over counters, 5 ft baths); sunshades only on the sunny south, east and west walls (the eaves shade the north); floors cut to three families plus the verandah (red oxide in all public rooms and the pooja, vitrified in bedrooms, anti-skid ceramic in kitchen, baths and wet area, granite on the verandah); services hidden (pipes in chases, outdoor units grouped behind jali on the north wall), switchboards aligned, warm layered lighting, handle-less built-in fronts.",
    "Twenty-ninth review: compound wall made as thin as practical: precast RCC post-and-panel (2 in panels in 4 in posts) set just inside the plot line, so the side strips stay walkable and the north run can be lifted and moved if more land is bought.",
    "Twenty-eighth review: TV lounge reworked: sofa brought forward to about 8 ft from the TV, a 3 ft walk behind it, and a built-in window seat (charupadi-style enclave) under the dining-bay window, so the sofa backs onto a quiet seating nook rather than the entrance and nobody walks in front of the TV.",
    "Twenty-seventh review: TV lounge moves to the open dining space under the ventilator: TV on the north face of the common-bath wall, sofa facing south with its back to the north window, so the main door is in side view, not behind (commanding position) and the TV no longer faces the main door; the dining bay becomes a reading / dining nook with a chair by the window.",
    "Twenty-sixth review: built-in ideas borrowed and adapted (function, not style, in Kerala materials): recessed shower niches, mirror cabinets over basins, genkan-style shoe bench with hooks and a granite threshold band, vilakku madam lamp niche facing the main door, floating bedside shelves (walls too thin for recesses), drawers-first kitchen with a masala pull-out and utensil rail, dish-drying rack over the utility sink, ceiling clothes airer in the wet area.",
    "Twenty-fifth review: main door moved 3'-4\" south (y 17'-7\" to 20'-7\"), centred under the front gable and opening straight onto the 5 ft walk between the pooja and the diwan; shoe cupboard to its north on the east wall; window diwan back to 6 ft along the north window, out of the door's line; steps, middle verandah pillars and the swing realigned.",
    "Twenty-fourth review: planned on the 27 ft plot alone (north strip dropped for now): roof eaves cut from 2'-6\" to 2'-0\" so the north eave stays inside the plot line, septic tank moved under the two-wheeler bay in the front yard with a lined soak pit beside it, all drains rerouted along the south walkway to the front, rainwater to the sump with overflow to the road; north-strip trees and recharge pit removed.",
    "Twenty-third review: the fridge moves out of the kitchen into the dining alcove beside the kitchen door, against the wet-area wall; the kitchen's north wall is now free.",
    "Twenty-second review: the kitchen's tall pantry and the dining table and chairs are removed at the owner's request; the dining space under the ventilator stays open (the pendant light and points stay for a table later).",
    "Twenty-first review: the open hall becomes three zones: family TV lounge in the dining bay (5'-6\" sofa facing the TV), dining under the ventilator moved 9 in south (about 2 ft behind the chairs on both sides), and guest sitting by the main door with a 4'-6\" window diwan (shortened after the walk-through showed a 1'-6\" pinch at the shoe cupboard) and an armchair under the living's north window; a clear walk of about 4'-11\" from the main door to the dining and kitchen, pooja front kept clear.",
    "Twentieth review: Bedroom 2's bed moves to the east wall, head east, leaving an 8 x 14 ft open floor from the door to the bath and window; wardrobe to the west wall (sound buffer to the master), work table north of the bed, AC on the bath's outer wall; dresser dropped (mirror on the wardrobe).",
    "Nineteenth review: with Bedroom 2 at 17 ft, its bed turns head-south in the middle of the room (2 ft+ on both sides, under the jali); Bath 2 grows to 7' x 7' (6'-7\" x 6'-4\" clear) with a 3' x 3'-6\" wet zone, basin in the dry zone and the door on its east wall; a dresser takes the west wall; work table and wardrobe stay on the east wall.",
    "Eighteenth review: house lengthened 2 ft to 62 ft, all of it added to Bedroom 2 (now 17 ft wide; the sitting area below it also gains 2 ft); front yard 10 ft to 8 ft (check the front setback). Bedroom 2 window back to 6 ft.",
    "Seventeenth review: sitting area gets a 5 ft tall storage cupboard on the south wall between the bench and the window; the hand-wash basin moves to the east end of the serving counter, just outside the common bath, for washing up after meals.",
    "Sixteenth review (independent Indian-architect review): Bath 2 re-planned 7' x 6' so Bedroom 2's bed (head west) has 1'-6\" on both sides, work table to the east wall. Kitchen entered only from the dining-side door (hinged, 3 ft); the north sliding door is walled up so the pooja front is quiet, and a tall pantry takes the north wall. East kitchen window cut to 2 ft so the hob and chimney sit on solid wall. Septic tank moved 6 ft+ from the house and the soak pit replaced by a soak trench. Ensuite door opens outward; common bath WC side clearance 17 in, door rehung at the north jamb with a closer, geyser and shower off the window. DB moved to the dining face of Bedroom 2's east wall.",
    "Fifteenth review: TV moves to Bedroom 2's east wall facing the dining bay (the bay becomes the TV lounge; sofa faces west, living AC above the TV). Master bed moves 3'-10\" south toward the bay, freeing a 9 x 7 ft zone by the north window and ensuite door with a window seat. Bedroom 2's door moves to the east end of its south wall. Bath 2's door moves to its east wall (basin to its south wall) so Bedroom 2's bed sits in the strip between the bath and the sitting area, head west on the master wall, leaving the middle of the room open.",
    "Fourteenth review (designer review): Bath 2 moves into Bedroom 2's own north-west corner, made 5'-6\" x 7'-6\" (about 5'-0\" x 6'-11\" clear) for a 3' x 3'-6\" wet zone and a WC with 15 in each side and the master gets back its full room, bed position and 6 ft window. Bath doors open outward (common bath door moved to the sitting-area side, off the dining). Pooja moves 3'-6\" south, back to back with the kitchen, with doors opening inward; the fridge moves into the kitchen; a shoe cupboard takes the freed wall beside the main door. Second kitchen door (sliding) straight to the dining. Bedroom 2's south-east corner is notched 1' x 1'-6\" so the way from the dining into the sitting area is about 4'-2\" instead of 3'-3\"; Bedroom 2 gets a real queen bed, a 6 ft window and a high jali vent to the sitting area. Handrail at the entrance steps, grab bars in the baths.",
    "Common bath widened to 6'-6\" x 6' (about 6'-0\" x 5'-5\" clear: 3 x 3 ft shower, WC and basin on the wet wall) by taking 1'-6\" from the east end of the sitting area; serving counter now 6 ft.",
    "Twelfth review: Bath 2 becomes a common bath in the old pooja bay beside the wet area (5 x 6 ft, door from the sitting area, WC and basin on the shared wet wall, drains straight to the south walkway); Bedroom 2 is a clean room with no attached bath; wet area narrowed to 5 ft. Hall kept on the south so bedrooms keep their north windows.",
    "Eleventh review: the corner between the pooja and the kitchen becomes part of the kitchen and holds the fridge; the kitchen entrance moves from the dining side to the north (3 ft sliding glass door from the living); the old fridge spot extends the south counter.",
    "Tenth review: main door moved to the north end of the east wall and the pooja 3'-6\" north with it, freeing the living's south-east corner beside the kitchen; verandah steps, pillars and swing realigned to the door; TV taken off the east wall (new position open).",
    "Ninth review: pooja moved to the east side, in the living's south-east corner beside the main door and back to back with the kitchen (4 x 4 ft, opens west, idols face west, family faces east). Main door moved 2'-4\" north and the TV unit trimmed to suit; the old pooja bay joins the sitting area.",
    "Eighth review: plot 5 ft longer, so the house grows to 60 ft. The master stays 9'-6\" x 14' (bay 7 x 8 ft, full-width wardrobe, light from the workstation window; the bay's own south window dropped). Bedroom 2 grows to 15 ft wide, the sitting area to 20 x 7'-6\" (Bedroom 2 gives up 1'-6\" of depth, now 15 x 14'-6\") and the dining to 11 ft; the plot centre now falls in the dining, west of the ventilator (Vastu to confirm).",
    "Seventh review: Bedroom 2 enlarged to 12 x 16 ft by taking the hall strip; its door opens from the sitting area (as the master suite does); hand-wash basin back at the west end of the serving counter.",
    "Sixth review: Office 2 walls and sliding door left out for now (open workstation in the master suite, walls can be added later); Bedroom 2 becomes a study-guest room: work table with monitor beside the bath, sofa-cum-bed instead of a queen bed.",
    "Office 1 removed after family review: one office (Office 2) inside the master suite; Bedroom 2 has its own work desk.",
    "Common bathroom moved to the north side (old pooja spot), entered from the dining corner next to the hall.",
    "Second family review: store (8 x 8 ft) moved next to the bedrooms; pooja reduced to a small shrine opening onto the hall (idols face east); wet area moved west (9 x 8 ft); kitchen 14 x 10 ft with a 5 ft sliding entry from the living; dining gains a basin and crockery nook with a south window; TV moved to the living room's east wall.",
    "Pooja moved beside the wet area and opened to the west (idols face west, the family sits in the nook facing east); shared wall kept dry with no pipes, pooja floor 3 in higher; basin nook shifted west.",
    "Fifth review: Bedroom 2 made one 12 x 12 ft rectangle with a rectangular private bath (north-west corner, outer wall) and its wardrobe on the east wall; the leftover corner at the hall's west end is an open hand-wash corner; serving counter now 9 ft without a basin.",
    "Fourth review: Bath 2 made Bedroom 2's private bath (no common toilet); master suite entered through its bay from the sitting area; the old Bath 2 spot opens to the dining with a north window; family store merged back into the master bedroom as a wardrobe bay; inverter under the sitting-area bench.",
    "Earlier: walk-in wardrobe turned into a family store with a lockable door from the sitting area (inverter inside); built-in sliding wardrobes in the dressing alcove and on the master bedroom's south wall.",
    "Store wall removed: the strip from the walk-in to the pooja is one open sitting and serving area with a storage bench; hand-wash basin set into the west end of the serving counter, about 8 ft from the pooja, draining straight out to the south walkway.",
    "Wet area reduced to 6 x 6 ft and left open on its south side to the walkway (service route from the kitchen to the back of the house); kitchen door moved to face the dining (3 ft sliding glass); basin nook widened to 8 ft with a 6 ft serving counter.",
    "Main door moved to the south part of the living's east wall (still north of the house's centre line); TV on the north part of that wall; steps, swing and arugu seats rearranged on the poomukham.",
    "Third review: hall widened to about 6 ft clear (store, pooja and basin nook made 6 ft deep) so the family can sit facing the pooja; store left open to the hall for now (a wall and door can be added later); broom closet dropped, tall utility cupboard in the wet area instead.",
    "Earlier: hall widened to 4 ft clear (Bedroom 2 gives up 6 in); vents above the office, walk-in, store, pooja and kitchen doors; none at bedrooms or bathrooms (sound privacy).",
    "Ensuite widened by 1'-6\" into the master (about 6'-0\" x 7'-4\" clear); dressing widened by the same strip; master now 9'-6\" x 14'-0\".",
    "Roof: Mangalore clay tiles on steel truss over insulated cement-fibre deck; all edge tiles mechanically fixed.",
]

# Specification: category, element, specification, reason (Guntur-specific where relevant)
DECISIONS = DUPLEX_DECISIONS + [d for d in _HISTORY if not d.startswith(("Plot 27 ft", "Single storey", "Courtyard removed"))]

SPEC = [
    ("Substructure", "Soil investigation", "Min. 2 bore holes to 3 m or refusal; swell test, SBC", "Black cotton soil swells when wet and shrinks when dry"),
    ("Substructure", "Foundations", "As per engineer: footings below the active zone (often 1.5-2.5 m) or under-reamed piles; 300 mm sand/moorum cushion", "Prevents seasonal heave cracking"),
    ("Site", "Compound wall", "Precast RCC post-and-panel wall, 5 ft high: 4 in square posts at about 7 ft centres on small pad footings, 2 in slotted panels, set just inside the plot line; panels lift out, so the north run can be moved if the north strip is bought", "Thinnest practical wall: keeps the 2 ft north gap and 3 ft south walkway usable; cheap, quick and reusable"),
    ("Substructure", "Plinth beam + DPC", "RCC plinth beam all round; 40 mm DPC with waterproofing compound at plinth top", "Stops rising damp into AAC"),
    ("Substructure", "Plinth fill", "Non-expansive moorum / gravel in 150 mm layers, compacted; no black soil fill", "Black soil under the floor will heave the slab"),
    ("Substructure", "Anti-termite", "Pre-construction chemical treatment (IS 6313) at foundation, plinth fill and around walls", "High termite risk; cannot be redone easily later"),
    ("Substructure", "Plinth protection", "3 ft PCC apron with slope away, joint sealed to wall", "Keeps rain off expansive soil next to foundations"),
    ("Frame", "Columns, beams, bands", "RCC frame; lintel band at door head, ring beam at wall top; seismic zone III detailing (IS 13920 as engineer decides)", "AAC infill is not load-bearing for truss + cyclone loads"),
    ("Frame", "Slab and outside stair", "RCC slab over the whole ground floor and the kitchen front (about 5 in, by engineer), designed as the future first floor, with starter bars left at every column; an outside RCC dog-leg stair from the verandah to the roof terrace, 17 risers of about 7.2 in, 10 in treads, 3'-6\" flights, waist slab on small footings, MS railings both sides", "Single storey now; a first floor can be added without breaking the slab"),
    ("Walls", "AAC blocks", "IS 2185-3, 200 mm outer / 150 mm wet walls / 100 mm inner; thin-bed polymer mortar", "Better insulation than brick; lighter frame"),
    ("Walls", "AAC to RCC joints", "Galvanised mesh strip 150 mm wide over every block-concrete joint before plaster", "The most common AAC crack; cheap to prevent"),
    ("Walls", "Chasing", "Cut chases with a groover, never hammer; fill with polymer mortar + mesh", "Hammering cracks AAC blocks"),
    ("Walls", "External plaster", "20 mm, two coats, waterproof admixture, cured 7 days; elastomeric paint", "Wind-driven cyclone rain"),
    ("Roof", "Structure", "Steel truss (hot-dip galvanised or epoxy primed), 30 deg pitch, bolted to ring beam with holding-down bolts", "Uplift in cyclone winds"),
    ("Roof", "Deck and insulation", "Cement-fibre board deck + 50 mm PIR/XPS or reflective insulation + membrane, then battens and Mangalore tiles", "Cuts attic heat in 45 C summers"),
    ("Roof", "Tile fixing", "Clip or screw every tile at eaves, verges, ridges and hips, and every 3rd row elsewhere; ridges bedded and pointed", "Loose tiles fly in cyclones"),
    ("Roof", "Ventilation", "Ridge / gable vents with bird and insect mesh; soffit vents at eaves", "Flushes hot air from the attic"),
    ("Roof", "Gutters and downpipes", "150 mm half-round gutters with leaf guard on the main and front roofs, 100 mm downpipes at 6 points, to the sump filter, overflow to the road drain", "Short heavy bursts; protects the plinth"),
    ("Openings", "Windows", "Hardwood or UPVC frames; mosquito mesh on every opening; MS grill for security", "Mosquitoes; ground-floor security"),
    ("Openings", "Sills and window hoods", "External sills sloped 1:10 with drip groove; small clay-tile hoods on teak brackets instead of concrete sunshades (they match the roofs), tiles lapped over a flashing chased into the wall; 18 in projecting drip under the jali wall", "Stops staining and water entry"),
    ("Openings", "Vents above inner doors", "Pooja: open jali; bedrooms and bathrooms: none (the workstation has no door for now). 7'-6\" to 9'-0\" above the lintel band", "Air moves with doors shut where privacy allows; bedrooms rely on their north windows, fans and AC"),
    ("Openings", "Bathroom doors", "WPC / FRP shutters on WPC or granite frame base; no wooden frame touching the wet floor", "Wood frames rot at the bottom"),
    ("Floors", "General", "4 in skirting flush with the wall plaster (groove in plaster); 3 mm epoxy grout in wet areas", "No dust ledge, no black grout lines"),
    ("Floors", "Wet rooms", "Waterproofing (polymer cementitious) floor + 12 in up walls + 7 ft in shower; flood test 48 h before tiling", "Leak into neighbouring rooms is the top complaint"),
    ("Plumbing", "Supply", "CPVC hot/cold; supply runs along external walls in clamps or shallow chases; isolation valve per bathroom and kitchen", "Easy repair without breaking tiles"),
    ("Plumbing", "Drainage", "uPVC SWR 110 mm soil, 75 mm waste; inspection chamber at every bend and junction; separate soil and grey-water lines", "Easy rodding"),
    ("Plumbing", "Water treatment", "RO for drinking at kitchen; whole-house softener if hardness > 300 mg/l; matt fittings", "Guntur groundwater is often hard with high fluoride"),
    ("Electrical", "Wiring", "FR-LSH copper; 1.5 sq mm lights, 2.5 sq mm sockets, 4 sq mm AC / geyser; separate circuits per AC", "AC loads"),
    ("Electrical", "Protection", "RCCB 30 mA + MCBs; 2 earth pits; surge protection device; DB in an accessible spot", "Shock and lightning safety"),
    ("Electrical", "Backup", "Inverter circuit to lights, fans, study sockets and router; conduit from roof to DB for future solar PV", "Power cuts during work-from-home"),
    ("Electrical", "AC provisions", "16 A socket at 7 ft, 65 mm sleeve through wall, drain pipe to outside, ODU brackets on shaded walls", "Retrofitting later means breaking walls"),
]

# Electrical points: code, x, y, room, note. Heights above FFL are set per code in ELEC_TYPES.
ELEC_TYPES = {  # code: (description, mounting height)
    "L": ("Ceiling light", "ceiling"), "WL": ("Wall light / mirror light", "6'-6\""), "F": ("Ceiling fan point", "ceiling"),
    "EF": ("Exhaust fan", "7'-0\""), "CH": ("Kitchen chimney point (16 A)", "7'-0\""), "S": ("Switchboard", "4'-0\""),
    "P": ("6 A socket", "1'-0\""), "LS": ("Switched lamp socket (6 A) on the room's door switch, for floor and table lamps", "1'-0\""), "PC": ("6 A socket at counter", "3'-6\""), "P16": ("16 A power socket", "varies"),
    "U": ("Inverter (UPS) socket", "1'-0\""), "D": ("Data point (Cat6)", "1'-0\""), "TV": ("TV + data point", "3'-6\""),
    "AC": ("AC indoor unit (16 A socket, sleeve, drain)", "7'-6\""), "ODU": ("AC outdoor unit bracket", "7'-0\" outside"),
    "G": ("Geyser (16 A)", "6'-6\""), "DB": ("Distribution board", "5'-0\" to top"), "INV": ("Inverter + battery", "floor"),
    "MTR": ("Meter at gate", "5'-0\""), "SA": ("Smoke alarm, interlinked, mains + battery", "ceiling"), "HA": ("Heat alarm, interlinked", "ceiling"), "EP": ("Earth pit", "ground"), "BELL": ("Bell push", "4'-6\""), "CAM": ("CCTV point", "8'-0\""),
    "GL": ("Outdoor / gate light", "7'-0\""),
}
ELECTRICAL = [
    ('WL', 11.7, 13.4, 'R01', 'outside light over the garden door, switch inside it'),
    ('LS', 14.8, 24.4, 'R01', 'floor lamp by the easy chair'),
    ('P16', 11.7, 24.2, 'R01', "back laundry washer: weatherproof IP55, on the master's outside west wall, RCD"),
    ('WL', 11.7, 22.4, 'R01', 'outside light over the laundry platform and line, switch inside the garden door'),
    ('HA', 57.5, 10.4, 'R15', 'heat alarm (not smoke: cooking), interlinked'),
    ('L', 44.0, 5.0, 'R10', ''),
    ('WL', 51.95, 3.4, 'R10', 'mirror light over the hand-wash basin'),
    ('L', 49.0, 4.6, 'R10', 'over the south passage and the basin'),
    ('WL', 56.6, 2.7, 'R15', 'outside light over the wash deck, switch inside the kitchen door'),
    ('L', 46.5, 9.0, 'R10', 'pendant over the table, centred on it'),
    ('S', 52.7, 4.8, 'R10', 'dining lights and fan, on the kitchen wall south of the opening'),
    ('F', 46.5, 5.2, 'R10', 'dining fan, between the table and the south passage'),
    ('AC', 48.85, 24.6, 'R16', 'living, north wall between the TV and the window, 1.5 ton; its outdoor unit piped up to the terrace, not in the 2 ft north gap'),
    ('L', 60.0, 8.0, 'R15', ''),
    ('F', 57.5, 8.0, 'R15', 'ceiling fan point, well clear of the hob'),
    ('EF', 66.6, 11.7, 'R15', 'exhaust fan in the louvred transom above the window W08'),
    ('WL', 58.5, 3.5, 'R15', 'under the dish-drying cabinet, over the sink'),
    ('WL', 66.5, 9.9, 'R15', 'under-cabinet'),
    ('CH', 66.6, 8.6, 'R15', '3 ft chimney on solid wall, its duct up through the kitchen wing roof to a cowl above the tiles (not out through the road-facing east wall, which would streak with oil)'),
    ('PC', 66.6, 12.6, 'R15', 'wet grinder / mixer on the east counter north of the hob'),
    ('PC', 64.0, 13.6, 'R15', 'back-up induction plate on the corner counter'),
    ('PC', 61.0, 3.5, 'R15', 'OTG'),
    ('PC', 63.8, 3.5, 'R15', 'mixer'),
    ('PC', 66.6, 5.8, 'R15', ''),
    ('PC', 66.6, 10.5, 'R15', ''),
    ('P', 59.2, 3.6, 'R15', 'RO purifier, inside the sink base'),
    ('P16', 57.25, 13.6, 'R15', 'refrigerator'),
    ('P', 62.4, 13.6, 'R15', 'microwave inside the pantry unit'),
    ('P16', 59.55, 13.6, 'R15', 'dishwasher, behind the drawer under it, on its own RCD circuit'),
    ('S', 53.4, 8.7, 'R15', 'beside the dining door'),
    ('L', 61.0, 23.0, 'R11', ''),
    ('WL', 62.4, 23.0, 'R11', 'lamp niche above the idols'),
    ('P', 59.4, 24.6, 'R11', ''),
    ('S', 58.6, 21.3, 'R16', 'pooja switches outside, living side'),
    ('L', 61.0, 17.0, 'R18', ''),
    ('S', 62.6, 16.3, 'R18', 'main switch at the door'),
    ('F', 54.7, 20.0, 'R16', ''),
    ('L', 45.4, 20.4, 'R16', 'pendant over the open floor by the diwan'),
    ('L', 54.7, 18.8, 'R16', 'pendant in front of the sofa'),
    ('TV', 53.7, 24.85, 'R16', 'TV on the north wall: 2 sockets + data + HDMI conduit at TV height, hidden behind the screen'),
    ('P', 52.4, 24.85, 'R16', 'inside the console (set-top box, router)'),
    ('L', 53.7, 24.7, 'R16', 'dim warm bias light behind the TV (easier on the eyes in the evening)'),
    ('P', 52.0, 16.6, 'R16', 'floor socket, sofa end'),
    ('LS', 51.5, 14.5, 'R16', 'lamp on the west side table'),
    ('LS', 48.2, 23.6, 'R16', 'lamp at the diwan'),
    ('L', 66, 15.0, 'R17', ''),
    ('L', 68.5, 15.0, 'R17', ''),
    ('WL', 59.3, 17.5, 'R18', 'LED strip under the teak step edge (agari-kamachi): lights the stone floor and marks the step; on the entry switch and a night motion sensor'),
    ('WL', 60.15, 20.9, 'R18', 'hidden warm picture light over the uruli niche'),
    ('L', 66, 21.0, 'R17', ''),
    ('L', 68.5, 21.0, 'R17', ''),
    ('BELL', 63.4, 21.2, 'R17', ''),
    ('CAM', 70.2, 24.6, 'R17', 'covers gate and door'),
    ('P', 63.4, 24.0, 'R17', 'outdoor, weatherproof'),
    ('S', 63.4, 21.5, 'R17', ''),
    ('GL', 70.4, 16.5, 'R17', 'uplight at the pillar base'),
    ('GL', 70.4, 21.0, 'R17', 'uplight at the pillar base'),
    ('WL', 63.4, 16.3, 'R17', 'warm brass lantern beside the main door'),
    ('WL', 63.4, 21.7, 'R17', 'matching brass lantern on the other side of the door'),
    ('L', 69.2, 14.7, 'R17', 'hook and point for a hanging brass lamp (thooku vilakku) on a chain, oil or electric, at the front in the bay south of the steps; the oil cup hangs about 4\'-9" above the floor so it can be lit and filled standing (the chain has a few spare links to adjust): it greets you from the gate'),
    ('L', 69.2, 22.7, 'R17', 'hook and point for the second hanging brass lamp, at the front in the bay north of the steps, just in front of the charupadi (not over it), at the same lighting height'),
    ('MTR', 175.6, 27.2, 'SITE', 'house meter in the gate pillar'),
    ('MTR', 175.0, 7.0, 'SITE', 'shop 1 meter'),
    ('MTR', 175.0, 19.0, 'SITE', 'shop 2 meter'),
    ('GL', 175.8, 27.4, 'SITE', 'gate post light'),
    ('GL', 175.8, 39.6, 'SITE', 'gate post light'),
    ('GL', 100.0, 19.6, 'SITE', 'car porch light'),
    ('GL', 144.0, 17.0, 'SITE', 'workshop verandah light'),
    ('DB', 137.0, 7.0, 'SITE', 'workshop sub-board, 3-phase'),
    ('EP', 68.2, 1.5, 'SITE', 'earth pit 1'),
    ('EP', 73.5, 1.5, 'SITE', 'earth pit 2'),
    ('GL', 8.5, 8.0, 'SITE', 'back garden'),
    ('GL', 43.9, 0.5, 'SITE', 'uplight on the pocket garden (seen from the dining)'),
    ('GL', 10.0, 24.4, 'SITE', 'low light under the engawa edge'),
    ('F', 21.5, 18.5, 'R01', ''),
    ('L', 16.5, 18.5, 'R01', 'dimmable, warm'),
    ('L', 24.0, 13.0, 'R01', 'dimmable, warm, between the bed and the bath door'),
    ('S', 27.29, 14.25, 'R01', 'inside the door, 2-way with the bedside'),
    ('S', 27.29, 16.0, 'R01', 'bedside, 2-way with the door'),
    ('P', 27.29, 14.6, 'R01', 'bedside'),
    ('P', 27.29, 22.3, 'R01', 'bedside'),
    ('BELL', 27.29, 17.0, 'R01', 'call-bell push by the bed (elderly parent)'),
    ('WL', 19.9, 11.2, 'R01', 'night footlight on the bed-to-bath route, beside the bath door, on a motion sensor'),
    ('S', 23.4, 11.2, 'R01', 'master bath light, fan and geyser switches outside its door, geyser with an indicator lamp'),
    ('P', 12.2, 21.2, 'R01', 'dressing table'),
    ('AC', 26.0, 24.6, 'R01', 'high on the north wall east of the window, throws south along the bed'),
    ('ODU', 26.0, 25.4, 'R01', 'north wall, under the eave'),
    ('L', 16.5, 7.0, 'R51', 'work light'),
    ('P', 15.2, 3.4, 'R51', 'desk: computer and lamp'),
    ('P', 18.0, 3.4, 'R51', 'desk, with data'),
    ('L', 23.5, 7.5, 'R40', ''),
    ('EF', 25.0, 3.3, 'R40', 'out through the south wall, beside the louvred vent'),
    ('G', 22.0, 10.79, 'R40', 'high on the north wall, out of the shower spray; 30 mA RCD'),
    ('PC', 19.71, 7.0, 'R40', 'by the vanity'),
    ('WL', 19.71, 5.45, 'R40', 'mirror light'),
    ('L', 31.5, 7.5, 'R08', ''),
    ('EF', 30.9, 3.3, 'R08', 'out through the south wall, beside the louvred vent'),
    ('G', 32.5, 10.79, 'R08', 'high on the north wall; 30 mA RCD'),
    ('PC', 35.29, 7.5, 'R08', 'by the basin'),
    ('WL', 35.29, 5.85, 'R08', 'mirror light'),
    ('S', 35.3, 11.6, 'R09', "common bath switches outside its sliding door, at the passage's east end"),
    ('L', 31.5, 12.75, 'R09', 'passage light, 2-way'),
    ('SA', 33.5, 13.9, 'R09', 'smoke alarm, interlinked with the kitchen'),
    ('F', 35.0, 19.75, 'R42', ''),
    ('L', 37.0, 18.0, 'R42', 'dimmable, warm'),
    ('S', 32.3, 14.7, 'R42', 'inside the door'),
    ('P', 27.71, 16.9, 'R42', 'bedside'),
    ('P', 27.71, 22.6, 'R42', 'bedside'),
    ('LS', 39.4, 24.6, 'R42', 'lamp by the easy chair'),
    ('AC', 41.79, 21.3, 'R42', 'high on the east wall north of the wardrobe, throws west along the bed'),
    ('ODU', 32.0, 25.4, 'R42', 'north wall, under the eave'),
    ('L', 39.5, 8.0, 'R43', 'dimmable'),
    ('F', 39.5, 9.0, 'R43', ''),
    ('S', 38.5, 14.29, 'R43', "lights and fan, on bedroom 2's wall"),
    ('DB', 36.2, 14.1, 'R43', "in the shallow cupboard on bedroom 2's south wall (central, dry)"),
    ('U', 37.3, 14.1, 'R43', 'router (central)'),
    ('INV', 36.7, 9.8, 'R43', 'LiFePO4 inverter + battery in a ventilated steel cabinet at the north end of the store, away from water'),
    ('PC', 37.71, 4.4, 'R43', 'RO purifier, inside the store'),
    ('SA', 39.5, 12.5, 'R43', 'smoke alarm, interlinked with the others'),
    ('WL', 42.45, 19.15, 'R16', "brass picture light over the art piece on bedroom 2's east wall"),
    ('GL', 70.2, 14.6, 'SITE', "light over the outside stair's foot at the verandah, 2-way with the terrace"),
    ('GL', 67.4, 8.0, 'SITE', "light at the stair's top landing, on the kitchen's east wall"),
]
ELECTRICAL_F1 = [
    ("L", 23.0, 14.6, "R60", "attic light at the tank, switch at the hatch"), ("L", 36.0, 14.0, "R60", "attic light"),
    ("WL", 61.4, 8.0, "R61", "terrace wall light, wet-rated, on the attic's end wall, 2-way with the stair foot"), ("P", 61.4, 11.6, "R61", "weatherproof socket IP55 (cleaning, tools)"),
]

# Plumbing points: code, x, y, room, note
PLUMB_TYPES = {
    "WC": "Wall-hung WC, concealed cistern", "HF": "Health faucet", "BS": "Wash basin", "SH": "Shower mixer (hot + cold)",
    "FT": "Floor trap / linear drain", "SK": "Sink", "WM": "Washing-machine inlet + drain", "DW": "Dishwasher inlet + drain", "RO": "RO purifier point",
    "TAP": "Tap", "GY": "Geyser connection", "IC": "Inspection chamber", "GT": "Grease trap", "DP": "Rain downpipe",
}
PLUMBING = [
    ('BS', 51.95, 3.55, 'R10', 'hand-wash basin, drains straight out to the south grey line'),
    ('SK', 58.5, 3.5, 'R15', 'single bowl + drainboard, under the dish-drying cabinet'),
    ('RO', 59.0, 3.5, 'R15', ''),
    ('FT', 62.5, 10.6, 'R15', 'cleaning trap'),
    ('DW', 59.55, 13.4, 'R15', 'dishwasher inlet (cold, with a stop valve) and drain, the drain looped high and run in the floor to the sink trap, so through the grease trap to the banana circle'),
    ('TAP', 57.4, 2.6, 'SITE', 'wash deck: mixer tap with a hand shower 1\'-6" above the deck, on the house wall'),
    ('FT', 58.9, 0.6, 'SITE', 'wash-deck gully, into the kitchen line before the grease trap'),
    ('WM', 11.3, 24.6, 'SITE', 'back laundry washer inlet + drain'),
    ('TAP', 9.4, 24.7, 'SITE', 'laundry tap over the washing stone, low'),
    ('FT', 9.4, 23.2, 'SITE', 'laundry platform gully'),
    ('TAP', 74.6, 23.6, 'SITE', 'foot-wash tap north of the steps'),
    ('TAP', 76.9, 0.5, 'SITE', 'garden rinse shower: tap + hand shower on a teak post by the south boundary'),
    ('FT', 76.9, 1.6, 'SITE', 'rinse platform drain, to the banana circle after the grease trap'),
    ('TAP', 8.0, 10.0, 'SITE', 'herb beds tap (back garden)'),
    ('TAP', 117.0, 1.0, 'SITE', 'vegetable garden tap'),
    ('TAP', 129.0, 1.0, 'SITE', 'vegetable garden tap'),
    ('TAP', 139.0, 13.4, 'SITE', 'workshop verandah tap'),
    ('TAP', 74.0, 21.6, 'SITE', 'tulsi / garden tap'),
    ('GT', 62.2, 1.0, 'SITE', 'grease trap, east of the wash deck (lid clear of the steps)'),
    ('IC', 48.5, 1.0, 'SITE', 'IC-4 grey'),
    ('IC', 39.0, 1.0, 'SITE', 'IC-5 grey'),
    ('IC', 10.6, 26.0, 'SITE', 'IC-7 soil bend to the north side'),
    ('IC', 83.8, 26.0, 'SITE', 'IC-8 at the septic tank inlet'),
    ('IC', 10.0, 1.0, 'SITE', 'IC-6 grey, to the soak pit'),
    ('WC', 25.7, 10.6, 'R40', 'north wall by the wet wall, you sit facing south; to the soil stack in the wet wall, out to the south'),
    ('HF', 27.29, 10.0, 'R40', ''),
    ('BS', 19.71, 5.45, 'R40', 'west wall, the vanity'),
    ('SH', 27.29, 5.0, 'R40', 'east wall of the shower: thermostatic mixer, hand shower on a slide rail, reachable from the fold-down seat'),
    ('FT', 25.4, 5.1, 'R40', 'shower drain, to the south line'),
    ('FT', 23.0, 9.0, 'R40', 'dry zone trap'),
    ('WC', 29.3, 10.6, 'R08', 'north wall by the wet wall, you sit facing south; on the same soil stack'),
    ('HF', 27.71, 10.0, 'R08', ''),
    ('BS', 35.29, 5.85, 'R08', 'east wall'),
    ('SH', 27.71, 5.0, 'R08', 'west wall of the shower: thermostatic mixer, hand shower on a slide rail, reachable from the fold-down seat'),
    ('FT', 29.5, 5.1, 'R08', 'shower drain, to the south line'),
    ('FT', 31.5, 9.0, 'R08', 'dry zone trap'),
    ('RO', 37.0, 3.6, 'R43', 'RO purifier inside the store'),
]
PLUMBING_F1 = [
    ("TAP", 61.4, 11.4, "R61", "terrace tap for washing the solar panels"), ("FT", 66.6, 11.6, "R61", "terrace outlet in the north-east corner, a spout to the downpipe on the kitchen's east wall (rain to the sump)"),
]
# Pipe runs (schematic): kind, list of points. South walkway: grey y=1.0, soil y=1.8, supply y=2.3 (on plinth face).
PIPES = [
    ("soil", [(27.5, 10.4), (27.5, 1.6), (10.6, 1.6), (10.6, 26.0), (83.8, 26.0)]), ("soil", [(25.7, 10.6), (27.5, 10.4)]), ("soil", [(29.3, 10.6), (27.5, 10.4)]), ("grey", [(25.4, 5.1), (25.4, 1.0)]), ("grey", [(23.0, 9.0), (23.0, 1.0)]), ("grey", [(29.5, 5.1), (29.5, 1.0)]), ("grey", [(31.5, 9.0), (31.5, 1.0)]), ("supply", [(23.0, 2.3), (23.0, 3.0)]), ("supply", [(28.0, 2.3), (28.0, 3.0)]),
    ("supply", [(157.0, 19.5), (157.0, 17.6), (84.0, 17.6), (70.0, 12.0), (70.0, 2.3), (42.3, 2.3), (42.3, 3.0)]),
    ("supply", [(70.0, 12.0), (74.6, 12.0), (74.6, 23.6)]), ("supply", [(58.5, 2.3), (58.5, 3.0)]), ("supply", [(51.95, 2.3), (51.95, 3.0)]), ("supply", [(30.0, 2.3), (11.0, 2.3), (11.0, 24.6)]),
    ("supply", [(42.3, 2.3), (30.0, 2.3)]), ("supply", [(157.0, 17.6), (155.2, 11.0)]), ("soil", [(87.0, 22.5), (89.0, 7.6)]),
    ("soil", [(155.2, 11.0), (155.2, 18.0), (92.0, 18.0), (92.0, 25.5), (90.0, 25.5)]),  # the shared site toilet to the septic tank
    ("grey", [(58.5, 3.5), (58.5, 1.0), (88.4, 1.0), (89.2, 4.5)]), ("grey", [(10.0, 26.4), (10.0, 1.0), (58.5, 1.0)]), ("grey", [(58.9, 0.6), (58.9, 1.0)]),
    ("grey", [(51.95, 3.55), (51.95, 1.0)]), ("grey", [(11.3, 24.6), (10.2, 24.6), (10.2, 26.4)]), ("grey", [(9.4, 23.2), (10.2, 23.2)]),  # baths drain straight south to the south grey line
    ("rain", [(10.0, 0.4), (66.6, 0.4), (66.6, 2.4), (82.0, 2.4), (82.0, 17.2), (147.5, 17.6), (150.0, 21.0)]), ("rain", [(67.4, 12.3), (73.4, 12.3), (73.4, 10.9)]), ("rain", [(73.4, 12.3), (82.0, 17.2)]),
    ("rain", [(10.0, 26.8), (74.5, 26.8), (74.5, 13.87)]),
]

# The kitchen lean-to now meets the theatre's east wall (x 61), which takes its apron flashing; no separate kerb wall
KERB_F1 = None

# Construction phasing: roof first, in three stages. Stage 1 is a lived-in ground floor with basic finishes under the full
# two-storey structure and roof; stage 2 adds the upstairs shell and the upgrades; stage 3 fits out the first floor.
# Costs are rough 2026 village rates around Guntur.
PHASES = [
    ("Stage 1: the house (option C)", [
        "Whole ground floor, finished: Kota stone floors, the kitchen, the baths, the wardrobes.",
        "Footings, columns and slab beams designed for two floors; the RCC slab over the whole ground floor and the roof terrace over the kitchen front; starter bars left at every column head.",
        "The tiled hip roof on light steel trusses bolted to a 1'-6\" kerb on the slab (a cool, ventilated attic over the house), the poomukham roof and the chaipu.",
        "The outside stair to the roof terrace, the water tank in the attic, solar PV on the terrace.",
        "Site works: sump, septic tank, drains, water and power connections; compound wall."], "Rs 30-35 lakh (rough; to be priced)"),
    ("Future: a first floor (when needed)", [
        "Take the light steel trusses and tiles down, build the first floor on the slab (the frame is already sized for it), and put the same roof back on top.",
        "The outside stair already reaches the slab; an inside stair is not needed. Soil, waste and water stacks for upstairs baths to be planned then."], "To be priced"),
]
PHASE1_PROVISIONS = [
    "Structural design and plan approval for the full two-storey house now, so the first floor can be added later.",
    "Footings, columns and slab beams sized for a first floor; column starter bars left at slab level, protected.",
    "Slab waterproofed in stage 1 under the attic, with a drip edge all round.",
    "A capped conduit from the DB to the slab for future first-floor wiring; a capped water branch to the slab.",
]
PHASE1_LIVING = [
    "The ground floor stays cool: the slab is shaded by the tiled roof and the ventilated attic above it.",
    "The outside stair is for the tank, the solar panels and the roof; the parents never need to climb it.",
    "Never defer: structure, anti-termite treatment, plinth, waterproofing, the roof, or pipes and conduits buried in walls and slabs.",
]
PHASE2_ROOMS = ()

HOLD_POINTS = [
    ("Before design freeze", "Soil test report, level survey of plot and road, water quality test (TDS, hardness, fluoride)", "Owner, engineer"),
    ("Excavation", "Footing depth and bearing layer seen in the pit; no black soil left under footings", "Structural engineer"),
    ("Before each concrete pour", "Reinforcement, cover blocks, laps and column positions checked; photos taken", "Engineer / site supervisor"),
    ("Plinth", "Anti-termite treatment (certificate), fill compaction, DPC laid and cured", "Supervisor"),
    ("Before plaster", "Conduits, pipes, AC sleeves, mesh over AAC joints; photos with a tape measure in view", "Owner, supervisor"),
    ("Wet rooms", "Waterproofing coats, upturns, 48 h flood test passed before any tile is laid", "Owner, plumber"),
    ("Roof", "Truss holding-down bolts, membrane and insulation, edge tiles clipped, valley gutters where the poomukham roof runs into the main roof", "Engineer, owner"),
    ("Before handover", "Water test on every floor slope and sill, plumbing pressure test, electrical insulation and earth test", "Owner, MEP"),
]

# ---------- floors: the generic names above (ROOMS, WALLS, ...) hold the floor being drawn ----------
RAILS = []
F1_ROOM_IDS = {r[0] for r in ROOMS_F1}
FLOOR_NAMES = {"G": "Ground floor", "F1": "Roof slab level"}
_FLOOR_DATA = {
    "G": dict(ROOMS=ROOMS, WALLS=WALLS, EXTERIOR=EXTERIOR, DOORS=DOORS, WINDOWS=WINDOWS, FURNITURE=FURNITURE, EXTRA_DRAW=EXTRA_DRAW,
              ELECTRICAL=ELECTRICAL, PLUMBING=PLUMBING, PIPES=PIPES, PILLARS=PILLARS, WET_WALLS=WET_WALLS, EXTRA_EXT_WALLS=EXTRA_EXT_WALLS, RAILS=RAILS),
    "F1": dict(ROOMS=ROOMS_F1, WALLS=WALLS_F1, EXTERIOR=EXTERIOR_F1, DOORS=DOORS_F1, WINDOWS=WINDOWS_F1, FURNITURE=FURNITURE_F1, EXTRA_DRAW=EXTRA_DRAW_F1,
               ELECTRICAL=ELECTRICAL_F1, PLUMBING=PLUMBING_F1, PIPES=[], PILLARS=[], WET_WALLS=WET_WALLS_F1, EXTRA_EXT_WALLS=EXTRA_EXT_WALLS_F1, RAILS=RAILS_F1),
}
_FLOOR_DATA = {f: {k: (list(v) if isinstance(v, list) else set(v)) for k, v in d.items()} for f, d in _FLOOR_DATA.items()}
FLOOR = ["G"]


def set_floor(name):
    """Swap the floor's lists into the generic names, in place, so every module that imported them sees the change."""
    g = globals()
    for k, v in _FLOOR_DATA[name].items():
        if isinstance(g[k], list):
            g[k][:] = v
        else:
            g[k].clear(); g[k].update(v)
    FLOOR[0] = name


@contextmanager
def on_floor(name):
    prev = FLOOR[0]
    set_floor(name)
    try:
        yield
    finally:
        set_floor(prev)


def both(key):
    """A list from both floors, ground first (for schedules)."""
    return _FLOOR_DATA["G"][key] + _FLOOR_DATA["F1"][key]


def floor_base(name=None):
    """Finished floor level of a floor above finished ground."""
    return LEVELS["FFL"] + (LEVELS["upper_ffl"] if (name or FLOOR[0]) == "F1" else 0)


set_floor("G")
