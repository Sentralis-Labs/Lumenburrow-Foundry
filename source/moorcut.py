"""Moorcut. Harvest trenches with a two meter course and a shared waterline."""
from source.mesh import box, rod, palette
from source.collision import box as proxy

title = "Moorcut   /   Peat banks"
category = "structure"
theme = ["historical","rural","moor"]
palette.extend("352538 563531 774639 a36a43 635f33 888c42 c0b25b e4c885 25515a 4f8985 926039 d6a465".split())


def channel():
    box(0,0,.065,2,2,.13,16)
    box(0,0,.137,2,.86,.023,24)
    for y in (-.715,.715):
        box(0,y,.224,2,.57,.326,17)
        box(0,y,.401,2,.57,.063,20)
    for i in range(3):
        box(-.543+i*.383,.153-i*.165,.149,.261,.046,.009,25)


def face():
    channel()
    for j in range(3):
        for i in range(5-j):
            x=-.797+.399*i
            box(x,.712,.525+j*.205,.397,.556,.213,17+(i+j)%3)
            if i==4-j or j==2:
                box(x,.712,.65+j*.205,.396,.557,.049,20+i%2)
    box(.598,-.665,.51,.622,.274,.182,18)


def end():
    channel()
    for i in range(4):
        box(.098+i*.252,0,.257+i*.047,.26,.873,.254+i*.094,18+i%2)
    for i in range(5):
        box(.751,-.361+i*.179,.726,.081,.085,.184+i%2*.118,21)


def roots():
    channel()
    box(0,.727,.761,2,.536,.696,18)
    box(0,.713,1.112,2,.563,.133,21)
    for i in range(4):
        x=-.721+i*.463
        rod((x,.43,1.149),(x+.093,.387,.773),.057,19,6)
        for s in (-1,1):
            rod((x+.093,.387,.773),(x+.093+s*.142,.382,.522+.067*s),.034,23,5)


def run():
    channel()
    for s in (-1,1):
        for i in range(6):
            x=-.821+i*.327
            box(x,s*.417,.307,.289,.076,.344,26+i%2)
        box(0,s*.386,.369,1.997,.061,.07,16)


def planks():
    channel()
    for x in (-.412,.412):
        box(x,0,.431,.107,1.954,.106,26)
    for i in range(8):
        box(0,-.875+.25*i,.511,1.132,.239,.086,27 if i%3 else 19)
        for s in (-1,1):
            pothead=s*.412
            box(pothead,-.875+.25*i,.555,.041,.041,.01,16)


def field():
    box(0,0,.134,2,2,.268,17)
    box(0,0,.298,2,2,.093,21)
    for i in range(4):
        for j in range(3):
            x=-.737+i*.488
            y=-.618+j*.615
            box(x,y,.432,.405,.216,.198,18+(i+j)%2)
            box(x,y,.602,.188,.412,.159,17)


items = {
    face: ("Cutting face","turf excavation",None,(-4,0,0,0)),
    run: ("Lined drain","ditch sluice",None,(-2,0,0,0)),
    planks: ("Access crossing","footbridge",None,(0,0,0,0)),
    roots: ("Root exposure","soil bank",None,(2,0,0,0)),
    end: ("Ditch head","step termination",None,(4,0,0,0)),
    field: ("Drying field","sod rows",(2,.668,2),(-3,-2.43,0,0)),
}
proxies = {fn.__name__:[proxy(0,.209,.715,2,.418,.57),proxy(0,h/2,-.715,2,h,.57)]
           for fn,h in [(face,1.085),(run,.481),(roots,1.178),(end,.432)]}
proxies["end"].append(proxy(.491,.317,0,1.018,.634,.86))
proxies["planks"] = [proxy(0,.277,0,1.132,.554,2)]
route_height = 1.464
route = [(0,1.43),(0,-1.43)]
