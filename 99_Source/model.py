"""Kerala home, Phase 1 (duplex option): single data model used for every drawing and schedule.
Plan coordinates in feet: x from the west, y from the south boundary. The plot runs from x 6 (its back, west boundary)
to x 176 (the east road): 170 ft deep, 27 ft wide at the back, 30 ft half-way and 40 ft at the road. House x 12-67.
Two floors: ground (G) and first (F1). Lists for the floor being drawn are swapped in by set_floor() at the end.
Site: Guntur, Andhra Pradesh. Hot-dry summers (42-45 C), ~850-1000 mm rain (Jun-Oct, cyclonic bursts Oct-Nov),
likely expansive black cotton soil, hard / high-fluoride groundwater, seismic zone III, high cyclone wind speeds.
"""
from contextlib import contextmanager

PROJECT = {
    "name": "Kerala Home, Phase 1",
    "stage": "Draft for professional review (duplex option)",
    "plot": "170 ft deep, 27 ft wide at the back to 40 ft at the east road; 6 ft behind the house, 109 ft of front land",
    "location": "Guntur, Andhra Pradesh (agricultural land: conversion to be confirmed)",
    "road": "East",
    "rev": "C-duplex (option study)",
    "date": "14 Dec 2026",
}
SITE = {"w": 27, "l": 75, "strip": 0, "trial": 6}  # frame of the house sheets (the plot runs on to the road); "trial" = the plot's back (west) boundary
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
    ("R01", "Master bedroom", 12, 28, 3, 15.35, "Master suite"),
    ("R40", "Master bath", 28, 34.5, 3, 11.5, "Master suite"),
    ("R42", "Guest room / den", 18.5, 34.5, 15.35, 25, "Private"),
    ("R08", "Powder room", 34.5, 39.5, 18, 25, "Service"),
    ("R20", "Reading nook", 39.5, 42, 18, 25, "Living"),
    ("R05", "Master entry", 28, 34.5, 11.5, 15.35, "Master suite"),
    ("R07", "Guest bath", 12, 18.5, 17.35, 25, "Service"),
    ("R50", "Master wardrobe alcove", 12, 18.5, 15.35, 17.35, "Master suite"),
    ("R09", "Stair hall", 34.5, 42, 12.33, 18, "Circulation"),
    ("R06", "Stair", 34.5, 42, 3, 12.33, "Circulation"),
    ("R10", "Dining", 42, 53, 3, 12.5, "Living"),
    ("R15", "Kitchen", 53, 67, 3, 12.5, "Service"),
    ("R48", "Kitchen north bay", 53, 61, 12.5, 14, "Service"),
    ("R16", "Living", 42, 63, 12.5, 25, "Living"),
    ("R11", "Pooja", 59, 63, 21, 25, "Living"),
    ("R18", "Genkan (shoe-off foyer)", 59, 63, 14, 21, "Entry"),
    ("R17", "Poomukham (verandah)", 63, 71, 12.5, 25, "Entry"),
]

# Walls: (axis, coordinate, start, end). axis "X" = runs along x at y=c; "Y" = runs along y at x=c.
WALLS = [
    ("X", 3, 12, 67), ("Y", 12, 3, 25), ("X", 25, 12, 63), ("Y", 67, 3, 12.5), ("Y", 63, 12.5, 25),
    ("Y", 28, 3, 11.5), ("X", 11.5, 28, 34.5), ("X", 15.35, 18.5, 34.5), ("Y", 18.5, 15, 25), ("X", 17.35, 12, 18.5),  # no hall: the master and den doors open off the stair hall (x 34.5); the master entry runs west past the bath into the bedroom; the guest bath in the den's north-west corner, under Bath 2, with the master's wardrobe alcove south of it (open to the bedroom)
    ("Y", 34.5, 3, 12.1), ("Y", 34.5, 12.1, 18.1), ("Y", 34.5, 18.1, 25), ("Y", 42, 3, 12.33), ("X", 18, 34.5, 39.5), ("Y", 39.5, 18, 25),  # stair in the south band (vastu); powder room north of the stair hall on the guest bath's line (y 18), a 7 ft TV bay open to the living beside it; hall opening to the living = the hall's width
    ("Y", 53, 3, 12.5), ("Y", 53, 12.5, 14), ("X", 14, 53, 61), ("X", 12.5, 61, 67),  # kitchen: west wall (dining opening) and north wall, 1'-6" further north west of x 61 (under the theatre's north wall upstairs)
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
EXTRA_EXT_WALLS = {("X", 14, 53, 61), ("X", 12.5, 61, 67)}  # kitchen north wall faces the living, the pooja and the open poomukham
WET_WALLS = {("Y", 28, 3, 11.5), ("X", 11.5, 28, 34.5), ("Y", 34.5, 3, 12.1), ("Y", 34.5, 18.1, 25)}  # bath WCs, basins and showers; washing machine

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
    "upper_wall_top": 10.0,  # above the first floor: ring beam, main roof trusses bolted to it
    "slab": 0.5,         # RCC slab + screed + finish at the first floor
    "false_ceiling": 9.5,
    "bath_ceiling": 8.5,
    "riser": 0.6111,     # entrance steps: 3 even risers of 7-1/3 in, 12 in treads
}
FLOOR_FINISH = {  # room: floor finish key
    "R10": "Red oxide / Kota stone", "R16": "Red oxide / Kota stone", "R11": "Red oxide / Kota stone", "R05": "Matt vitrified 2x2", "R50": "Matt vitrified 2x2",
    "R06": "Red oxide / Kota stone", "R09": "Red oxide / Kota stone", "R38": "Matt vitrified 2x2", "R39": "Anti-skid ceramic, waterproofed", "R07": "Anti-skid ceramic, waterproofed", "R34": "Red oxide / Kota stone", "R41": "Red oxide / Kota stone", "R35": "Matt vitrified 2x2",
    "R01": "Matt vitrified 2x2", "R04": "Red oxide / Kota stone", "R31": "Matt vitrified 2x2", "R45": "Matt vitrified 2x2", "R46": "Matt vitrified 2x2",
    "R40": "Anti-skid ceramic, waterproofed", "R42": "Matt vitrified 2x2", "R08": "Anti-skid ceramic, waterproofed", "R20": "Red oxide / Kota stone", "R33": "Anti-skid ceramic, waterproofed",
    "R15": "Anti-skid ceramic, waterproofed", "R48": "Anti-skid ceramic, waterproofed",
    "R17": "Flamed granite", "R18": "Flamed granite, darker than the living (the doma: the shoes-on zone, level with the living; a flush teak strip marks the shoe-off line, no step)", "R36": "Matt vitrified 2x2", "R37": "Terracotta anti-skid tile, waterproofed", "R49": "Terracotta anti-skid tile, waterproofed", "R47": "Terracotta anti-skid tile, waterproofed", "R44": "Red oxide (IPS) or polished Kota stone, like the living below",
}
ROOM_LABEL_AT = {"R01": (21.0, 11.0), "R42": (26.0, 17.4), "R06": (38.25, 4.75), "R11": (61.0, 23.4), "R18": (61.0, 18.0), "R16": (47.0, 21.4), "R17": (67.0, 19.0), "R10": (48.0, 4.6),
                 "R31": (21, 11.5), "R37": (55.0, 21.0), "R44": (39.6, 16.4), "R36": (47.0, 8.4), "R45": (24.3, 21.6), "R46": (31.25, 8.2), "R33": (17.0, 20.4), "R34": (31.25, 15.6), "R41": (40.0, 13.2)}  # label points for rooms whose centre is crowded
ROOM_FLOOR = {"R08": -0.04, "R07": -0.04, "R40": -0.04, "R39": -0.04, "R33": -0.04, "R11": 0.25, "R18": 0.0, "R17": -0.1667, "R37": -0.08, "R49": -0.08}  # offset from the floor level
# ceiling: ("flat", height above the room's floor level) or ("sloped", note)
CEILINGS = {
    "R01": ("flat", 9.4), "R04": ("flat", 9.4), "R05": ("flat", 9.4), "R50": ("flat", 9.4), "R40": ("flat", 8.5), "R42": ("flat", 9.4), "R08": ("flat", 8.5), "R20": ("flat", 9.4),
    "R06": ("sloped", "open to the roof (stair)"), "R09": ("flat", 9.4), "R07": ("flat", 8.5), "R38": ("flat", 9.5), "R39": ("flat", 8.5), "R15": ("flat", 9.4), "R48": ("flat", 9.4),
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
    "gable": (61.0, 73.0, 10.5, 27.0),  # poomukham roof (14 Dec 2026): a low hip, sloping east, north and south, its west end against the house; a small gablet at the top of its east hip, centred on the main door (y 18.75)
    "porch_gablet": 0.0,   # poomukham roof: a plain hip, no gablet or kalasham (15 Dec 2026, after a photo of a Kerala house); a value here would add a jali gablet this high
    "wing": (61.0, 69.0, 1.0, 10.5),    # kitchen front: a single-slope (lean-to) roof falling east to the road from the house, eaves level with the poomukham's; its north edge runs on under the poomukham roof to a diagonal valley
    "wing_pitch": 25,    # degrees: the lowest comfortable pitch for clay tiles on a membrane; its high edge meets the theatre's east wall about 2'-10" above the upstairs floor, under the window W60
    "gablet": 3.5,        # Kerala gablet at both hip ends of the main roof: a jali triangle this high under the ridge lets the hot roof air out
    "chaipu": [(10.0, 61.0, 1.0, 3.0, "S"), (10.0, 12.0, 1.0, 25.375, "W")],  # low lean-to roofs on the south and west walls, eaves level with the front roofs
    "gable_lift": 0.24,   # gable eaves sit just above a plain eave line at ground-floor wall top
    "downpipes": [(10.0, 1.0), (38.0, 1.0), (69.0, 1.0), (69.0, 10.5), (10.5, 26.4), (38.0, 26.4), (73.0, 26.9)],  # (69, 10.5): where the gable meets the wing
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
    ("HERBS", "Kitchen garden (permaculture zone 1) south of the forecourt, a few steps from the kitchen: daily greens (gongura, thotakura, palak, methi) in a mulched bed beside the two coconut palms, round a herb spiral", "rect", (69.5, 81.5, 1.0, 10.0)),
    ("SPIRAL", "Herb spiral, 5 ft across and 3 ft high, laterite rubble and soil: curry leaf, mint, coriander, tulsi, lemongrass, chilli (dry-loving herbs at the top, mint at the wet foot)", "circle", (72.0, 5.8, 2.2)),
    ("BANANA", "Banana circle on the kitchen's grey water (a grease trap, then a pipe to a 3 ft mulch pit filled with straw and leaves): banana, papaya and colocasia round it; no septic effluent", "circle", (86.0, 8.6, 2.8)),
    ("GUILD", "Fruit guilds (permaculture zone 2) south of the car porch: guava, sapota, lemon, pomegranate, custard apple and a drumstick tree, each ringed with pigeon pea, chilli and brinjal, sweet potato or pumpkin as ground cover and turmeric and ginger in the shade; mulched and on drip; the plot centre (about x 97, y 16) is left as an open clearing (vastu); no big-rooted trees (mango, jamun) near the house or the septic tank", "rect", (91.5, 109.0, 1.0, 19.0)),
    ("VEG", "Vegetable garden (permaculture zone 2) on the sunny south side: raised beds 4 ft wide on 6 ft centres with 2 ft paths, built up with compost, red soil and sand over the black cotton soil (never dug in), a thick straw mulch and drip lines fed from the sump (roof rain); crops rotated (tomato, okra, beans, onion, greens); a 35-50% shade net on GI hoops over the beds in April-May; a row of fruit trees along the drive to the north", "rect", (110.0, 135.0, 1.0, 20.0)),
    ("COMPOST", "Two compost pits, shaded by the fruit guilds, south of the car porch: kitchen scraps, leaves and the living-fence cuttings go back to the beds", "rect", (102.0, 105.0, 2.0, 5.5)),
    ("WORM", "Worm bin (vermicompost), shaded, beside the compost pits", "rect", (105.5, 108.0, 2.0, 4.5)),
    ("FENCE", "Living fence along the south boundary inside the compound wall: gliricidia and pigeon pea, cut back three or four times a year and the cuttings dropped on the beds as mulch and nitrogen; shelters the beds from the hot west wind", "rect", (69.5, 135.5, 0.2, 0.9)),
    ("WORKSHOP", "Carpentry workshop 16 x 12 ft, built cheap and demountable: bolted steel frame (galvanised SHS posts on pad footings with anchor bolts), precast RCC post-and-panel walls (the compound-wall system: panels lift out), an insulated metal sandwich roof screwed to steel purlins, a PCC floor on compacted fill; every part unbolts or lifts out for reuse; 3-phase power on a surface-run sub-board, 8 ft double doors on the steel frame, dust extraction, a lockable timber store at the west end", "rect", (136.0, 152.0, 1.0, 13.0)),
    ("WVERANDAH", "Covered work verandah 16 x 4 ft on the north side facing the drive, for unloading and working timber; the roof sheet carried on to extra steel posts, a paver floor (lifts out)", "rect", (136.0, 152.0, 13.0, 17.0)),
    ("SUMP", "Sump in the north-east quadrant beside the drive (tanker access from the drive), filled from the road main", "rect", (154.5, 159.5, 19.5, 24.5)),
    ("BORE", "Borewell (if any), north-east quadrant beside the drive, about 60 ft from the soak pit", "circle", (153.0, 25.8, 0.5)),
    ("SHOPS", "Two small rental shops on the road front south of the gate (the south-east), built cheap and demountable (bolted steel frame, precast post-and-panel walls, an insulated sheet roof); they face the road directly and their rear doors open to the yard they share with the workshop; own meters; the toilet is shared with the workshop", "rect", (159.5, 176.0, 0.5, 25.6)),
    ("SHOP1", "Rental shop 1, 12 x 14'-6\", a rolling shutter bolted to the steel frame under a 1'-6\" sheet canopy, a rear door to the work yard", "rect", (160.0, 174.5, 1.0, 13.0)),
    ("SHOP2", "Rental shop 2, 12 x 14'-6\", a rolling shutter bolted to the steel frame under a 1'-6\" sheet canopy, a rear door to the work yard", "rect", (160.0, 174.5, 13.0, 25.0)),
    ("SITEWC", "Shared toilet for the workshop and the shops: a ready-made FRP cabin (WC and basin) in the yard between them, door to the north (the drive side); a sealed pipe to the main septic tank; it lifts out for reuse", "rect", (153.0, 157.5, 6.0, 11.0)),
    ("STEPS", "Entrance steps (3 even risers of 7-1/3 in), between the pillars, SS handrails both sides; they flare out: the top step 3'-7\" between the pillars, the next 5 ft, the bottom step 6 ft wide in flamed granite, a welcoming spread at the foot", "rect", (71.375, 73.0, 16.95, 20.55)),
    ("STEPB", "Bottom step, 6 ft wide (the steps flare out from the pillars)", "rect", (72.2, 73.8, 15.75, 21.75)),
    ("CHEEK1", "Brick cheek wall beside the steps, 1'-6\" high with a thick black granite top: a place for a nilavilakku or an urli of flowers", "rect", (72.2, 73.8, 14.35, 15.75)),
    ("CHEEK2", "Brick cheek wall beside the steps (as the south one)", "rect", (72.2, 73.8, 21.75, 23.15)),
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
    ("D01", "Y", 63, 16.75, 20.75, -1, "Main entrance, 4 ft (on the entry axis y 18.75: gable, door, steps, path, tulsi and gate on one line); a 2 in bevelled teak threshold, the only level change from the verandah into the house", "Teak panelled, double leaf, jali panel above: the widest and tallest threshold in the house"),
    ("D57", "X", 3, 53.45, 55.95, -1, "Kitchen garden door to the wash deck in the south walkway (opens outward and folds flat against the outside wall to the west, so nothing swings inside the kitchen); one 6 in step down to the deck, a grab bar on the outside jamb", "Steel, lockable, security hinges with hinge bolts (cannot be lifted off from outside), glazed upper half behind a grille, louvred lower panel"),
    ("D02", "Y", 34.5, 15.55, 18.05, -1, "Guest room / den (from the stair hall), 2'-6\" (the most the wall gives between the partition and the column C14; still passes a walker)", "Flush, teak veneer"),
    ("D04", "Y", 34.5, 12.15, 15.15, -1, "Master bedroom (from the stair hall, beside the dining), 3 ft for a walker or wheelchair later; it opens into the master entry, which runs west past the bath into the bedroom", "Flush, teak veneer"),
    ("D45", "Y", 12, 10.4, 12.9, 1, "Garden door from the master bedroom onto the engawa deck (opens inward), in the middle of the west wall (vastu: the good west padas, to confirm); one 6 in step down to the deck, a grab bar on the outside jamb", "Teak frame, solid lower half, small glazed upper panel under the pergola's shade, steel grille shutter outside, a good lock"),
    ("D42", "Y", 28, 8.4, 11.2, -1, "Master bath (from the bedroom, 2'-9\", opens outward into the bedroom so a fall behind it never blocks it)", "Flush, waterproof (WPC/FRP), lift-off hinges, emergency-release lock"),
    ("D08", "X", 18, 35.1, 37.6, 1, "Powder room (from the stair hall, opens inward; the first view is the basin and mirror, the WC behind the open leaf)", "Flush, waterproof (WPC/FRP), door closer"),
    ("D07", "Y", 18.5, 18.9, 21.4, -1, "Guest bath (from the den, 2'-6\", opens inward on lift-off hinges)", "Flush, waterproof (WPC/FRP)"),
    ("D11", "Y", 59, 21.55, 24.35, 1, "Pooja (north-east corner of the living); the carved shutters fold flat against the side walls, so the altar keeps about 2 ft clear in front for the lamp", "Carved teak, bi-fold double leaf (opens inward and folds back in two; faces west, family faces east)"),
    ("D17", "Y", 53, 9.0, 11.75, 1, "Kitchen entry from the dining, 2'-9\" (the kitchen no longer opens to the living: the sofa backs onto that wall); opens into the kitchen's west aisle", "Teak frame, reeded-glass panel, closer: shut while frying"),
]
# Vents above inner doors (7'-6" to 9'-0", above the lintel band): air moves between rooms with doors shut
TRANSOM_TYPES = {
    "jali": "Teak jali vent in a frame: air passes freely (rooms with no sound-privacy need)",
    "jali_closable": "Teak jali with a sliding timber shutter on the room side: open for air, shut for sound privacy",
    "louvre": "Fixed louvres angled down: air for the exhaust fan, no view in",
    "glazed": "Top-hung glazed vent with seals: open for air, closed for calls",
}
TRANSOMS = {"D50": "jali_closable", "D11": "jali", "D01": "jali", "D02": "jali_closable", "D42": "louvre", "D04": "jali_closable", "D07": "louvre", "D08": "louvre",
            "D31": "jali_closable", "D35": "jali_closable", "D39": "louvre"}  # rooms breathe into the stair well with doors shut
