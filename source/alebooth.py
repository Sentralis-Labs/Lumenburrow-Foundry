"""Tavern private dining bays. Author in metres with Z up."""
from source.collision import box as proxy
from source.mesh import box, loft, palette, pot, rod

title = "Tavern Dining Alcoves"
theme = ["medieval", "tavern", "interior"]
category = "furniture"
D, O, H, P, G, R, A, B, C, W = range(len(palette), len(palette)+10)
palette.extend("4a261d 894329 c67836 f9deb4 225953 9c2538 f2b650 552137 8cd7be fff1d3".split())
sides = (-1, 1)


def frame():
    for s in sides:
        box(s*.918, 0, 1.3, .164, .224, 2.6, D)
        for z in (.133, 2.358):
            box(s*.91, -.111, z, .159, .047, .132, H)
    box(0, 0, 2.491, 1.681, .221, .218, O)
    box(0, -.103, 2.415, 1.688, .081, .069, H)


def plaster():
    frame()
    box(0, 0, 1.197, 1.68, .123, 2.394, P)
    box(0, -.062, .623, 1.681, .066, 1.246, O)
    box(0, -.099, 1.228, 1.676, .087, .093, H)


def snug():
    plaster()
    box(0, -.339, .214, 1.66, .543, .428, D)
    for x in (-.555, 0, .555):
        box(x, -.615, .227, .506, .045, .239, O)
        box(x, -.645, .249, .103, .038, .049, A)
        box(x, -.359, .464, .549, .514, .109, R)
        box(x, -.135, .829, .542, .116, .622, B)
        for z in (.72, .948):
            rod((x, -.19, z), (x, -.216, z), .028, A, 6)
    for s in sides:
        box(s*.781, -.37, .641, .102, .582, .456, O)
        box(s*.781, -.386, .881, .128, .641, .063, H)
        rod((s*.774, -.108, 1.87), (s*.344, -.108, 2.376), .081, O)
    box(0, -.217, 2.292, 1.667, .438, .13, D)
    for i in range(7):
        box((i-3)*.237, -.396, 2.206, .216, .084, .151, R if i%2 else B)
    rod((0, -.053, 1.747), (0, -.128, 1.747), .276, H, 8)
    rod((0, -.124, 1.747), (0, -.153, 1.747), .216, G, 8)
    box(0, -.16, 1.717, .084, .021, .213, A)


def oriel():
    frame()
    box(0, 0, .38, 1.68, .147, .76, P)
    box(0, 0, 2.273, 1.68, .146, .234, P)
    for s in sides:
        box(s*.732, 0, 1.458, .219, .159, 1.405, P)
        box(s*.633, -.068, 1.431, .102, .156, 1.449, O)
    box(0, -.139, .739, 1.48, .477, .101, H)
    box(0, -.024, 2.128, 1.427, .201, .113, O)
    for i in range(3):
        x = (i-1)*.4
        box(x, 0, 1.437, .405, .046, 1.341, C if i!=1 else W)
        for s in sides:
            box(x+s*.189, -.021, 1.453, .035, .084, 1.354, D)
            for z in (1.122, 1.769):
                rod((x, -.033, z-.316), (x+s*.181, -.033, z), .023, G)
                rod((x+s*.181, -.033, z), (x, -.033, z+.316), .023, G)
    box(0, -.043, 1.442, 1.219, .081, .058, O)
    for s in sides:
        box(s*.536, -.207, .24, .143, .359, .48, D)
    box(0, -.307, .429, 1.276, .494, .11, H)
    box(0, -.32, .501, 1.201, .437, .097, G)


