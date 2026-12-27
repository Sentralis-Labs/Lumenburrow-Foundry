from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("202334 343d4b 455967 6b8182 96a49b b8b393 533629 a76b37 e0ad52 257172 419697 7e4233".split())
theme = ["fantasy","waterworks","underground"]
category = "structure"


title = "High Water Refuge Bays"


def shelf():
    box(0,0,.134,2,2,.268,17)
    box(0,0,.304,2,2,.112,19)
    for i in range(5):
        box(0,.885,.583+i*.45,2,.23,.449,18+i%2)
    for x in (-.897,.897):
        box(x,.54,1.391,.202,.731,2.069,17)
        box(x,.54,2.499,.206,.784,.162,21)
    box(0,.583,2.648,2,.826,.174,18)
    for i in range(5):
        box((i-2)*.361,-.985,.306,.241,.04,.095,24)


def sling():
    shelf()
    for x in (-.775,.775):
        rod((x,.21,2.27),(.623*x,.364,1.11),.042,23)
    for i in range(9):
        x=(i-4)*.154
        box(x,.369,.904+.627*x*x,.167,.615,.184,26)


def ladder():
    shelf()
    for x in (-.351,.351):
        box(x,.556,1.458,.089,.102,2.237,23)
    for i in range(7):
        rod((-.362,.544,.586+.297*i),(.362,.544,.586+.297*i),.049,24,8)


def hood():
    shelf()
    for x in (-.893,.893):
        box(x,-.291,1.431,.157,1.172,2.15,18)
        rod((x,-.854,1.96),(x,.148,2.533),.106,23)
    box(0,-.364,2.584,2,1.212,.183,19)
    for i in range(5):
        box((i-2)*.376,-.383,2.722,.349,1.217,.116,20)


def locker():
    shelf()
    box(0,.481,1.274,1.279,.599,1.842,25)
    for x in (-.319,.319):
        box(x,.169,1.27,.578,.09,1.719,26)
        for i in range(3):
            box(x,.115,1.75+.084*i,.382,.044,.04,16)
        box(x*.419,.088,1.192,.062,.102,.274,24)


def stretcher():
    shelf()
    for x in (-.322,.322):
        rod((x,.147,.362),(x,.659,2.344),.048,23,8)
    for i in range(9):
        box(0,.231+i*.044,.682+i*.171,.669,.106,.181,21 if i not in (2,7) else 27)


def beacon():
    shelf()
    for i in range(3):
        box(0,.697,1.209+i*.449,.229,.234,.219,22)
        rod((0,.614,1.209+i*.449),(0,.193,1.209+i*.449),.199,(10,24,13)[i],8)
    for x in (-.36,.36):
        rod((x,.313,.35),(x,.313,2.621),.043,20)


def mooring():
    shelf()
    for x in (-.877,.877):
        pot(x,-.583,.34,[(0,.121),(.124,.121),(.18,.073),(.726,.073),(.75,.122),(.871,.122)],23,8)
        rod((x,-.901,1.042),(x,-.273,1.042),.056,24,8)
    for z in (.72,1.009):
        box(0,.695,z,1.68,.231,.15,22)


def cradle():
    shelf()
    for x in (-.47,.47):
        box(x,.434,.614,.149,.61,.52,22)
    rod((-.739,.425,1.099),(.739,.425,1.099),.309,25,12)
    for x in (-.541,.541):
        rod((x-.046,.425,1.099),(x+.046,.425,1.099),.347,24,12)
    rod((0,.425,1.35),(0,.425,1.617),.113,23,8)


floor=proxy(0,.18,0,2,.36,2)
proxies={k:[floor,proxy(0,1.546,-.53,2,2.372,.94)] for k in
         "sling ladder locker stretcher beacon mooring cradle hood".split()}
proxies["hood"] += [proxy(0,2.61,.475,2,.22,.94)]
for s in (-1,1):
    proxies["hood"].append(proxy(s*.898,1.425,.46,.172,2.13,.91))
    proxies["mooring"].append(proxy(s*.877,.784,.583,.224,.848,.321))


items = {
    sling: ("Rescue sling berth","hammock",None,(-3,2.18,0,0)),
    ladder: ("Escape rung alcove","ascent",None,(-1,2.18,0,0)),
    hood: ("Covered refuge entrance","shelter",None,(1,2.18,0,0)),
    locker: ("Dry kit cupboard","supplies",None,(3,2.18,0,0)),
    stretcher: ("Upright rescue litter","medical",None,(-3,-2.18,0,0)),
    beacon: ("Evacuation light stack","signal",None,(-1,-2.18,0,0)),
    mooring: ("Rescue boat tie up","docking",None,(1,-2.18,0,0)),
    cradle: ("Emergency air reserve","breathing",None,(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