HINGE_AT_END = set()  # doors hinged at their far (e) jamb
TRANSOM_LABELS = {"jali": "Open jali", "jali_closable": "Closable jali", "louvre": "Louvres", "glazed": "Sealed glazed flap"}
TRANSOM_Z = (7.5, 9.0)  # sill and head above the floor

# Windows: id, axis, c, s, e, sill, head, room, type (sill and head above the floor the window serves)
WINDOWS = [
    ("W02", "X", 3, 31.25, 33.25, 5, 7, "Master bath", "Frosted casement, top-hung vent (2 ft bath window, centred under Bath 2's window above)"),
    ("W04", "X", 25, 19.75, 25.75, 3, 7, "Guest room / den", "Teak casement, glazed (6 ft), fixed jali on the lower 2 ft (privacy from the neighbour 2 ft away), hood above; centred over the sofa-bed"),
    ("W05", "X", 3, 36.25, 40.25, 6.5, 9.0, "Stair", "Teak jali window over the half landing (sill 1'-6\" above it) with glazed shutters behind the jali and a deep teak sill for a plant and a lamp: the jali screens the neighbour and the sun, lets the air through and is the guard (openings 100 mm or less), so nobody can climb out; no seat here, the landing stays its full 3'-6\" clear; centred on the stair; the clerestory W33 stacks above"),
    ("W10", "Y", 42, 8.0, 11.6, 1, 9.3, "Stair", "Timber jali screen between the stair and the dining, up to the slab (borrowed light, air into the stair chimney); openings 100 mm or less and built to guard strength beside the flight"),
    ("W11", "X", 3, 42.7, 45.3, 3, 7, "Dining wash alcove", "Timber jali + glazed shutters (2'-7\" room window) centred on the alcove: daylight for the dining"),
    ("W48", "X", 3, 14.5, 17.5, 3, 7, "Master bedroom", "Timber jali + glazed shutters, 3 ft, west of the bed head, frosted lower 2 ft (the service walkway and neighbour are close)"),
    ("W49", "X", 3, 24.4, 27.4, 3, 7, "Master bedroom", "Timber jali + glazed shutters, 3 ft, east of the bed head, frosted lower 2 ft"),
    ("W59", "Y", 12, 5.5, 9.5, 7.5, 9.0, "Master bedroom", "High louvred teak jali vent, 4 ft, over the wardrobe under the shaded west chaipu: hot air out, and with the south windows open the room cross-ventilates; insect mesh, a closable glazed shutter for the monsoon"),
    ("W12", "X", 3, 46.6, 50.6, 3, 7, "Dining", "Timber jali + glazed shutters (4 ft): the dining's own south light, over the passage along the south wall"),
    ("W07", "X", 3, 56.4, 60.6, 3.5, 7, "Kitchen", "Timber jali + glazed shutters (4'-2\", clear of the kitchen door and of the terrace post over x 61; the sink centred under it); (its planter grille dropped: it pinched the service walkway) kitchen herbs (curry leaf, coriander, mint, chilli), kept shallow for the side passage"),
    ("W08", "Y", 67, 10.1, 12.0, 3.5, 7, "Kitchen", "Window over the counter looking east over the forecourt to the path from the car porch, so whoever is in the kitchen sees who arrives; teak casement, glazed, jali shutters; the exhaust fan in a louvred transom above it"),
    ("W09", "X", 25, 42.4, 48.4, 3, 7, "Living", "Teak casement, glazed (6 ft), fixed jali on the lower 2 ft (privacy from the neighbour), hood above; over the diwan at the living's west end (it swapped places with the TV)"),
    ("W43", "X", 25, 13.0, 15.0, 5, 7, "Guest bath", "Frosted casement, top-hung vent"),
    ("W61", "X", 25, 28.6, 31.1, 3, 7, "Guest room / den", "Teak casement, glazed (2'-6\"), fixed jali on the lower 2 ft: light for the den's east end, centred over the low bookshelf (clear of the wardrobe)"),
    ("W51", "X", 25, 37.5, 39.1, 5, 7, "Powder room", "Frosted casement, top-hung vent, beside the mirror (side light on the face)"),
    ("W44", "Y", 53, 5.6, 8.6, 3.0, 7, "Kitchen / dining", "Opening (3 ft, beside the kitchen door) between the kitchen and the dining at counter height, glazed sliding shutters up to the lintel: the kitchen borrows the dining's light and the view through to the living; close the shutters while frying"),
    ("W17", "Y", 63, 21.6, 24.4, 7.5, 8.75, "Pooja", "High vent above the mandapam (lamp smoke out at the ceiling), jali + glazed flap"),
    ("W50", "X", 3, 56.4, 60.6, 7.5, 9.0, "Kitchen", "High jali ventilator above the window W07 (hot air out under the ceiling)"),
    ("W46", "Y", 63, 14.3, 16.3, 4.5, 7, "Genkan", "Timber jali + glazed shutters over the shoe bench (light from the poomukham)"),
    ("W47", "X", 25, 51.7, 55.7, 7.5, 9.0, "Living", "Glazed clerestory over the TV, top-hung: sky light above the neighbour's wall, hot air out under the slab (above the screen, so no glare on it)"),
]
OTHER_OPENINGS = [
    ("GV1", "Teak-boarded gable face with a 4 ft timber jali panel centred over the main door: vents the roof space over the verandah"),
]
PILLARS = [(70.4, 12.95), (70.4, 16.5), (70.4, 21.0), (70.4, 24.4)]  # timber verandah pillars on the plinth beam PB19 (not RCC columns; see COLUMNS); on the entry axis y 18.75; the north edge spans to the wall on a teak beam (room for the swing)