def drape():
    frame()
    for s in sides:
        box(s*.708, 0, 1.199, .271, .131, 2.398, P)
        box(s*.558, -.032, 1.153, .096, .213, 2.306, O)
        # Separate convex folds cinched midway by brass ties.
        for i in range(3):
            x = s*(.656+i*.091)
            y = -.169-i*.021
            for za, zb, wa, wb, xa, xb in [(.124,1.113,.12,.054,x,s*(.746+i*.034)),
                                              (1.094,2.31,.054,.132,s*(.746+i*.034),x-.069*s)]:
                loft([[(cx+a*w/2, y+b*.05, z) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                      for cx,w,z in [(xa,wa,za),(xb,wb,zb)]], R if i!=1 else B)
        box(s*.766, -.179, 1.105, .233, .191, .092, A)
    box(0, -.018, 2.307, 1.689, .271, .177, D)
    rod((-.932, -.196, 2.326), (.932, -.196, 2.326), .055, H, 8)
    for i in range(7):
        box((i-3)*.218, -.178, 2.261, .205, .083, .207 if i%2 else .156, R)


def dresser():
    plaster()
    box(0, -.215, .449, 1.493, .376, .898, D)
    box(0, -.241, .913, 1.551, .467, .105, H)
    for s in sides:
        box(s*.359, -.414, .461, .649, .062, .692, O)
        box(s*.133, -.454, .638, .062, .046, .139, A)
        box(s*.689, -.141, 1.541, .084, .207, 1.243, D)
    for z in (1.419, 2.071):
        box(0, -.164, z, 1.431, .331, .077, O)
    for i in range(3):
        x = (i-1)*.393
        rod((x, -.083, 1.627), (x, -.177, 1.627), .182, W, 10)
        rod((x, -.168, 1.627), (x, -.197, 1.627), .129, C, 10)
    box(0, -.24, 1.529, 1.37, .053, .058, H)
    for x in (-.442, .08, .329):
        pot(x, -.281, .957, [(0,.067),(.151,.092),(.208,.048),(.307,.048)], G, 8)
        pot(x, -.281, 1.222, [(0,.055),(.043,.055)], A, 8)


def booth():
    # Two opposing cheek benches, joined by an end panel and fixed table.
    box(0, .722, .602, 1.892, .113, 1.204, D)
    box(0, .73, 1.226, 1.961, .163, .086, H)
    for s in sides:
        box(s*.932, -.018, .546, .103, 1.506, 1.092, O)
        box(s*.932, -.014, 1.111, .128, 1.572, .074, H)
        box(s*.742, -.019, .212, .41, 1.413, .424, O)
        box(s*.739, -.019, .458, .435, 1.416, .106, G)
        for y in (-.51, -.025, .46):
            box(s*.859, y, .766, .096, .461, .503, G)
            box(s*.989, y, .648, .019, .055, .798, D)
        box(s*.924, -.751, .532, .139, .094, 1.064, D)
    box(0, -.357, .354, .143, .167, .708, D)
    box(0, -.357, .073, .593, .221, .14, O)
    for i in range(3):
        box((i-1)*.244, .081, .736, .239, 1.339, .11, H)
    box(0, .196, .679, .234, 1.019, .121, O)


def lattice():
    # Fixed triptych. Side leaves turn inward and meet the hinge spines.
    for s in sides:
        for x,y in ((.374, .124),(.898,-.183)):
            box(x*s, y, .864, .082, .089, 1.728, D)
            box(x*s, y, .044, .139, .33, .088, O)
            pot(x*s, y, 1.715, [(0,.081),(.091,.05),(.126,.018)], A, 6)
        for z in (.19, .631, 1.616):
            rod((s*.371,.124,z), (s*.903,-.183,z), .066, O)
        for i in range(1,5):
            t = i/5
            box(s*(.371+.532*t), .124-.307*t, .899, .044, .052, 1.452, G)
    for z in (.19,.631,1.616):
        box(0,.124,z,.764,.103,.084,O)
    box(0,.124,.401,.724,.063,.421,H)
    for z in (.89,1.358):
        for s in sides:
            rod((0,.12,z-.244),(s*.35,.12,z),.035,G)
            rod((s*.35,.12,z),(0,.12,z+.244),.035,G)


def rail():
    for s in sides:
        box(s*.901, 0, .537, .138, .138, 1.074, D)
        box(s*.901, 0, .057, .18, .392, .114, H)
        pot(s*.901, 0, 1.056, [(0,.099),(.111,.099),(.196,.043)], O, 6)
        pot(s*.901, 0, 1.218, [(0,.062),(.071,.062)], A, 6)
    box(0,0,.183,1.771,.139,.104,O)
    box(0,0,1.013,1.962,.202,.109,H)
    for i in range(5):
        x = (i-2)*.316
        box(x,0,.597,.071,.071,.756,D)
        pot(x,0,.462,[(0,.052),(.094,.083),(.24,.059)],O,6)
        box(x,0,.751,.097,.098,.081,H)


def supper():
    pot(0,0,0,[(0,.334),(.076,.334),(.139,.187)],D,10)
    pot(0,0,.124,[(0,.133),(.513,.133)],O,8)
    pot(0,0,.451,[(0,.174),(.074,.174)],H,8)
    pot(0,0,.591,[(0,.147),(.087,.316)],D,8)
    pot(0,0,.669,[(0,.498),(.094,.498)],H,12)
    for s in sides:
        pot(s*.248,-.033,.755,[(0,.108),(.051,.161)],W,10)
        pot(s*.258,.181,.753,[(0,.052),(.143,.061)],G,8)
    pot(0,.109,.752,[(0,.044),(.218,.057)],A,8)
    pot(0,.109,.959,[(0,.038),(.142,.038)],W,8)


items = {
    snug: ("Crested canopy settle", "bench cushion canopy", None, (-3, 1.81, 0, 0)),
    dresser: ("Inset plate dresser", "alcove shelves dining", None, (-1, 1.81, 0, 0)),
    drape: ("Tied curtain entry", "passage drapery privacy", None, (1, 1.81, 0, 0)),
    oriel: ("Diamond pane window seat", "glass seat mullions", None, (3, 1.81, 0, 0)),
    booth: ("Opposed dining booth", "table facing benches", None, (-3, -1.231, 0, 0)),
    lattice: ("Three leaf lattice screen", "divider privacy", None, (3, -1.194, 0, 0)),
    rail: ("Turned spindle partition", "rail divider", (1.922,1.069,.173), (-1, -1.194, 0, 0)),
    supper: ("Candlelit pedestal for two", "platter cup", (.876,.754,.876), (-3, .545, 0, 0)),
}
categories = {key:"structure" for key in ("snug","dresser","drape","oriel")}
sockets = {key:{"left":(-1,0,0),"right":(1,0,0),"top":(0,2.6,0)} for key in categories}
proxies = {
    "snug": [proxy(0,1.3,0,2,2.6,.203), proxy(0,.258,.362,1.66,.516,.522),
             proxy(0,2.261,.267,1.648,.199,.318)],
    "dresser": [proxy(0,1.3,0,2,2.6,.203), proxy(0,.481,.282,1.526,.962,.362),
                proxy(0,1.524,.199,1.431,1.124,.193)],
    "drape": [proxy(s*.75,1.3,.051,.5,2.6,.301) for s in sides]
             + [proxy(0,2.374,.051,1,.452,.301)],
    "oriel": [proxy(0,1.3,0,2,2.6,.203), proxy(0,.265,.316,1.284,.53,.419),
              proxy(0,.738,.232,1.456,.097,.248)],
    "booth": [proxy(s*.763,.535,.023,.441,1.07,1.469) for s in sides]
             + [proxy(0,.619,-.718,1.926,1.238,.111), proxy(0,.387,-.064,.717,.774,1.28)],
    "lattice": [proxy(0,.846,-.124,.817,1.692,.126)]
               + [proxy(s*.643,.854,.028,.528,1.708,.327) for s in sides],
}
route = [(1, 2.16), (1, -2.68)]