# Furniture: id, room, item, x1, x2, y1, y2, qty, material / spec, shape ("rect"|"circle"|"wc"|"glass")
FURNITURE = [
    ("F10", "Master bedroom", "King bed 6' x 6'6\" + headboard, head to the south wall between two windows (true south-west; stacked under Bedroom 2's bed)", 18.0, 24.0, 3.4, 9.9, 1, "Teak, head to south", "rect"),
    ("F12", "Master bath", "WC (EWC) on the x 34.5 wet wall, south of the basin, on the mirror's own wall so it is never reflected; about 19 in from its centre to the half wall", 32.9, 34.5, 7.45, 8.65, 1, "Wall-hung, concealed cistern", "wc"),
    ("F13", "Master bath", "Half wall beside the WC and the shower bench, 2'-6\" long and 3'-6\" high: 3 in solid block, tiled both sides, a 4 in granite ledge on top for shampoo, soap and the mug; clear 8 mm glass above it to 6'-6\" keeps the spray off the WC. On the old glass line, so the shower keeps about 2'-9\" clear depth", 31.7, 34.2, 6.1, 6.43, 1, "Solid block, tiles, granite ledge, toughened glass above", "rect"),
    ("F169", "Master bath", "Full-height clear glass panel continuing the half wall's line to the west, the shower open beyond it at its west end; a linear drain along the south wall", 30.3, 31.7, 6.25, 6.4, 1, "8 mm toughened glass", "glass"),
    ("F14", "Master bath", "Wash basin on the east wall, straight opposite the door (the first thing you see), mirror cabinet recessed 4 in into the wet wall above with a light over it", 33.8, 34.5, 9.05, 10.55, 1, "Wall-hung", "rect"),
    ("F19", "Master bedroom", "Dressing table with a mirror and drawers on the east wall, beside the dressing bay", 27.1, 27.75, 4.5, 7.0, 1, "Teak", "rect"),
    ("F11", "Master bedroom", "Floating bedside shelf with a drawer, reading light and charging point above (against the south wall)", 17.0, 18.0, 3.4, 4.4, 2, "Teak, wall-hung", "rect"),
    ("F06", "Master bedroom", "Built-in wardrobe 6 ft along the west wall, south of the garden door, 7'-4\" high with sliding shutters (no lofts, so the high west vent W59 above it stays open to the room)", 12.4, 14.4, 4.0, 10.0, 1, "Ply + laminate, sliding shutters", "rect"),
    ("F16", "Powder room", "WC (EWC) on the west wet wall just past the door leaf's swing (screened from the stair hall by the open leaf), 2 ft clear of the basin, back to back with the guest bath", 34.8, 36.4, 20.6, 21.8, 1, "Wall-hung on the wet wall, concealed cistern", "wc"),
    ("F17", "Powder room", "Wash basin on the north wall straight opposite the door, a mirror and a feature tile panel above it, the window beside it lighting your face", 35.65, 37.15, 23.95, 24.6, 1, "Wall-hung", "rect"),
    ("F20", "Guest room / den", "Daybed 6 x 2'-6\" under the north window W04 with bolsters (the parents' sit and a single guest bed), facing the TV; extra bedding in the wardrobe", 19.75, 25.75, 22.1, 24.6, 1, "Teak frame, cotton mattress, bolsters", "rect"),
    ("F167", "Guest room / den", "Side table at the daybed's west end", 18.8, 19.65, 23.6, 24.5, 1, "Teak", "rect"),
    ("F168", "Guest room / den", "Side table at the daybed's east end, the lamp on it", 25.85, 26.75, 23.6, 24.5, 1, "Teak", "rect"),
    ("F23", "Guest room / den", "43 in TV wall-hung on the plain master / den wall, a slim floating console below it (no cupboards around it)", 21.0, 24.5, 15.55, 16.3, 1, "Teak veneer, cable conduit to the TV point", "rect"),
    ("F117", "Guest room / den", "Guests' hanging wardrobe 2 ft deep on the east wall (back to the powder room), where the old guest bath was", 32.4, 34.2, 19.0, 23.6, 1, "Ply + laminate, teak veneer shutters", "rect"),
    ("F160", "Master wardrobe alcove", "Full-height wardrobe 5'-10\" wide, 2 ft deep, filling the alcove: its shutters flush with the master's north wall; hanging and shelves to 7 ft, a loft above to the ceiling (no vent over this one); with the west wall's 6 ft, about 12 ft of wardrobe", 12.4, 18.25, 15.15, 17.15, 1, "Ply + laminate, teak veneer sliding shutters, loft shutters above", "rect"),
    ("F158", "Guest room / den", "Low bookshelf along the north wall; its west end boxes in the duct that takes the upstairs toilet's soil pipe and shower drain straight out to the north soil line", 28.4, 31.3, 23.9, 24.6, 1, "Teak, the duct box in plastered brick behind a removable panel", "rect"),
    ("F57", "Stair and passage", "Cupboard under the upper flight where it rises above 7 ft (DB, inverter, brooms), doors facing the stair hall", 34.7, 37.8, 9.6, 12.15, 1, "Ply + laminate, ventilated", "rect"),
    ("F58", "Stair and passage", "Low store under the half landing (about 4'-3\" clear) for grain bins and festival vessels, reached from the stair side", 34.8, 41.7, 3.4, 6.2, 1, "Ply + laminate", "rect"),
    ("F48", "Guest bath", "WC (EWC) in the north-east corner on the north wall (you sit facing south), out of the door's line and out of the mirror's view", 16.3, 17.5, 23.0, 24.6, 1, "Wall-hung, concealed cistern", "wc"),
    ("F49", "Guest bath", "Wash basin on the west wall, straight opposite the door, a mirror cabinet recessed into the wall above with a light over it", 12.0, 12.7, 19.4, 20.9, 1, "Wall-hung", "rect"),
    ("F50", "Guest bath", "Fixed glass panel of the walk-in shower (open at its east end): leaves 2 ft clear in front of the WC", 12.3, 14.5, 21.4, 21.55, 1, "8 mm toughened glass", "glass"),
    ("F24", "Dining", "Dining table 6 x 3 ft toward the stair wall (1'-6\" from it), leaving 3'-6\" clear in front of the kitchen door, set 6 in north of centre so the south chairs clear the water counter; 6 chairs with backs daily; extends to about 8 ft for festivals", 43.5, 49.5, 7.5, 10.5, 1, "Teak, extending", "rect"),
    ("F130", "Dining", "Dining chair with a back and arms, seat 18 in high (easy to sit down and get up for the elders)", 43.8, 45.2, 6.0, 7.4, 1, "Teak, woven cane seat", "rect"),
    ("F131", "Dining", "Dining chair with a back", 45.8, 47.2, 6.0, 7.4, 1, "Teak, woven cane seat", "rect"),
    ("F132", "Dining", "Dining chair with a back", 47.8, 49.2, 6.0, 7.4, 1, "Teak, woven cane seat", "rect"),
    ("F133", "Dining", "Dining chair with a back and arms", 43.8, 45.2, 10.6, 12.0, 1, "Teak, woven cane seat", "rect"),
    ("F134", "Dining", "Dining chair with a back", 45.8, 47.2, 10.6, 12.0, 1, "Teak, woven cane seat", "rect"),
    ("F135", "Dining", "Dining chair with a back", 47.8, 49.2, 10.6, 12.0, 1, "Teak, woven cane seat", "rect"),
    ("F33", "Dining", "Granite ledge 9 in deep the width of the kitchen opening (dining side), for serving and a morning cup", 52.0, 52.75, 5.6, 8.6, 1, "Granite top on brackets", "rect"),
    ("F44", "Dining", "Water and crockery counter 1'-3\" deep, freestanding against the south wall under the window: granite top, glass-door crockery cupboard below (teak frames, two doors); the RO purifier on the wall at its east end", 42.3, 45.8, 3.375, 4.625, 1, "Granite top, teak + glass doors", "rect"),
    ("F166", "Dining", "RO purifier, wall-hung on the solid pier east of the window above the counter's east end, its tap over the granite (filters reachable standing)", 45.3, 46.1, 3.375, 3.85, 1, "Wall-mounted RO + UV unit", "rect"),
    ("F21", "Dining", "Hand-wash basin with a mirror above, on the south wall's solid pier east of the dining window, reached along the passage behind the south chairs", 51.25, 52.65, 3.4, 4.1, 1, "Wall-hung, ceramic", "rect"),
    ("F112", "Kitchen", "LPG cylinder cage against the south boundary wall just past the kitchen's south-east corner, at the corner of the kitchen garden (main + spare upright, louvred teak front, shaded, locked): a fixed copper line along the wall and in through the kitchen's south wall to the hob, with an isolation valve at the counter; off the road-facing kitchen wall, delivery without entering the house", 69.7, 71.9, 0.35, 1.75, 1, "Teak-louvred cage on a raised stone plinth", "rect"),
    ("F31", "Back garden", "Pulley clothes line: three lines along the shaded pergola, lowered and raised from the laundry platform with a rope cleat, so clothes are hung standing on the platform without going down the steps (the 6 ft back garden has no room for a rotary airer)", 9.7, 10.3, 5.0, 21.8, 1, "SS wire, teak pulleys on the pergola", "glass"),
    ("F129", "Back garden", "Back laundry: a front-loading washer in a teak-louvred cabinet on the raised laundry platform against the west wall, under the chaipu; reached from the master bedroom's garden door along the engawa on one level", 9.8, 11.55, 23.0, 25.0, 1, "Teak louvres, SS legs", "rect"),
    ("F124", "Dining", "Pocket garden (tsuboniwa) in the south walkway outside the alcove window W11: an 8 in bed of ferns and moss stones against the lime-washed compound wall, a small stone lantern and a water bowl, an uplight; it stops short of the wet-area steps so the walkway keeps about 1'-9\" clear", 40.4, 46.0, 0.1, 0.8, 1, "Laterite edging, ferns, stone lantern", "rect"),
    ("F123", "Kitchen", "Garden rinse shower in the kitchen garden against the south boundary wall (off the road-facing kitchen wall): a stone platform with a slatted teak duckboard, a hand shower and tap on a teak post, hooks for towels and garden hats, a bamboo screen on its open sides; wash off garden or workshop dirt before going in; its water goes to the banana circle", 76.0, 77.8, 0.4, 2.2, 1, "Granite platform, teak duckboard, bamboo screen", "rect"),
    ("F34", "Kitchen", "L-counter, south run: prep sink centred under the window W07, a 5 ft clear prep run from the sink to the corner unit, deep drawers for vessels (stops clear of the garden door D57)", 56.1, 64.6, 3.4, 5.4, 1, "Granite top, ply carcass", "rect"),
    ("F60", "Kitchen", "Utensil rail with hooks beside the hob (ladles, tongs, strainers)", 66.45, 66.6, 5.6, 6.9, 1, "SS rail and S-hooks", "glass"),
    ("F35", "Kitchen", "L-counter, east run (hob centred at y 8.6 on solid wall, about 2 ft of landing each side; pull-out masala drawer beside the hob)", 64.6, 66.6, 5.4, 11.9, 1, "Granite top, cook faces east", "rect"),
    ("F68", "Kitchen", "Full-height corner unit in the south-east corner (pull-out larder; no blind corner)", 64.6, 66.6, 3.4, 5.4, 1, "Ply + laminate, full height", "rect"),
    ("F65", "Kitchen", "Prep sink, one deep 24 x 18 in bowl, drainboard on its east side, centred under the window", 57.6, 59.4, 3.6, 5.2, 1, "SS 304, under-mount", "rect"),
    ("F37", "Kitchen", "Tall pantry unit 1'-11\" on the north wall east of the fridge, microwave inside, pull-outs (tall storage away from the hob)", 58.7, 60.6, 11.6, 13.6, 1, "Ply + laminate, full height, pull-outs", "rect"),
    ("F115", "Kitchen", "Counter return on the north wall east of the pantry, 4 ft: the landing north of the hob and a place for the mixer and wet grinder", 60.65, 64.6, 10.1, 12.1, 1, "Granite top on a ply base", "rect"),
    ("F36", "Kitchen", "Refrigerator on the deeper north wall west of the pantry", 56.2, 58.7, 11.6, 13.6, 1, "Double-door, 2'6\" wide", "rect"),
    ("F53", "Living", "Floating TV console 4'-7\" x 1'-4\" wall-hung at 1'-3\" on the north wall opposite the sofa, under the clerestory, clear of the space in front of the pooja (set-top box and router inside, the floor below clear); 55 in TV above it, seen from the sofa about 7 ft away", 51.4, 56.0, 23.3, 24.6, 1, "Teak veneer, wall-hung", "rect"),
    ("F38", "Living", "Sofa 5' (2-3 seats) backed onto the kitchen wall (where the kitchen's living door was), facing north to the TV; the genkan just to its right, so whoever sits sees who comes in; the way from the main door to the dining and the bedrooms passes north and west of it, clear of chairs", 52.2, 57.2, 14.3, 16.9, 1, "Teak frame, cotton cushions", "rect"),
    ("F39", "Living", "Side table at the sofa's west end, 1 ft square, the reading lamp on it (no coffee table: the floor in front of the sofa stays open for whoever walks in from the genkan)", 51.0, 52.0, 14.6, 15.6, 1, "Teak", "rect"),
    ("F165", "Living", "Side table at the sofa's east end, for tea and the remote, beside the genkan step", 57.3, 58.1, 14.6, 15.4, 1, "Teak", "rect"),
    ("F114", "Living", "Built-in teak diwan 4'-10\" with storage under the north window, facing the room and the entrance (bolsters, floor mats for festival overflow seating); 1'-6\" clear of the pooja wall", 43.0, 47.8, 23.1, 24.6, 1, "Teak, cushions, storage below", "rect"),
    ("F141", "Reading nook", "Reading and music nook: a floor-to-ceiling teak bookshelf 2'-6\" wide and 1'-4\" deep in the north half of the bay's back wall: books and the radio on the lower shelves, a brass lamp, vases and a plant on the upper ones; the south half of the wall left plain", 39.75, 41.05, 22.1, 24.6, 1, "Teak, open shelves", "rect"),
    ("F59", "Reading nook", "Large framed art piece, 3'-3\" wide x 4 ft high (a Kerala mural print or a family photograph), on the nook's back wall where you look as you come in through the main door, hung 3 ft above the floor, a brass picture light above it", 39.71, 39.86, 18.3, 21.6, 1, "Teak frame, canvas or print under glass", "rect"),
    ("F138", "Genkan (shoe-off foyer)", "Agari-kamachi line: a 4 in teak strip set flush in the floor along the genkan's west edge (kitchen wall to pooja wall) where the darker stone meets the living floor; it marks where shoes come off, with no step to trip on", 58.85, 59.35, 14.2, 20.9, 1, "Solid teak, oiled, flush", "rect"),
    ("F139", "Genkan (shoe-off foyer)", "Low shoe cabinet (getabako) 2'-6\" high along the kitchen wall, louvred doors; its granite top holds keys and a small vase, so the wall on your left stays open above waist height", 59.4, 62.6, 14.2, 15.4, 1, "Teak, louvred, granite top", "rect"),
    ("F140", "Genkan (shoe-off foyer)", "Grab post at the north end of the step, by the pooja corner: a slim teak post with a brass hand ring, to steady yourself stepping up or sitting down on the edge", 58.95, 59.25, 20.45, 20.75, 1, "Teak, brass ring", "rect"),
    ("F120", "Genkan (shoe-off foyer)", "Display niche (tokonoma) against the pooja's south wall, the first thing beside you as you step in: a low teak plinth 9 in high with a brass uruli of water and floating flowers, one seasonal object, a hidden picture light above; NE of the house, so water here suits vastu", 59.4, 60.9, 20.0, 21.0, 1, "Teak plinth, brass uruli", "rect"),
    ("F26", "Pooja", "Pooja mandapam on the east wall (idols face west; family faces east)", 62.0, 62.6, 21.6, 24.4, 1, "Carved teak", "rect"),
    ("F41", "Poomukham (verandah)", "Oonjal (swing) 3'6\", north side of the verandah, hung from the mid beam, in the middle of the north half: its arc clear of the entrance walk, the wall and the charupadi", 64.6, 67.9, 22.2, 23.7, 1, "Teak, chains to beam", "rect"),
    ("F118", "Poomukham (verandah)", "Louvred guest-shoe cabinet 3 ft high on the verandah side of the genkan wall, under W46", 63.4, 64.6, 12.9, 16.3, 1, "Teak, louvred", "rect"),
    ("F121", "Poomukham (verandah)", "Kolam stone at the main door: a smooth flamed-granite slab set flush in the verandah floor in front of the door, for the morning kolam", 63.4, 65.2, 17.25, 20.25, 1, "Black granite, honed, flush", "rect"),
    ("F122", "Poomukham (verandah)", "Stone lamp pedestal 2'-6\" high beside the door's north jamb for the nilavilakku, lit at dusk (sandhya deepam), facing east to the road", 63.4, 64.0, 20.95, 21.55, 1, "Granite, brass nilavilakku", "rect"),
    ("F125", "Poomukham (verandah)", "Rain-chain basin: a copper rain chain from the gutter outlet into a granite basin of pebbles at the north-east corner (you see and hear the rain); the basin overflows into the rain line to the sump", 72.5, 73.5, 26.0, 27.0, 1, "Copper chain, granite basin", "rect"),
    ("F126", "Poomukham (verandah)", "Rain-chain basin at the valley outlet south of the poomukham, in view from the chairs; overflows into the rain line", 70.5, 71.5, 10.0, 11.0, 1, "Copper chain, granite basin", "rect"),
    ("F149", "Poomukham (verandah)", "Cane easy chair with a high back and arms (easy to get up from), facing the other across a side table: the parents' daily sit-out, in the shade, looking out to the forecourt and the gate", 64.8, 66.4, 12.9, 14.6, 1, "Cane on a teak frame, cushion", "rect"),
    ("F150", "Poomukham (verandah)", "Small teak side table for tea and the newspaper", 66.5, 67.3, 13.2, 14.2, 1, "Teak", "rect"),
    ("F151", "Poomukham (verandah)", "Second cane easy chair, facing the first", 67.4, 69.0, 12.9, 14.6, 1, "Cane on a teak frame, cushion", "rect"),
    ("F152", "Master bath", "Grab bars, SS 304 knurled 32 mm, screwed into hardwood blocking set in the AAC before plaster: an L-bar beside the WC, a vertical bar at the shower entry and a horizontal bar beside the shower bench at 2'-9\"", 34.35, 34.5, 6.6, 8.85, 1, "SS 304", "glass"),
    ("F153", "Master bath", "Fixed shower bench 1'-6\" high, 1'-2\" deep, 2'-6\" long at the shower's east end, granite-topped masonry, under the mixer with the hand shower on a slide bar beside it (wash sitting down, the ledge within reach)", 33.0, 34.2, 3.4, 5.9, 1, "Brick, granite top, tiled face", "rect"),
    ("F170", "Master bath", "Shower niche beside the mixer on the east wet wall, 12 in wide x 1 ft high at 4'-6\" to 5'-6\" (at hand standing, above the head when seated), 3 1/2 in deep, granite sill sloped to drain, tiled to match. The mixer's hot, cold and shower-head pipes run south of the mixer or below the niche, never through it; a small precast lintel (or bed-joint mesh) over it in the AAC", 34.06, 34.21, 5.0, 6.0, 1, "Tiles, granite sill, waterproofed", "rect"),
    ("F171", "Master bath", "Shower niche on the south wall beside the corner column, about 1'-2\" of solid wall left to the window, 14 in wide x 1'-6\" high at 3 ft to 4'-6\", with a glass shelf in the middle (two rows of bottles), 3 1/2 in deep in the 9 in wall, fully waterproofed; granite sill sloped to drain; a small precast lintel over it", 28.9, 30.1, 3.375, 3.525, 1, "Tiles, granite sill, glass shelf, waterproofed", "rect"),
    ("F154", "Guest bath", "Grab bars (as the master bath): an L-bar beside the WC and a bar in the shower; a fold-down shower seat and a hand shower on a slide bar", 17.95, 18.1, 22.4, 24.6, 1, "SS 304", "glass"),
    ("F155", "Powder room", "Grab bar beside the WC, on blocking", 34.9, 35.05, 22.0, 24.0, 1, "SS 304", "glass"),
    ("F69", "Poomukham (verandah)", "Charupadi: built-in teak seat with a sloping backrest between the pillars, north of the steps", 69.6, 70.9, 21.45, 23.95, 1, "Laterite base, teak seat and backrest", "rect"),
]
# extra placements (same item, additional copies drawn on plan)
EXTRA_DRAW = [("F11", 24.0, 25.0, 3.4, 4.4)]

# ---------- first floor: rooms over the back half, a covered terrace over the front half ----------
ROOMS_F1 = [
    ("R31", "Bedroom 2", 12, 28, 3, 15, "Upper suite"),
    ("R33", "Bedroom 2 bath", 12, 20.5, 15, 25, "Upper suite"),
    ("R45", "Walk-in wardrobe", 20.5, 28, 15, 25, "Upper suite"),
    ("R46", "Store room", 28, 34.5, 3, 11.5, "Service"),
    ("R34", "Lobby", 28, 34.5, 11.5, 18, "Circulation"),
    ("R39", "Upper toilet", 28, 34.5, 18, 25, "Service"),
    ("R41", "Stair head", 34.5, 49, 12.33, 14, "Circulation"),
    ("R44", "Upstairs living", 34.5, 49, 14, 25, "Family"),
    ("R37", "Covered terrace", 49, 61, 14, 25, "Terrace"),
    ("R49", "Covered terrace south strip", 49, 61, 12.33, 14, "Terrace"),
    ("R36", "Theatre + work room", 42, 61, 3, 12.33, "Family"),
]
WALLS_F1 = [
    ("X", 3, 12, 42), ("X", 3, 42, 61), ("X", 25, 12, 49), ("Y", 12, 3, 25), ("Y", 42, 3, 12.33), ("Y", 61, 3, 12.33), ("X", 12.33, 42, 61), ("X", 12.33, 38, 42), ("Y", 49, 12.33, 25),
    ("X", 15, 12, 20.5), ("X", 15, 20.5, 28), ("Y", 20.5, 15, 25), ("Y", 28, 3, 18), ("Y", 28, 18, 25), ("X", 12.33, 34.5, 38),
    ("X", 11.5, 28, 34.5), ("Y", 34.5, 3, 11.5), ("X", 18, 28, 34.5), ("Y", 34.5, 18, 25),
]
EXTERIOR_F1 = {("X", 3), ("Y", 12), ("X", 25), ("Y", 61), ("Y", 49)}
# Theatre sound: its wall to the living and the terrace is 9 in thick; its wall to the stair well is lined on the theatre side
EXTRA_EXT_WALLS_F1 = {("X", 12.33, 42, 61)}
WET_WALLS_F1 = {("X", 15, 12, 20.5), ("Y", 20.5, 15, 25), ("Y", 28, 18, 25), ("X", 18, 28, 34.5), ("Y", 34.5, 18, 25)}
# Railings at the first floor (axis, c, s, e): open sides of the terrace and balcony, edge of the stair well. 4'-0" (1.2 m) high,
# vertical bars or balusters with gaps of 100 mm or less, no horizontal footholds, bottom gap 50 mm or less; nothing to climb on placed against them.
RAIL_H = 4.0
RAILS_F1 = [("Y", 34.5, 11.5, 12.33),
            ("X", 25, 49, 61), ("Y", 61, 12.33, 16.0), ("Y", 61, 16.0, 25)]
# Terrace sides that face the neighbours a few feet away: closed teak jali parapets 4'-0" high on a steel core (privacy, breeze), jali openings 100 mm or less, not open balusters.
# The road side stays an open railing behind the poomukham roof.
JALI_RAILS = {("X", 3), ("X", 25), ("Y", 61, 12.33)}  # (axis, line) or (axis, line, start): the road side's south 3'-8" is jali too, in front of the terrace laundry


FULL_JALI_RAILS = {("Y", 61, 12.33)}  # these jali sections rise the full height to the edge beam (they hide the washer and the drying rails from the road)


def is_jali_rail(axis, c, s):
    return (axis, c) in JALI_RAILS or (axis, c, s) in JALI_RAILS
# Steel posts carrying the main roof over the covered terrace (galvanised SHS on RCC column stubs)
TERRACE_POSTS = [(61.0, 25.0)]  # on a column stub; the upstairs living's corner (x 49) and the theatre's corner column C11 carry the rest of the terrace roof, its north edge beam spanning 12 ft
# Stair: dog-leg, 16 risers of 7.5 in (floor to floor 10 ft), 10 in treads, 3'-6" flights and a 3'-6" half landing.
# In the middle of the south side (vastu). Clockwise going up: flight 1 rises south on the east side from the stair hall,
# turn right at the half landing on the south wall, flight 2 rises north on the west side back to the stair head.
STAIR = {
    "risers": 16, "tread": 10 / 12, "dir": -1,  # dir: the way flight 1 rises (+1 north, -1 south)
    "flight1": (38.5, 42.0, 6.5, 12.33, 8),    # x1, x2, y1, y2, risers (both flights start and end at the stair-hall end)
    "landing": (34.5, 42.0, 3.0, 6.5),
    "flight2": (34.5, 38.0, 6.5, 12.33, 8),
    "core": (38.0, 38.5, 6.5, 12.33),          # wall between the flights
}
# First-floor slab outline (pieces) and the voids it leaves
SLAB_F1 = [(12, 28, 3, 25), (28, 34.5, 3, 25), (34.5, 42, 12.33, 25), (42, 61, 3, 25)]

# ---------- structural frame: PRELIMINARY, for the structural engineer to size and confirm (sheet S-101) ----------
# Columns: id, x, y (centre), w (along x), d (along y), note. Sizes in ft: 0.75 x 1.0 = 230 x 300 mm, 1.0 set along the wall.
# Kept clear of every door and window on both floors; corners on outer walls set in so their outer faces are flush.
COLUMNS = [
    ("C1", 12.125, 3, 1.0, 0.75, "South-west corner"),
    ("C2", 20.5, 3, 1.0, 0.75, "South wall, between the master and Bedroom 2 windows"),
    ("C3", 28, 3, 1.0, 0.75, "South wall at the master bath wall"),
    ("C4", 34.5, 3, 1.0, 0.75, "South wall at the stair's west wall"),
    ("C5", 42, 3, 1.0, 0.75, "Theatre south-west corner (stage-1 note), stair-well corner"),
    ("C6", 53, 3.125, 0.75, 1.0, "On the kitchen-dining wall; breaks the theatre's 19 ft south wall into 11 and 8 ft spans"),
    ("C7", 61, 3.125, 0.75, 1.0, "Theatre south-east corner (the theatre now runs to x 61); clear of the kitchen window W07"),
    ("C8", 34.5, 11.6, 0.75, 1.0, "Stair-well north-west corner, under the store's north wall; clear of D55 below and the stair door D50 above"),
    ("C9", 42.3, 12.33, 0.75, 1.0, "Theatre north-west corner (stage-1 note), set 0.3 ft east of the stair-well jali W58"),
    ("C10", 53, 12.33, 1.0, 0.75, "On the kitchen-dining wall; breaks the theatre's north wall into 11 and 8 ft spans"),
    ("C11", 61, 12.9, 0.75, 1.0, "Theatre north-east corner, at the kitchen and genkan wall junction; runs up to the roof and carries the terrace roof's south-east corner (no steel post there now); clear of W46"),
    ("C12", 12, 15.0, 0.75, 1.0, "West wall at the master / den wall and the Bedroom 2 / bath wall above, both on y 15"),
    ("C13", 28, 15.25, 1.0, 0.75, "Junction of the master / den wall and the x 28 wall, where the master entry meets the bedroom (and under the Bedroom 2 / lobby junction above): it ends the y 15 frame line, so the x 20.5 line needs no columns"),
    ("C14", 34.5, 18.45, 1.0, 0.75, "Den / powder room junction, just north of the den door (turned with its long side across the wall so the den door gets 2'-6\")"),
    ("C15", 12.125, 25, 1.0, 0.75, "North-west corner"),
    ("C16", 28, 25, 1.0, 0.75, "North wall at the den / guest bath wall"),
    ("C17", 34.5, 25, 1.0, 0.75, "North wall at the powder room wall"),
    ("C18", 49, 25, 1.0, 0.75, "North wall under the upstairs living's east wall; west of the living window W09"),
    ("C19", 60.875, 25, 1.0, 0.75, "North-east corner of the block, under the terrace post (61, 25)"),
]
# How far each column runs; any id not listed runs from the footing to the first-floor ring beam.
#   "G": footing to the ground-floor ring beam / slab; "G+stub": footing to the slab plus a stub for a steel post;
#   "stub": a stub on a first-floor beam only.
COLUMN_RUNS = {"C19": "G+stub"}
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
    ("PB4", "plinth", 67, 3, 67, 12.5, "Kitchen front east wall (load-bearing brick on a strip footing)"),
    ("PB5", "plinth", 63, 12.5, 63, 25, "Front wall of the living, 2 ft out under the poomukham roof (9 in load-bearing brick)"),
    ("PB6", "plinth", 61, 12.5, 67, 12.5, "Kitchen north wall to the verandah"),
    ("PB7", "plinth", 28, 3, 28, 25, "Master bath wall, then a tie through the master entry and the den (C3, C13, C16)"),
    ("PB8", "plinth", 34.5, 3, 34.5, 25, "Stair / hall / powder room line"),
    ("PB9", "plinth", 42, 3, 42, 12.33, "Stair / dining wall"),
    ("PB10", "plinth", 53, 3, 53, 14, "Kitchen / dining wall"),
    ("PB11", "plinth", 12, 15, 28, 15, "Master / den wall"),
    ("PB12", "plinth", 28, 11.5, 34.5, 11.5, "Master bath north wall"),
    ("PB13", "plinth", 28, 18, 42, 18, "Powder room south wall, tying C14 back to x 28"),
    ("PB14", "plinth", 39.5, 18, 39.5, 25, "Powder room / reading nook wall"),
    ("PB15", "plinth", 53, 14, 61, 14, "Kitchen north wall"),
    ("PB16", "plinth", 57, 21, 57, 25, "Pooja west wall"),
    ("PB17", "plinth", 59, 21, 63, 21, "Pooja south wall"),
    ("PB18", "plinth", 63, 25, 70.4, 25, "Verandah north edge (timber pillars, not RCC)"),
    ("PB19", "plinth", 70.4, 12.5, 70.4, 25, "Verandah front edge under the four timber pillars"),
    ("PB20", "plinth", 67, 12.5, 70.4, 12.5, "Verandah south edge"),
    # first floor, cast with the slab: under every upstairs wall, round the stair well and the terrace slab edge
    ("FB1", "first floor", 12, 3, 61, 3, "South edge: Bedroom 2, store, stair, theatre"),
    ("FB2", "first floor", 12, 25, 61, 25, "North edge: upstairs walls to x 49, terrace edge beyond"),
    ("FB3", "first floor", 12, 3, 12, 25, "West edge"),
    ("FB4", "first floor", 61, 3, 61, 25, "East edge: under the theatre's east wall (floating: the kitchen is open below) and the terrace edge to the post (61, 25)"),
    ("FB5", "first floor", 28, 3, 28, 25, "Under the Bedroom 2 / lobby wall: on the junction column at y 15, at the master / den wall (spans of 12 and 10 ft), and tied by the cross beams FB15 (y 11.5) and FB14 (y 18) to the x 34.5 columns"),
    ("FB6", "first floor", 34.5, 3, 34.5, 25, "Stair-well west edge and the store, toilet walls"),
    ("FB7", "first floor", 42, 3, 42, 12.33, "Stair-well east edge, theatre west wall"),
    ("FB8", "first floor", 34.5, 12.33, 53, 12.33, "Stair-well north edge, theatre north wall"),
    ("FB9", "first floor", 53, 12.33, 61, 12.33, "Under the theatre's north wall east of C10 (the kitchen north bay below)"),
    ("FB11", "first floor", 49, 12.33, 49, 25, "Under the upstairs living's east wall (floating: living below)"),
    ("FB12", "first floor", 12, 15, 28, 15, "Under the Bath 2 / walk-in south wall, over the master / den wall: 16 ft, column to column (about 230 x 450-500 mm, by the engineer); carries FB13 at x 20.5"),
    ("FB13", "first floor", 20.5, 15, 20.5, 25, "Under the Bath 2 / walk-in wall (floating: den below): a 10 ft secondary beam resting on FB12 and the north edge beam FB2, no columns"),
    ("FB14", "first floor", 28, 18, 34.5, 18, "Under the upstairs toilet's south wall; a cross beam that carries the x 28 beam (FB5) to the column on x 34.5"),
    ("FB15", "first floor", 28, 11.5, 34.5, 11.5, "Under the store's north wall; a cross beam that carries the x 28 beam (FB5) to the stair-well column on x 34.5"),
    # the store's north wall (y 11.5) stands on the slab over the master bath wall below (stage-1 note): no beam drawn
    # roof: ring beam on top of the first-floor walls (main roof trusses bolted to it) and on the kitchen front's walls
    ("RB1", "roof", 12, 3, 61, 3, "South wall"),
    ("RB2", "roof", 12, 25, 49, 25, "North wall"),
    ("RB3", "roof", 12, 3, 12, 25, "West wall"),
    ("RB4", "roof", 28, 3, 28, 25, "Bedroom 2 / lobby wall, on the junction column at y 15"),
    ("RB5", "roof", 34.5, 3, 34.5, 11.6, "Store east wall"),
    ("RB6", "roof", 34.5, 18.45, 34.5, 25, "Toilet / living wall"),
    ("RB7", "roof", 42, 3, 42, 12.33, "Theatre west wall"),
    ("RB8", "roof", 34.5, 12.33, 61, 12.33, "Stair head and theatre north wall"),
    ("RB9", "roof", 61, 3, 61, 12.9, "Theatre east wall, from C7 to C11"),
    ("RB10", "roof", 49, 12.33, 49, 25, "Living east wall"),
    ("RB11", "roof", 12, 15, 28, 15, "Bath 2 / walk-in south wall"),
    ("RB12", "roof", 20.5, 15, 20.5, 25, "Bath 2 / walk-in wall, resting on RB11 and the north ring beam"),
    ("RB13", "roof", 28, 11.5, 34.5, 11.5, "Store north wall"),
    ("RB14", "roof", 28, 18, 34.5, 18, "Toilet south wall"),
    ("RB15", "roof", 61, 3, 67, 3, "Kitchen front, single storey: RCC bond beam on its 9 in load-bearing brick walls (no columns)"),
    ("RB16", "roof", 67, 3, 67, 12.5, "Kitchen front, single storey: bond beam on the brick wall"),
    ("RB17", "roof", 61, 12.5, 67, 12.5, "Kitchen front, single storey: bond beam on the brick wall"),
    ("RB18", "roof", 63, 12.5, 63, 25, "Front wall of the living, single storey: RCC bond beam on its 9 in load-bearing brick wall, under the poomukham roof (no columns; the upstairs terrace edge stays on x 61, carried by FB4 between C11 and C19)"),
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
PLANTER_GRILLES = {"W31": 1.5, "W37": 1.5}
# Light well over the dining table (slab void): rail round it, walk-on jali grating and a closable glazed lid for AC and monsoon
LIGHT_WELL = None  # the light well over the dining was dropped (the dining has its own south window)

DOORS_F1 = [
    ("D31", "Y", 28, 12.2, 14.6, -1, "Bedroom 2 (from the lobby)", "Flush, teak veneer"),
    ("D33", "Y", 20.5, 15.8, 18.1, -1, "Bedroom 2 bath (from the walk-in, hotel-style: bedroom, then dressing, then bath; opens into the bath and the open leaf lies against its south wall, clear of the WC and the basin counter)", "Flush, waterproof (WPC/FRP), drop seal at the foot, no louvre (bath air leaves by the fan, not into the clothes)"),
    ("D51", "X", 15, 23.0, 25.6, -1, "Suite door from Bedroom 2 into the walk-in, the only way to the bath (centred on the aisle; opens into the bedroom so the dressing floor stays clear)", "Flush, teak veneer, a louvred top panel for air"),
    ("D35", "X", 11.5, 29.0, 31.4, -1, "Store room (from the lobby, opens inward; on your left at the top of the stair)", "Flush, teak veneer, louvred top"),
    ("D39", "X", 18, 31.6, 34.0, 1, "Upper toilet (from the lobby, east end, opens inward; the first view is the basin and mirror, the open leaf hides the WC)", "Flush, waterproof (WPC/FRP)"),
    ("D50", "X", 12.33, 34.6, 37.9, 0, "Stair door at the top of the stair: a sliding leaf on a top track that parks east in front of the stair-well screen W58, so the arrival stays clear; a key lock from the stair side and a thumb-turn (no key) on the upstairs side so nobody is ever locked in upstairs; the handrail runs right up to it", "Teak frame with a carved teak jali sliding leaf and a glazed sliding sash behind it (closed when the upstairs AC runs), on a concealed top track, a fixed jali panel with a closable glazed flap above it up to the ceiling: built in stage 1, it closes the house off from the open upstairs deck while air still rises through it; it stays as a permanent feature (AC and child safety)"),
    ("D36", "X", 12.33, 43.6, 46.2, -1, "Theatre + work room (from the upstairs living, opens in)", "Solid-core teak, acoustic seals and a drop seal (sound stays in)"),
    ("D49", "Y", 49, 14.6, 19.4, 0, "Covered terrace (from the upstairs living)", "Teak-framed glazed sliding doors, two panels, a sliding mesh shutter and an MS security grille shutter; the terrace is 1 in down with a linear drain outside the track"),
]
WINDOWS_F1 = [
    ("W31", "X", 3, 14.9, 17.0, 3, 7, "Bedroom 2", "Timber jali + glazed shutters, west of the bed head; an 18 in planter box grille outside (full south sun)"),
    ("W37", "X", 3, 25.0, 27.1, 3, 7, "Bedroom 2", "Timber jali + glazed shutters, east of the bed head; an 18 in planter box grille outside (full south sun), hinged with an inside release: the upstairs escape window if the stair is blocked by smoke"),
    ("W36", "Y", 12, 7.2, 9.8, 5, 7, "Bedroom 2", "High window on the west wall, glazed shutters + grille (on the y 8.5 axis), with an external fixed teak louvre and side fins against the afternoon sun"),
    ("W35", "X", 3, 31.25, 33.25, 5, 7, "Store room", "High casement vent with a grille (over the master bath window W02): air for the store"),
    ("W58", "X", 12.33, 38.1, 41.9, 0.5, 8.5, "Stair head", "Full-height teak jali with closable glazed shutters behind it, over the stair well beside the stair door: closes the AC'd upstairs off the stair (cool air stays up, warm air stays down) and opens for the stair-chimney breeze when the AC is off; toughened laminated glass, it is also the guard over the well"),
    ("W33", "X", 3, 36.25, 40.25, 6, 9, "Stair", "Glazed clerestory over the stair well, top-hung, under the main roof's 1'-6\" eave: the hot-air outlet of the stair chimney"),
    ("W41", "X", 25, 16.2, 19.2, 5, 7, "Bedroom 2 bath", "Frosted casement, top-hung, over the shower (north light, steam out)"),
    ("W45", "X", 25, 22.0, 26.6, 6, 7.5, "Walk-in wardrobe", "High jali strip 4'-7\" over the drawers, top-hung glazed shutters worked by a rod from the floor: light and air without sun on the clothes"),
    ("W42", "X", 25, 28.8, 30.8, 5, 7, "Upper toilet", "Frosted casement, top-hung vent, over the shower (steam out)"),
    ("W55", "X", 25, 38.0, 43.0, 3, 7, "Upstairs living", "Teak casement, glazed, 5 ft, with jali shutters: even north light"),
    ("W56", "Y", 49, 19.8, 24.4, 1.5, 8, "Upstairs living", "Fixed teak-framed glazing behind the sofa, its top panel a top-hung vent: from the top of the stair you see through the living to the terrace; a ceiling-recessed curtain track along the whole glazed wall cuts the morning glare"),
    ("W60", "Y", 61, 5.0, 10.0, 3.5, 7.0, "Theatre + work room", "Timber jali + glazed shutters, 5 ft, east to the road (morning light for the work end); its sill sits 8 in above the kitchen lean-to's top edge outside, over the apron flashing; blackout blinds"),
    ("W52", "X", 3, 43.5, 49.5, 3, 7, "Theatre + work room", "Timber jali + glazed shutters, 6 ft, south (shaded by the main roof's eave), over the desks; blackout blinds"),
]
FURNITURE_F1 = [
    ("F71", "Bedroom 2", "King bed 6' x 6'6\" + headboard, head to the south wall between the two windows", 18.0, 24.0, 3.4, 9.9, 1, "Teak", "rect"),
    ("F72", "Bedroom 2", "Floating bedside shelf with a drawer, reading light and charging point above", 17.0, 18.0, 3.4, 4.4, 2, "Teak, wall-hung", "rect"),
    ("F74", "Bedroom 2", "Dresser with a mirror and drawers on the east wall, south of the bath door", 27.1, 27.75, 4.5, 7.0, 1, "Teak", "rect"),
    ("F77", "Bedroom 2 bath", "WC (EWC) on the west wall north of the basin counter (the mirror's own wall, so never reflected); its soil pipe goes straight out through the wall and down to the soil line outside", 12.4, 14.0, 19.4, 20.6, 1, "Wall-hung, concealed cistern", "wc"),
    ("F78", "Bedroom 2 bath", "Basin counter 2'-6\" on the west wall straight opposite the door: a counter basin, drawers below, a mirror cabinet recessed into the 9 in outer wall above with a light over it", 12.4, 14.0, 15.9, 18.4, 1, "Granite top on a wall-hung WPC base", "rect"),
    ("F79", "Bedroom 2 bath", "Bathtub 1700 x 750 mm, acrylic (light on the upper slab: about 400-500 kg filled; the structural engineer to confirm), in the north-east corner running north-south against the east wall (a wet wall, waterproofed full height) and the north wall, under the frosted window; bath filler and hand shower on the north wall at its head (thermostatic, not on the east wall, which backs onto the walk-in's clothes); a 6 in flat rim at the south end to sit on while swinging the legs in; anti-slip base", 17.75, 20.21, 19.045, 24.625, 1, "Acrylic, tiled apron, anti-slip base", "rect"),
    ("F172", "Bedroom 2 bath", "Glass screen on the south side of the walk-in shower in the north-west corner (3' x 3'), keeping the spray off the WC (about 17 in from the WC's centre); the shower is open on its east side, off a 2'-4\" way between it and the tub", 12.4, 15.4, 21.45, 21.6, 1, "8 mm toughened glass", "rect"),
    ("F173", "Bedroom 2 bath", "Towel rail on the north wall between the shower and the tub, 1'-10\" long at 4 ft (below the window sill), reachable from both; clean towels and linen live in the walk-in next door", 15.6, 17.45, 24.45, 24.625, 1, "SS 304", "rect"),
    ("F175", "Bedroom 2 bath", "Low teak stool beside the tub's sitting rim, 1'-3\" square x 1'-6\" high, for a robe, a book or a cup, or to sit on while drying the feet (2'-5\" clear to the WC front)", 16.4, 17.65, 19.1, 20.35, 1, "Teak, oiled", "rect"),
    ("F177", "Bedroom 2 bath", "Vertical grab bar on the east wall at the tub's entry end, 2 ft long from 2'-9\" to 4'-9\", SS 304 on blocking, to hold while stepping in and out", 20.05, 20.21, 18.55, 18.85, 1, "SS 304", "glass"),
    ("F178", "Bedroom 2 bath", "Shower niche on the north wall of the walk-in shower, 12 in wide x 1'-6\" high at 3'-6\" to 5 ft (reachable standing or seated), with a glass shelf in the middle, 3 1/2 in deep in the 9 in outer wall, clear of the corner column and about 1'-11\" of solid wall to the window; fully waterproofed, granite sill sloped to drain, small precast lintel over it", 13.3, 14.3, 24.475, 24.625, 1, "Tiles, granite sill, glass shelf, waterproofed", "rect"),
    ("F179", "Bedroom 2 bath", "Bath niche on the east wall just above the tub, 14 in wide x 1 ft high at 2'-3\" to 3'-3\" (at hand while lying in the bath), north of the grab bar, 3 in deep in the 7 in wet wall: the waterproofing membrane runs unbroken round it because the walk-in's clothes are on the other side; granite sill sloped into the tub, small precast lintel over it", 20.06, 20.21, 23.2, 24.4, 1, "Tiles, granite sill, waterproofed", "rect"),
    ("F174", "Bedroom 2 bath", "L-shaped grab bar on the east wall over the tub, SS 304, on blocking, for sitting down in and getting up out of the bath", 20.05, 20.21, 21.0, 23.0, 1, "SS 304", "glass"),
    ("F75", "Walk-in wardrobe", "Hanging run 2' deep on the west wall (the bath's wet wall), north of the bath door: long rail for saris and kurtas, a short rail, a shelf above; ventilated back held 1 in off the waterproofed wall", 20.8, 22.8, 18.6, 22.9, 1, "Ply + laminate, open front, LED strip", "rect"),
    ("F95", "Walk-in wardrobe", "Hanging run 2' deep on the east wall (the toilet's wet wall): double short rails, a long-hang section, shoe racks; ventilated back held 1 in off the waterproofed wall", 25.7, 27.7, 15.5, 22.9, 1, "Ply + laminate, open front, LED strip", "rect"),
    ("F119", "Walk-in wardrobe", "Full-length mirror on the south wall west of the suite door, facing the dressing floor; a hook rail and a small ledge beside the bath door for towels and the next day's clothes", 20.8, 22.7, 15.1, 15.3, 1, "Mirror on ply, teak edge", "rect"),
    ("F108", "Walk-in wardrobe", "Drawer run across the north wall, 4 ft high, under the high window: sari drawers, a pull-out seat, corner shelves above at both ends (the jewellery locker goes in a bolted safe in the master, south wall)", 20.8, 27.7, 22.9, 24.6, 1, "Teak-veneer drawer fronts", "rect"),
    ("F82", "Store room", "Shelving on the west wall (linen, suitcases, festival things)", 28.4, 30.0, 3.4, 8.8, 1, "Ply + laminate, open", "rect"),
    ("F80", "Store room", "Deep shelving on the south wall under the high vent (bulk groceries, spare bedding)", 30.0, 34.1, 3.4, 5.0, 1, "Ply + laminate, open", "rect"),
    ("F111", "Store room", "Shelving on the east wall (tools, cleaning things, the vacuum)", 32.6, 34.1, 5.0, 11.0, 1, "Ply + laminate, open", "rect"),
    ("F98", "Upper toilet", "WC (EWC) in the north-west corner on the north wall (you sit facing south), beside the basin; its soil pipe drops in the boxed duct at the den's north wall below", 29.0, 30.2, 23.0, 24.6, 1, "Wall-hung, concealed cistern", "wc"),
    ("F99", "Upper toilet", "Wash basin on the north wall straight opposite the door, a mirror cabinet recessed 4 in into the wall above (the wall built 9 in thick there) with a light over it", 32.05, 33.55, 23.95, 24.6, 1, "Wall-hung", "rect"),
    ("F70", "Upper toilet", "Glass screen on the east side of the shower (south-west corner, 3' x 3'-2\"), keeping the spray off the WC; its drain runs in the sunk floor to the north duct", 31.0, 31.15, 18.3, 20.6, 1, "8 mm toughened glass", "glass"),
    ("F107", "Upstairs living", "Floor-to-ceiling bookshelf 6'-2\" on the west wall, on your left as you come up the stair: closed cupboards 2 ft high at the base, open shelves 12 in deep above with LED strips under each shelf, a library ladder rail; ventilated back held 1 in off the upper toilet's waterproofed wet wall", 34.8, 36.0, 18.4, 24.6, 1, "Teak veneer, solid teak shelf edges", "rect"),
    ("F40", "Upstairs living", "Three-seat sofa 6'-2\" facing the bookshelf wall, its back to the glazed wall and the terrace", 44.0, 46.8, 18.4, 24.6, 1, "Teak frame, upholstered", "rect"),
    ("F43", "Upstairs living", "Coffee table on a rug", 39.8, 41.6, 19.2, 21.4, 1, "Teak", "rect"),
    ("F101", "Upstairs living", "Window seat (hyggekrog) 5'-10\" x 1'-8\" under the north window W55: teak box seat with drawers, a thick cotton cushion and bolsters at both ends, the bookshelf at its west end; even north light for reading, no glare and no heat", 37.4, 43.2, 22.9, 24.6, 1, "Teak, cotton cushion, drawers below", "rect"),
    ("F55", "Theatre + work room", "Media wall on the west wall: 65 in screen (or a projector screen) over a floating console, speakers either side; this wall backs onto the stair well, so it is lined on the theatre side (50 mm mineral wool between battens and a 12 mm board) to keep sound out of the stair and the ground floor; acoustic panels and blackout blinds make it a small theatre", 42.3, 43.3, 3.8, 9.4, 1, "Teak veneer console, fabric acoustic panels", "rect"),
    ("F92", "Theatre + work room", "Three-seat sofa-cum-bed 6' facing the screen about 7 ft away (guest bed); sleep with the head to the south", 50.5, 53.3, 3.6, 9.6, 1, "Teak frame, upholstered", "rect"),
    ("F156", "Theatre + work room", "Hobby / craft table 5' x 2'-6\" under the east window W60 with two chairs (sewing, accounts, Dad's carving sketches): the work end of the room, the screen end stays west", 56.5, 59.0, 5.0, 10.0, 1, "Teak top, ply frame", "rect"),
    ("F91", "Theatre + work room", "Work desk 6' x 2' under the south window W52 (two stations; side light, screens face the room)", 43.6, 49.6, 3.4, 5.4, 1, "Teak / ply, cable tray", "rect"),
    ("F103", "Covered terrace", "Teak oonjal (swing) 5 ft hung on chains from the steel truss, 1'-7\" clear of the north parapet", 50.2, 55.2, 21.4, 23.4, 1, "Teak, brass chains", "rect"),
    ("F85", "Covered terrace", "Low coffee table", 52.6, 54.6, 16.1, 18.1, 1, "Teak", "rect"),
    ("F86", "Covered terrace", "Cane armchair (east of the table, facing it)", 55.4, 57.2, 16.2, 18.0, 1, "Cane", "circle"),
    ("F127", "Covered terrace", "Low daybed 2'-4\" x 5' facing east (tsukimi): morning coffee at sunrise, the moon rising over the trees on full-moon nights; loose, 2 ft off the railing", 56.4, 58.8, 19.4, 24.4, 1, "Teak frame, cotton mattress, bolsters", "rect"),
    ("F89", "Covered terrace", "Low planter trough, 6 in high, along the terrace's east edge (low enough that the 4 ft railing stays a guard): jasmine (mulla) and lemongrass, jasmine trained up the posts", 59.4, 60.6, 15.6, 24.6, 1, "Lightweight GRC trough, drained to the terrace outlet", "rect"),
    ("F30", "Covered terrace", "Washing machine 2' x 2' in a closed teak cabinet in the terrace's south-east corner, against the theatre's north wall (louvred on its side, solid on the weather faces; a solid panel behind the road-side jali), with its supply, IP55 socket and floor trap; a roll-down monsoon blind on the road-side jali", 58.6, 60.6, 12.7, 14.7, 1, "Weatherproof socket, louvred cabinet", "rect"),
    ("F32", "Covered terrace", "Laundry sink beside the washer, against the theatre's north wall (hand wash, soaking)", 56.6, 58.4, 12.7, 14.5, 1, "SS sink on a stone base", "rect"),
    ("F88", "Covered terrace", "Clothes-drying rails on pulleys over the laundry corner (hauled up under the roof when not in use); a full-height teak jali on the road-side railing in front of it screens the washing from the road", 55.6, 60.6, 12.7, 15.2, 1, "Aluminium rails on pulleys", "glass"),
]
EXTRA_DRAW_F1 = [("F72", 24.0, 25.0, 3.4, 4.4)]

FINISHES = [  # spaces, floor, walls (incl. skirting / dado), ceiling, notes
    ("Living, dining", "Red oxide (IPS) or polished Kota / Tandur stone", "4 in flush skirting in floor stone; lime-finish or mineral paint", "RCC slab soffit at 9'-5\", plastered (the covered terrace above keeps it shaded)", "Stone hides dust better than glossy white tile"),
    ("Bedrooms, dressing", "Matt vitrified 2x2 ft or red oxide", "4 in flush skirting; putty + washable emulsion", "Ground floor: RCC slab soffit at 9'-5\", plastered; first floor: false ceiling at 9'-6\", 50 mm insulation above", "First-floor rooms sit under the roof: ventilated attic above the false ceiling"),
    ("Pooja", "White marble or teak", "Teak panelling behind idol; 4 in marble skirting", "Teak / board at 9'-6\"", "Idols on the east wall facing west (family faces east); lamp niche with heat-proof back"),
    ("Kitchen", "Anti-skid matt vitrified or Kota, mid-tone", "Tile / stone full height between counter and wall cabinets", "Moisture-resistant board at 9'-6\", storage loft above", "Counter granite (local Ongole / Chimakurthy), 2 ft deep; deep drawers for vessels, pull-out masala drawer by the hob, utensil rail on the wall beside it"),
    ("Master bath, guest bath, upper baths, powder room", "Anti-skid ceramic (R11), falls 1:60 to drain", "Tiles to 7 ft; full height in shower; waterproofing 12 in up all walls, 7 ft in shower", "Moisture-resistant board / PVC at 8'-6\"", "Recessed tiled shower niche with a sloped sill; mirror cabinet over the basin; towel and clothes hooks at the dry end; 12 mm step down, no raised threshold; the master bath door opens outward, the others inward, all on lift-off hinges with emergency-release locks; SS grab bars by the WC and in the shower. The upper bath sits over the den on a sunk slab: waterproof it, flood-test it 48 h before tiling"),
    ("Wash deck and back laundry", "Flamed granite (anti-skid), falls 1:60 to a gully", "3 ft granite dado on the house wall behind the taps", "Open, under the chaipu", "Grab bars by the stool and the kitchen door; one 6 in step from the kitchen; handrails at every step; no slippery polish"),
    ("Stair", "Granite or Kota treads with a contrasting anti-slip nosing strip, 10 in treads, 7.5 in risers (190 mm, the NBC limit for houses: build no steeper)", "Teak handrails on both sides of both flights at 2'-10\" to 3'-0\" above the nosings, continuous round the half landing and carried 1 ft past the top and bottom steps (ready for a stair-lift later); timber jali to the dining", "Open to the roof, with a meshed, closable ridge vent at its apex so hot air leaves on still days (W33 serves the north-east season); six clear glass Mangalore tiles (glass ottu) among the clay tiles on the north slope over the stair well, so patches of sun move down the stair wall through the day without a hot skylight", "Light at the half landing and at the top; low warm wall lights 1 ft above the treads; 2-way switches"),
    ("Hall, landing, passage", "Red oxide or vitrified", "4 in flush skirting; washable paint", "Slab soffit / board", ""),
    ("Upstairs living, theatre (first floor)", "Red oxide (IPS) or polished Kota stone in the living; matt vitrified in the theatre", "4 in skirting; lime-finish or mineral paint; in the theatre: a 9 in wall to the living and terrace, its stair-side wall lined with 50 mm mineral wool and board, fabric acoustic panels, a solid-core door with seals", "Insulated false ceiling at 9'-6\" under the tiled roof (the rooms sit under the roof, not a slab)", "Their walls and glazing go in at stage 2 (the slab and roof are stage 1); the theatre's walls take over the roof load from the old terrace posts"),
    ("Covered terrace (first floor)", "Terracotta anti-skid tile on a waterproofed slab, falls 1:80 to a drain", "A teak jali parapet 4'-0\" on a steel core on the north side (the neighbour is close); an open railing on the road side (turned teak balusters, dark-stained, under a teak cap) with a full-height teak jali over its south 5 ft; bamboo chiks on the east; glazed sliding doors to the upstairs living (west); it wraps round into a 6 ft east balcony along the road side, with the theatre's door, a bench and the laundry corner", "Steel trusses and the tiled roof above, painted; galvanised steel posts at the terrace edge", "Slab waterproofing and a 48 h flood test before tiling: it sits over the living, dining and kitchen"),
    ("Poomukham, steps", "Flamed / leather-finish granite (not polished)", "Granite skirting; plinth face clad 2 ft (splash zone)", "Exposed rafters + board", "Polished stone is slippery when wet"),
    ("Exterior", "Plinth apron: PCC 3 ft wide sloped away", "AAC + 20 mm plaster with waterproof additive; elastomeric paint", "-", "Drip grooves under every sill and sunshade"),
    ("Roof (all)", "Mangalore clay tiles, every edge tile clipped / screwed", "Membrane + 50 mm insulation on cement-fibre deck", "Steel truss on RCC ring beams (first-floor walls for the main roof, ground-floor walls for the front gable and the kitchen wing)", "Cyclone winds: tie trusses down with holding-down bolts"),
]

OPEN_ISSUES = [
    ("Roof", "Front gable junction: " + 'with the gable now over the poomukham only, its ridge (+15\'-10") stands about 3\'-10" above the terrace floor (+12\'), so its back end meets the terrace\'s east edge as a low triangle just above the railing. (1) Close that triangle with a timber jali on the terrace edge beam (the railing stops against it). (2) Flash the line where the gable and the kitchen wing meet the terrace edge, over a small RCC upstand, so rain cannot run under the slab or into the kitchen ceiling. (3) Put a gutter on the main roof\'s front eave so monsoon run-off does not pour onto the front tiles. (4) Line the valley between the gable and the kitchen wing with a 12 in GI / aluminium valley gutter, draining east to its own downpipe', "Architect / contractor", "Open"),
    ("Option", "Duplex on the full plot (6 ft behind the house, 109 ft of front land): decide between this and the single-storey plan (main branch) before structural design", "Owner", "Open"),
    ("Finishes", "Colour and material scheme to choose: five looks to compare in the 3D model (As drawn, Classic Kerala refined, Chettinad ochre, Modern tropical, Lime and green); decide before ordering floor tiles, paint and door finishes", "Owner", "Open"),
    ("Land", "Survey the plot (170 ft deep, 27 / 30 / 40 ft wide) and confirm the setbacks for a two-storey house: 6 ft at the back (the house grew 2 ft west) and 2-4 ft at the sides are tight; the front setback is ample (109 ft)", "Architect / surveyor", "Open"),
    ("Site", "Workshop and shops as a demountable kit (bolted steel frame, precast post-and-panel walls, insulated sheet roof, a shared toilet cabin): confirm the panel supplier (the same as the compound wall), the anchor-bolt footings and the wind bracing for cyclone gusts; rough cost Rs 1.5-2 L for the workshop and Rs 3.5-5 L for both shops", "Engineer / owner", "Open"),
    ("Site", "Future rental shops on the road front: commercial setback and permission, separate meters, a shared toilet; decide whether to cast their plinth and service sleeves with the compound wall", "Architect / panchayat", "Open"),
    ("Site", "Septic tank in the plot's north-west quadrant between the forecourt and the car porch (tanker access from the porch), the soak pit on the south side 60 ft from the borewell; the plot centre (about x 97, y 16) stays open in the vegetable garden; the vastu consultant to confirm the septic position for the whole plot", "Vastu consultant / engineer", "Open"),
    ("Structure", "Two-storey RCC frame: columns, footings and the first-floor slab sized for two floors; the stair well; RCC column stubs at the terrace edge for the steel posts that carry the roof over the terrace", "Structural engineer", "Open"),
    ("Layout", "TV at the west end of the living's north wall under a clerestory on a floating console, sofa facing north about 7 ft away (door to its right): confirm screen size (55 in suggested; 65 in is the most at this distance), a concealed HDMI/data conduit, and blinds on the dining windows behind the sofa if they glare on the screen", "Owner", "Open"),
    ("Land", "Agricultural land: confirm conversion to non-agricultural use with the gram panchayat / collector (AP repealed the NALA Act in 2025; new process to be confirmed)", "Owner / surveyor", "Open"),
    ("Land", "Building permission route (panchayat vs DTCP / APCRDA via APDPMS) and setbacks under AP Building Rules 2017, including any height rule for two storeys", "Architect", "Open"),
    ("Soil", "Soil test (bore holes to 3 m min): black cotton soil is common in Guntur. Foundation type (isolated footings below active zone, under-reamed piles, or soil replacement) depends on it; two storeys raise the column loads", "Structural engineer", "Open"),
    ("Services", "Groundwater: test TDS, hardness, fluoride. Plan RO for drinking and a softener for bathrooms if hardness is high", "Plumber / owner", "Open"),
    ("Services", "Septic tank in the front land between the forecourt and the car porch, soak pit on the south side (percolation test for the soak pit size); the vastu consultant to confirm the tank position", "Engineer", "Open"),
    ("Vastu", "Pooja shutters D11 are now bi-fold, opening inward and folding flat against the side walls: confirm with the vastu consultant (outward opening is the other choice)", "Owner / vastu consultant", "Open"),
    ("Vastu", "Kitchen garden door D57 on the south wall near the south-east corner: confirm with the vastu consultant (it serves the wash deck)", "Owner / vastu consultant", "Open"),
    ("Services", "Water tank: 1,000 L loft tank in the roof space over the lobby, near the ridge, on a steel frame bearing on the ring beam, with a hatch, filled from the sump by pump, with a pressure pump for showers; confirm the truss carries it or put it on a steel platform off the slab", "Plumber / engineer", "Open"),
    ("Services", "Electrical load (with ACs), service connection size, earthing, inverter / solar PV", "Electrical engineer", "Open"),
    ("Vastu", "Master bedroom on the ground floor in the true south-west, bed head south, its bath just east of it in the south band (x 28-34.5; ask the consultant), and a guest room / den in the north-west with the guest bath in its north-west corner; Bedroom 2 above it (bed head south) and a study in the north-west (north light); kitchen in the south-east, stove on the east wall; pooja in the north-east corner of the living, opening west (family faces east); stair in the middle of the south side, rising clockwise; baths in the south band (master bath and Bath 2 stacked) and the guest bath north-west, the powder room north of the stair hall; main door on the east. Plot centre: on the 64 ft trial plot it falls in the living (kept free of walls and columns). Confirm which boundary the consultant uses", "Vastu consultant", "To confirm"),
    ("Climate", "Covered terrace: deep shade from the main roof keeps the slab over the living cool; the first floor's west wall has only small high windows; chiks on the terrace's south and east sides", "Architect", "Open"),
    ("Roof", "Covered terrace roof: tiles on steel trusses (drawn, matches the rest of the roof) or a cheaper insulated metal-sheet roof on the same steel frame; decide before the roof is ordered", "Owner / architect", "Open"),
    ("Levels", "Survey road and field levels; plinth at 2 ft above finished ground (raise if site floods)", "Surveyor / architect", "Open"),
]

DUPLEX_DECISIONS = [
    "Master shower bench and half wall (15 Dec 2026, owner, after checking published guidance): in the master bath a 2'-6\" long, 3'-6\" high half wall of 3 in solid block with a 4 in granite ledge stands beside the WC and the bench, on the old glass line (glass above it to 6'-6\"), with full-height clear glass continuing west; the shower keeps about 2'-9\" clear depth (30 in is the usual minimum). The fold-down seat becomes a fixed bench 18 in high, 14 in deep, 2'-6\" wide at the shower's east end under the mixer, so the parents wash sitting down with the ledge in reach; the WC moves 3 in north. The guest bath's shower (2'-6\" wide) is too narrow for this and keeps its glass and fold-down seat.",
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
    ("Frame", "First-floor slab and stair", "RCC slab over the whole two-storey block (about 5 in, by engineer) with drop beams at the stair well and an edge beam round the terrace; dog-leg RCC stair, 16 risers of 7.5 in, 10 in treads, waist slab by engineer; columns run full height for two floors", "Two storeys: the slab carries the upper master, bath, lounge and terrace"),
    ("Frame", "Covered terrace roof frame", "Hot-dip galvanised steel posts (about 100 x 100 mm SHS) on RCC column stubs at the slab edge, bolted base plates with grout, each cased in teak (8 in square) on a stone base with a stepped teak capital, and the steel edge beam cased in a teak fascia, so the upper floor speaks the same language as the verandah pillars below; steel trusses and purlins carry the same clay-tile roof as the rest of the house; all steel primed and painted, bolted connections", "A light frame instead of walls keeps the terrace open; galvanising resists the humid, salty coastal air"),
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
    # Master bedroom (ground, south-west)
    ("F", 21.0, 7.0, "R01", ""), ("L", 16.0, 11.0, "R01", "dimmable, warm"), ("L", 26.0, 7.5, "R01", "dimmable, warm"), ("LS", 26.6, 3.4, "R01", "floor lamp by the dressing table"),
    ("WL", 28.4, 12.0, "R01", "night footlight at the entry's turn"), ("S", 25.2, 3.4, "R01", "bedside, 2-way"),
    ("P", 17.4, 3.4, "R01", "bedside"), ("P", 24.6, 3.4, "R01", "bedside"),
    ("AC", 20.0, 14.95, "R01", "north wall over the bed foot, throws south; the pipe runs west over the wardrobe loft"), ("ODU", 11.6, 4.6, "R01", "west wall, south of the vent, under the eave and pergola"), ("WL", 11.7, 13.4, "R01", "outside light over the garden door, switch inside it"),
    # Master bath and vestibule
    ("L", 31.5, 6.0, "R40", ""), ("EF", 30.0, 3.4, "R40", "out through the south wall"), ("G", 33.4, 11.2, "R40", "high on the north wall, out of the shower spray; double-pole switch outside the door, on a 30 mA RCD"), ("PC", 34.2, 10.9, "R40", "by basin"),
    ("L", 31.5, 9.8, "R40", ""), ("S", 27.6, 8.0, "R01", "master bath switches outside the door"), ("WL", 27.6, 10.2, "R01", "night footlight on the bed-to-bath route"), ("BELL", 23.0, 3.4, "R01", "call-bell push by the bed (elderly parent)"), ("WL", 34.2, 9.8, "R40", "mirror light over the basin"), ("P", 27.75, 5.75, "R01", "dressing table"),
    # Master bath
    # Powder room and store
    ("L", 37.0, 21.5, "R08", ""), ("EF", 35.0, 24.7, "R08", "out through the north wall, high over the WC"), ("WL", 36.4, 24.7, "R08", "mirror light"),
    ("PC", 37.3, 24.6, "R08", "by basin"), ("S", 34.8, 17.7, "R09", "powder room switches outside the door"),
    ("L", 31.5, 13.4, "R05", ""), ("S", 34.2, 11.9, "R05", "inside the master door, 2-way with the bedside"),
    # Master bedroom (north-west)
    ("F", 25.0, 19.5, "R42", ""), ("L", 21.5, 21.0, "R42", "dimmable, warm"), ("L", 15.25, 13.8, "R01", "dressing corner, in front of the wardrobe"), ("L", 30.0, 21.0, "R42", "dimmable, warm"), ("LS", 26.4, 24.6, "R42", "lamp beside the sofa-bed"),
    ("S", 34.2, 18.4, "R42", "inside the den door"), ("S", 18.8, 21.4, "R42", "guest bath switches outside the door"), ("TV", 22.75, 15.65, "R42", "TV and data"),
    ("P", 19.3, 24.6, "R42", "reading light by the sofa-bed"),
    ("AC", 18.85, 23.0, "R42", "high on the guest bath's east wall, throws east down the room; its pipe runs over the bath's ceiling to the west wall"), ("ODU", 11.6, 24.0, "R42", "west wall, under the eave, north of the Bath 2 duct"),
    # Hall, stair, under-stair cupboard
    ("L", 38.25, 14.2, "R09", ""), ("S", 41.6, 13.6, "R09", "hall and stair, 2-way with the landing"),
    ("DB", 36.2, 12.0, "R06", "in the cupboard under the upper flight, facing the stair hall (central, dry)"), ("U", 35.3, 12.0, "R06", "router (central)"),
    ("P16", 11.7, 24.2, "R42", "back laundry washer: weatherproof IP55, on the den's outside west wall, RCD"), ("WL", 11.7, 22.4, "R42", "outside light over the laundry platform and line, switch inside the master's garden door"), ("INV", 42.5, 6.0, "R10", "LiFePO4 inverter + battery in a ventilated steel cabinet built into the dining's west wall beside the crockery counter, out of the stair (the only way down from upstairs) and away from water"), ("SA", 40.0, 15.0, "R09", "smoke alarm, interlinked with the others"), ("HA", 57.5, 10.4, "R15", "heat alarm (not smoke: cooking), interlinked"),
    ("WL", 38.25, 3.4, "R06", "at the half landing"),
    ("L", 15.3, 21.5, "R07", ""), ("EF", 13.1, 24.7, "R07", "out through the north wall"), ("G", 15.7, 17.65, "R07", "high on the south wall beside the door, out of the shower spray; switch outside, 30 mA RCD"),
    ("PC", 12.3, 18.9, "R07", "by basin"), ("WL", 12.3, 21.2, "R07", "mirror light"),
    # Store, wet area, dining
    ("L", 44.0, 5.0, "R10", ""), ("WL", 51.95, 3.4, "R10", "mirror light over the hand-wash basin"), ("PC", 45.6, 3.4, "R10", "RO purifier"),
    ("L", 49.0, 4.6, "R10", "over the south passage and the basin"), ("WL", 56.6, 2.7, "R15", "outside light over the wash deck, switch inside the kitchen door"),
    ("L", 46.5, 9.0, "R10", "pendant over the table, centred on it"), ("S", 52.7, 4.8, "R10", "dining lights and fan, on the kitchen wall south of the opening"), ("F", 46.5, 5.2, "R10", "dining fan, between the table and the south passage"), ("AC", 48.85, 24.6, "R16", "living, north wall between the TV and the window, 1.5 ton; its outdoor unit piped up to the terrace, not in the 2 ft north gap"),
    # Kitchen
    ("L", 60.0, 8.0, "R15", ""), ("F", 57.5, 8.0, "R15", "ceiling fan point, well clear of the hob"), ("EF", 66.6, 11.7, "R15", "exhaust fan in the louvred transom above the window W08"), ("WL", 62.5, 3.5, "R15", "under-cabinet, on solid wall beside the window"), ("WL", 66.5, 9.9, "R15", "under-cabinet"),
    ("CH", 66.6, 8.6, "R15", "3 ft chimney on solid wall, its duct up through the kitchen wing roof to a cowl above the tiles (not out through the road-facing east wall, which would streak with oil)"), ("PC", 63.0, 12.1, "R15", "wet grinder / mixer on the north return"), ("PC", 64.2, 12.1, "R15", "back-up induction plate"),
    ("PC", 61.0, 3.5, "R15", "OTG"), ("PC", 63.8, 3.5, "R15", "mixer"), ("PC", 66.6, 5.8, "R15", ""), ("PC", 66.6, 10.5, "R15", ""),
    ("P", 59.2, 3.6, "R15", "RO purifier, inside the sink base"), ("P16", 57.45, 13.6, "R15", "refrigerator"), ("P", 63.5, 12.1, "R15", "microwave inside the pantry unit"), ("S", 53.4, 8.7, "R15", "beside the dining door"),
    # Pooja
    ("L", 61.0, 23.0, "R11", ""), ("WL", 62.4, 23.0, "R11", "lamp niche above the idols"), ("P", 59.4, 24.6, "R11", ""),
    ("S", 58.6, 21.3, "R16", "pooja switches outside, living side"),
    ("L", 61.0, 17.0, "R18", ""), ("S", 62.6, 16.3, "R18", "main switch at the door"),
    # Living
    ("F", 54.7, 20.0, "R16", ""), ("L", 45.4, 20.4, "R16", "pendant over the open floor by the diwan"), ("L", 54.7, 18.8, "R16", "pendant in front of the sofa"),
    ("WL", 39.9, 19.95, "R20", "brass picture light over the art piece"), ("TV", 53.7, 24.85, "R16", "TV on the north wall: 2 sockets + data + HDMI conduit at TV height, hidden behind the screen"),
    ("P", 52.4, 24.85, "R16", "inside the console (set-top box, router)"), ("L", 53.7, 24.7, "R16", "dim warm bias light behind the TV (easier on the eyes in the evening)"), ("P", 40.2, 22.1, "R20", "music system and reading lamp at the bookshelf"), ("P", 52.0, 16.6, "R16", "floor socket, sofa end"), ("LS", 51.5, 14.5, "R16", "lamp on the west side table"), ("LS", 48.2, 23.6, "R16", "lamp at the diwan"),
    # Poomukham
    ("WL", 38.5, 9.4, "R06", "low stair light in the wall between the flights, 1 ft above the treads"), ("WL", 34.8, 9.4, "R06", "low stair light"), ("WL", 35.2, 3.2, "R06", "low light on the half landing"), ("L", 66, 15.0, "R17", ""), ("L", 68.5, 15.0, "R17", ""), ("WL", 59.3, 17.5, "R18", "LED strip under the teak step edge (agari-kamachi): lights the stone floor and marks the step; on the entry switch and a night motion sensor"), ("WL", 60.15, 20.9, "R18", "hidden warm picture light over the uruli niche"), ("L", 66, 21.0, "R17", ""), ("L", 68.5, 21.0, "R17", ""), ("BELL", 63.4, 21.2, "R17", ""), ("CAM", 70.2, 24.6, "R17", "covers gate and door"),
    ("P", 63.4, 24.0, "R17", "outdoor, weatherproof"), ("S", 63.4, 21.5, "R17", ""),
    ("GL", 70.4, 16.5, "R17", "uplight at the pillar base"), ("GL", 70.4, 21.0, "R17", "uplight at the pillar base"), ("WL", 63.4, 16.3, "R17", "warm brass lantern beside the main door"), ("WL", 63.4, 21.7, "R17", "matching brass lantern on the other side of the door"), ("L", 69.2, 14.7, "R17", "hook and point for a hanging brass lamp (thooku vilakku) on a chain, oil or electric, at the front in the bay south of the steps; the oil cup hangs about 4'-9\" above the floor so it can be lit and filled standing (the chain has a few spare links to adjust): it greets you from the gate"), ("L", 69.2, 22.7, "R17", "hook and point for the second hanging brass lamp, at the front in the bay north of the steps, just in front of the charupadi (not over it), at the same lighting height"),
    # Site
    ("MTR", 175.6, 27.2, "SITE", "house meter in the gate pillar"), ("MTR", 175.0, 7.0, "SITE", "shop 1 meter"), ("MTR", 175.0, 19.0, "SITE", "shop 2 meter"), ("GL", 175.8, 27.4, "SITE", "gate post light"), ("GL", 175.8, 39.6, "SITE", "gate post light"), ("GL", 100.0, 19.6, "SITE", "car porch light"), ("GL", 144.0, 17.0, "SITE", "workshop verandah light"), ("DB", 137.0, 7.0, "SITE", "workshop sub-board, 3-phase"),
    ("EP", 68.2, 1.5, "SITE", "earth pit 1"), ("EP", 73.5, 1.5, "SITE", "earth pit 2"), ("GL", 8.5, 8.0, "SITE", "back garden"), ("GL", 43.9, 0.5, "SITE", "uplight on the pocket garden (seen from the dining)"), ("GL", 10.0, 24.4, "SITE", "low light under the engawa edge"),
]
ELECTRICAL_F1 = [
    # Bedroom 2 (south-west)
    ("F", 21.0, 8.0, "R31", ""), ("L", 16.0, 11.0, "R31", "dimmable, warm"), ("L", 26.0, 7.5, "R31", "dimmable, warm"), ("LS", 12.4, 14.0, "R31", "floor lamp in the north-west corner"),
    ("P", 17.4, 3.4, "R31", "bedside"), ("P", 24.6, 3.4, "R31", "bedside"), ("S", 25.2, 3.4, "R31", "bedside, 2-way (room light and the walk-in light)"),
    ("S", 27.6, 14.7, "R31", "at the door, latch side, 2-way"), ("P", 27.75, 5.75, "R31", "dresser"),
    ("AC", 12.4, 11.5, "R31", "west wall, on solid wall north of W36, throws east across the bed foot; 1 ton"), ("ODU", 11.6, 11.5, "R31", "west wall, under the eave"),
    ("S", 20.75, 18.35, "R45", "bath light, fan and geyser switches on the walk-in side of the bath door, geyser with an indicator lamp"), ("S", 25.9, 14.8, "R31", "walk-in light beside the suite door, 2-way with the bedside"), ("WL", 23.4, 15.25, "R45", "motion-sensor footlight for the night trip to the bath"),
    # Bedroom 2 bath
    ("L", 17.4, 19.0, "R33", ""), ("EF", 19.6, 24.6, "R33", "out through the north wall, on a 10-minute run-on timer so steam leaves by the window side and not into the walk-in"), ("G", 15.4, 15.3, "R33", "high on the south wall, out of the shower spray; switch on the walk-in side of the door, 30 mA RCD"),
    ("PC", 16.4, 15.3, "R33", "south wall beside the basin counter, shuttered, 30 mA RCD (clear of the shower zone)"), ("WL", 12.4, 17.15, "R33", "mirror light"),
    # Walk-in wardrobe and store
    ("L", 24.3, 20.5, "R45", "and LED strips inside both hanging runs"), ("EF", 27.4, 24.6, "R45", "small extract fan high on the north wall on a humidistat (monsoon damp)"), ("P", 25.6, 22.6, "R45", "over the drawers (iron, steamer)"),
    ("L", 31.25, 7.5, "R46", ""), ("S", 31.7, 11.8, "R34", "store light, outside its door"),
    # Upper toilet and lobby
    ("L", 31.2, 21.5, "R39", ""), ("EF", 31.4, 24.7, "R39", "out through the north wall, between the window and the mirror"), ("G", 28.4, 22.0, "R39", "high on the west wall, north of the shower, out of its spray; switch outside, 30 mA RCD"), ("PC", 34.0, 24.4, "R39", "by basin"), ("WL", 32.8, 24.7, "R39", "mirror light"),
    ("S", 31.4, 17.8, "R34", "toilet switches outside the door, beside it"), ("L", 31.25, 14.0, "R34", ""),
    ("L", 38.25, 13.2, "R41", "over the top step"), ("S", 34.3, 12.6, "R34", "lobby and stair, 2-way with the stair hall"),
    # Upstairs living
    ("SA", 40.5, 16.5, "R44", "smoke alarm, interlinked with the stair hall and kitchen"), ("SA", 31.25, 14.5, "R34", "smoke alarm, interlinked"),
    ("F", 41.0, 19.0, "R44", ""), ("L", 37.5, 16.0, "R44", ""), ("L", 46.0, 15.6, "R44", ""), ("S", 41.8, 13.6, "R41", "living lights, 2-way with the terrace door"),
    ("P", 34.8, 19.2, "R44", "inside the base cupboard (shelf LED driver, a charging point)"),
    ("LS", 43.8, 24.6, "R44", "lamp by the sofa"), ("WL", 40.3, 24.7, "R44", "warm reading light over the window seat, its own switch at the seat"), ("LS", 37.0, 24.6, "R44", "lamp at the window seat"),
    ("AC", 46.5, 24.6, "R44", "north wall, east of the window, 1.5 ton"), ("ODU", 46.5, 25.4, "R44", "north wall, on a bracket under the eave"), ("ODU", 49.6, 24.3, "R37", "the living AC's outdoor unit, on a bracket 7 ft up in the terrace's north-west corner above the tap, clear of the swing; its pipes come up in a sleeve from the living below"),
    ("S", 48.6, 14.3, "R44", "terrace switches beside the sliding door"),
    # Theatre + work room
    ("F", 48.5, 7.8, "R36", ""), ("L", 45.5, 10.2, "R36", "dimmable"), ("L", 46.6, 6.0, "R36", "over the desks"), ("S", 46.6, 12.1, "R36", "at the door, dimmer for the theatre"),
    ("TV", 42.4, 6.6, "R36", "screen: power, HDMI conduit to a projector point on the ceiling, Cat6"), ("P", 42.4, 8.6, "R36", "console"),
    ("P", 44.2, 3.4, "R36", "desk 1"), ("U", 45.0, 3.4, "R36", "desk 1"), ("D", 45.8, 3.4, "R36", "desk 1"),
    ("P", 47.4, 3.4, "R36", "desk 2"), ("U", 48.2, 3.4, "R36", "desk 2"), ("D", 49.0, 3.4, "R36", "desk 2"), ("P", 53.8, 3.4, "R36", "sofa lamp"),
    ("AC", 51.8, 12.1, "R36", "north wall, throws south across the room (not down onto the sofa), 1.5 ton"), ("ODU", 59.6, 12.0, "R49", "high on brackets on the theatre's north wall over the laundry cabinet, on anti-vibration mounts (its warm air helps the drying)"), ("P", 57.8, 3.4, "R36", "hobby table"), ("L", 57.8, 7.5, "R36", "over the hobby table"),
    # Covered terrace
    ("F", 52.5, 20.5, "R37", "wet-rated, hung from the steel truss"), ("L", 57.5, 20.0, "R37", "wet-rated"), ("P", 49.4, 22.0, "R37", "weatherproof, by the swing"),
    ("P16", 59.6, 12.6, "R49", "washing machine, IP55, on its own 30 mA RCD circuit"), ("L", 57.6, 13.6, "R49", "wet-rated, over the laundry"), ("P", 56.4, 12.6, "R49", "weatherproof, IP55"), ("P", 49.4, 24.0, "R37", "weatherproof, for a lamp by the planters"),
]

# Plumbing points: code, x, y, room, note
PLUMB_TYPES = {
    "WC": "Wall-hung WC, concealed cistern", "HF": "Health faucet", "BS": "Wash basin", "SH": "Shower mixer (hot + cold)",
    "FT": "Floor trap / linear drain", "SK": "Sink", "WM": "Washing-machine inlet + drain", "RO": "RO purifier point",
    "TAP": "Tap", "GY": "Geyser connection", "IC": "Inspection chamber", "GT": "Grease trap", "DP": "Rain downpipe",
}
PLUMBING = [
    ("WC", 35.6, 21.2, "R08", "on the west wet wall, behind the door leaf"), ("HF", 34.8, 22.1, "R08", ""), ("BS", 36.4, 24.5, "R08", "north wall, opposite the door"),
    ("FT", 37.6, 21.0, "R08", "floor trap"),
    ("WC", 33.7, 8.05, "R40", "on the x 34.5 wet wall, under Bath 2's WC (one stack)"), ("HF", 34.2, 7.0, "R40", ""), ("BS", 34.2, 9.8, "R40", "east wall, opposite the door"),
    ("SH", 34.2, 4.6, "R40", "east wet wall (off the bedroom wall)"), ("FT", 29.7, 3.4, "R40", "linear shower drain along the south wall"), ("FT", 31.5, 7.8, "R40", "floor trap"),
    ("WC", 16.9, 24.4, "R07", "north wall, north-east corner; soil pipe straight out to the north soil line, under Bath 2's"), ("HF", 16.0, 24.4, "R07", ""), ("BS", 12.3, 20.15, "R07", "west wall, opposite the door"),
    ("SH", 12.3, 23.4, "R07", "west wall"), ("FT", 13.7, 24.4, "R07", "shower drain"), ("FT", 15.9, 18.6, "R07", "dry zone trap"),
    ("BS", 51.95, 3.55, "R10", "hand-wash basin, drains straight out to the south grey line"), ("RO", 45.0, 3.5, "R10", ""),
    ("SK", 58.5, 3.5, "R15", "single bowl + drainboard, centred under the window"), ("RO", 59.0, 3.5, "R15", ""), ("FT", 63.0, 12.0, "R15", "cleaning trap"),
    ("TAP", 57.4, 2.6, "SITE", "wash deck: mixer tap with a hand shower 1'-6\" above the deck, on the house wall"), ("FT", 58.9, 0.6, "SITE", "wash-deck gully, into the kitchen line before the grease trap"), ("WM", 11.3, 24.6, "SITE", "back laundry washer inlet + drain"), ("TAP", 9.4, 24.7, "SITE", "laundry tap over the washing stone, low"), ("FT", 9.4, 23.2, "SITE", "laundry platform gully"), ("TAP", 74.6, 23.6, "SITE", "foot-wash tap north of the steps"), ("TAP", 76.9, 0.5, "SITE", "garden rinse shower: tap + hand shower on a teak post by the south boundary"), ("FT", 76.9, 1.6, "SITE", "rinse platform drain, to the banana circle after the grease trap"), ("TAP", 8.0, 10.0, "SITE", "herb beds tap (back garden)"), ("TAP", 117.0, 1.0, "SITE", "vegetable garden tap"), ("TAP", 129.0, 1.0, "SITE", "vegetable garden tap"), ("TAP", 139.0, 13.4, "SITE", "workshop verandah tap"), ("TAP", 74.0, 21.6, "SITE", "tulsi / garden tap"),
    ("IC", 33.7, 1.8, "SITE", "IC-1 soil, the master bath and Bath 2 stack"), ("IC", 10.6, 1.8, "SITE", "IC-3 soil bend at the 64 ft line"),
    ("GT", 62.2, 1.0, "SITE", "grease trap, east of the wash deck (lid clear of the steps)"), ("IC", 48.5, 1.0, "SITE", "IC-4 grey"), ("IC", 39.0, 1.0, "SITE", "IC-5 grey"), ("IC", 10.6, 26.0, "SITE", "IC-7 soil bend to the north side"), ("IC", 83.8, 26.0, "SITE", "IC-8 at the septic tank inlet"), ("IC", 10.0, 1.0, "SITE", "IC-6 grey, to the soak pit"), ("IC", 10.6, 22.2, "SITE", "IC-9 at the upstairs Bath 2 drop"),
]
PLUMBING_F1 = [
    ("WC", 12.6, 20.0, "R33", "west wall, north of the basin; its soil pipe runs north in the sunk floor and drops at y 22.2 in a boxed duct on the outside of the west wall (clear of the den store), to the soil line at x 10.6, with a vent above the eave"), ("HF", 12.4, 20.8, "R33", ""), ("BS", 12.4, 17.15, "R33", "counter basin, west wall opposite the door; its waste runs north in the sunk floor to the boxed duct"),
    ("SH", 12.4, 23.0, "R33", "shower: thermostatic mixer and a hand shower on a slide rail (shower standing or seated) on the west wall"), ("FT", 13.0, 24.2, "R33", "shower drain, to the same boxed duct at y 22.7 and the grey line"), ("SH", 19.7, 24.6, "R33", "tub: thermostatic bath filler and hand shower on the north wall at the tub's head, east of the window"), ("FT", 19.6, 24.1, "R33", "tub waste and overflow, run about 7 ft west in the sunk floor to the boxed duct"), ("FT", 17.0, 18.2, "R33", "floor trap"),
    ("WC", 29.6, 24.4, "R39", "north wall, north-west corner; soil pipe down the boxed duct at the den's north wall, straight out to the north soil line"), ("HF", 30.5, 24.4, "R39", ""), ("BS", 32.8, 24.4, "R39", "north wall, opposite the door"),
    ("SH", 28.4, 19.4, "R39", "west wall (waterproofed full height: the walk-in is behind it)"), ("FT", 28.7, 18.6, "R39", "shower drain, run in the sunk floor to the north duct"), ("FT", 31.0, 20.6, "R39", "dry zone trap"),
    ("FT", 60.5, 24.4, "R37", "terrace floor outlet in the north-east corner, down the north wall to the north grey line (floor-washing water never reaches the sump; only the roof gutters feed it)"), ("TAP", 49.4, 23.6, "R37", "terrace tap (plants, cleaning)"),
    ("WM", 59.6, 12.6, "R49", "washer inlet + drain: its own 50 mm grey pipe, never the terrace or rain drain (the roof rain feeds the sump)"), ("SK", 57.5, 12.6, "R49", "laundry sink, on the same grey pipe as the washer"),
    ("FT", 60.4, 13.4, "R49", "laundry floor trap in the terrace's south-east corner (a low fall ridge keeps the laundry floor apart from the rest of the terrace); its grey pipe drops in a boxed shaft beside column C11 through the kitchen north bay's north-east corner, then runs under the kitchen floor to the south grey line"),
]
# Pipe runs (schematic): kind, list of points. South walkway: grey y=1.0, soil y=1.8, supply y=2.3 (on plinth face).
PIPES = [
    ("supply", [(157.0, 19.5), (157.0, 17.6), (84.0, 17.6), (70.0, 12.0), (70.0, 2.3), (42.3, 2.3), (42.3, 3.0)]),
    ("supply", [(70.0, 12.0), (74.6, 12.0), (74.6, 23.6)]), ("supply", [(58.5, 2.3), (58.5, 3.0)]), ("supply", [(51.95, 2.3), (51.95, 3.0)]), ("supply", [(30.0, 2.3), (11.0, 2.3), (11.0, 24.6)]),
    ("supply", [(42.3, 2.3), (30.0, 2.3), (30.0, 3.0)]), ("supply", [(33.5, 2.3), (33.5, 3.0)]), ("supply", [(157.0, 17.6), (155.2, 11.0)]),
    ("soil", [(33.7, 7.8), (33.7, 1.8), (10.6, 1.8), (10.6, 26.0), (83.8, 26.0)]), ("soil", [(35.6, 21.2), (35.6, 26.0)]),
    ("soil", [(29.6, 24.4), (29.6, 26.0)]), ("soil", [(16.9, 24.4), (16.9, 26.0)]), ("soil", [(87.0, 22.5), (89.0, 7.6)]),
    ("soil", [(155.2, 11.0), (155.2, 18.0), (92.0, 18.0), (92.0, 25.5), (90.0, 25.5)]),  # the shared site toilet to the septic tank
    ("grey", [(58.5, 3.5), (58.5, 1.0), (88.4, 1.0), (89.2, 4.5)]), ("grey", [(10.0, 26.4), (10.0, 1.0), (58.5, 1.0)]), ("grey", [(58.9, 0.6), (58.9, 1.0)]),
    ("grey", [(51.95, 3.55), (51.95, 1.0)]), ("grey", [(11.3, 24.6), (10.2, 24.6), (10.2, 26.4)]), ("grey", [(9.4, 23.2), (10.2, 23.2)]),
    ("grey", [(37.6, 21.0), (37.6, 26.4), (32.8, 26.4)]), ("grey", [(29.7, 3.4), (29.7, 1.0)]),
    ("grey", [(32.8, 24.4), (32.8, 26.4), (10.0, 26.4)]),
    ("grey", [(60.4, 13.4), (60.4, 2.6), (60.4, 1.0)]),
    ("soil", [(11.6, 22.2), (10.6, 22.2)]), ("grey", [(11.6, 22.7), (10.0, 22.7)]),  # Bath 2 upstairs: both drops in one boxed duct on the west wall at y 22-23, clear of the den door, flashed through the chaipu
    ("grey", [(28.7, 18.6), (28.7, 24.4), (28.7, 26.4)]), ("grey", [(13.7, 24.4), (13.7, 26.4)]), ("grey", [(15.9, 18.6), (10.0, 18.6)]),  # upper toilet shower, north-west corner
    ("grey", [(60.6, 25.4), (60.6, 26.4), (36.6, 26.4)]),  # terrace floor outlet to the north grey line  # the upstairs washer and laundry sink: their own grey downpipe down the south wall
    ("rain", [(10.0, 0.4), (68.5, 0.4), (68.5, 11.2), (82.0, 17.2), (147.5, 17.6), (150.0, 21.0)]),
    ("rain", [(10.0, 26.8), (74.5, 26.8), (74.5, 13.87)]),
]

# The kitchen lean-to now meets the theatre's east wall (x 61), which takes its apron flashing; no separate kerb wall
KERB_F1 = None

# Construction phasing: roof first, in three stages. Stage 1 is a lived-in ground floor with basic finishes under the full
# two-storey structure and roof; stage 2 adds the upstairs shell and the upgrades; stage 3 fits out the first floor.
# Costs are rough 2026 village rates around Guntur.
PHASES = [
    ("Stage 1: move in", [
        "Whole ground floor with basic finishes: vitrified tiles, one coat of paint, granite kitchen counter with open shelves, ceilings only in the baths.",
        "Footings, columns, first-floor slab and stair designed and built for two floors; RCC frame and ring beam up to roof level.",
        "Tiled hip roof, front gable, kitchen wing and the steel-framed covered terrace with railings and side jali parapets; the whole first-floor slab waterproofed, with drains.",
        "Upstairs left as an open, covered deck: temporary railings on the open edges and the permanent teak jali door at the top of the stair, locked, so the ground floor is secure while air still flows up the stair.",
        "Site works: sump, septic tank, drains, water and power connections; temporary fence."], "Rs 30-34 lakh"),
    ("Stage 2: upstairs shell and upgrades (1-2 years later)", [
        "First-floor outer walls with window frames, grilles and shutters: a dry, lockable shell.",
        "Kitchen cabinets, built-in wardrobes and the timber jali screens.",
        "False ceilings in the rooms; final paint and any floor upgrades.",
        "Compound wall, poomukham finishes and landscaping (outside the estimate)."], "Rs 7-11 lakh"),
    ("Stage 3: first-floor fit-out", [
        "Inner walls upstairs: Bedroom 2 with its walk-in wardrobe and bath, the store, the toilet, the living and the theatre.",
        "Doors, wet-room waterproofing and fittings, floors, inside plaster and paint, false ceilings.",
        "Wiring and lights from the sub-board, ACs, wardrobes and desks."], "Rs 7-10 lakh"),
]
PHASE1_PROVISIONS = [
    "Plan approval for the full two-storey house now.",
    "Columns at (42, 3), (42, 12.33), (55, 3) and (55, 12.33) carry the theatre walls and the roof over them; beams under every future upstairs wall (y 12.33, 15.5 and 18; x 20.5, 28, 34.5, 42, 49 and 55) and an edge beam on x 61 (y 3 to 12.5) under the terrace post, cast with the slab; the y 11.5 wall stands on the master bath wall below. Structural engineer to confirm sizes (seismic zone III).",
    "Sleeves for the WC soil pipes, floor traps and shower drains cast into the slab at the upper bath and toilet; soil and vent stacks run to roof level and capped.",
    "The slab under the upper bath (north-west, over the den) cast sunk 4 in (shallow traps, the WC wall-hung), waterproofed in stage 1 with upturns and bonded collars at every pipe, and given a temporary outlet through its sleeve so it never ponds while the upstairs is an open deck; the den's ceiling steps down 4 in under it as a bulkhead, with an access panel.",
    "Conduits for first-floor lights and fans cast into the slab; conduit from the main DB to the first-floor sub-board position.",
    "Water supply branches to the upper bath and toilet, capped; overhead tank on its final stand.",
    "Whole first-floor slab waterproofed in stage 1, with a drip edge all round.",
    "Columns, ring beam and lintel band set so the stage-2 outer walls and windows drop in; AC sleeves marked.",
    "Kitchen and wardrobe walls finished with the plumbing, sockets and hold-fasts for the stage-2 cabinets already in.",
]
PHASE1_LIVING = [
    "Upstairs is a shaded, covered deck behind the locked teak jali door at the top of the stair: storage, drying clothes, a sit-out (no water use until stage 3).",
    "The ground floor stays cool from day one: it has the roof's shade and attic over it, not a bare slab.",
    "Stages 2 and 3 are dry, light work under cover: no roofing over an occupied house; materials up the stair and the terrace; a dust curtain at the stair hall.",
    "Splitting into three stages costs about Rs 2-4 lakh more overall (coming back, price rises, some repainting).",
    "Never defer: structure, anti-termite treatment, plinth, waterproofing, the roof, or pipes and conduits buried in walls and slabs.",
]
PHASE2_ROOMS = ("R31", "R45", "R46", "R33", "R36", "R39", "R44")

HOLD_POINTS = [
    ("Before design freeze", "Soil test report, level survey of plot and road, water quality test (TDS, hardness, fluoride)", "Owner, engineer"),
    ("Excavation", "Footing depth and bearing layer seen in the pit; no black soil left under footings", "Structural engineer"),
    ("Before each concrete pour", "Reinforcement, cover blocks, laps and column positions checked; photos taken", "Engineer / site supervisor"),
    ("Plinth", "Anti-termite treatment (certificate), fill compaction, DPC laid and cured", "Supervisor"),
    ("Before plaster", "Conduits, pipes, AC sleeves, mesh over AAC joints; photos with a tape measure in view", "Owner, supervisor"),
    ("Wet rooms", "Waterproofing coats, upturns, 48 h flood test passed before any tile is laid", "Owner, plumber"),
    ("Roof", "Truss holding-down bolts, membrane and insulation, edge tiles clipped, flashing where the front gable and the kitchen wing meet the two-storey wall, valley gutter between them", "Engineer, owner"),
    ("Before handover", "Water test on every floor slope and sill, plumbing pressure test, electrical insulation and earth test", "Owner, MEP"),
]

# ---------- floors: the generic names above (ROOMS, WALLS, ...) hold the floor being drawn ----------
RAILS = []
F1_ROOM_IDS = {r[0] for r in ROOMS_F1}
FLOOR_NAMES = {"G": "Ground floor", "F1": "First floor"}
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
