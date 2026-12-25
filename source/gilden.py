"""Gilden Row. Two-meter shopfronts along a shared eave."""
from source.mesh import box, rod, loft, palette
from source.collision import box as proxy

title = "Gilden Row   /   Town facades"
category = "structure"
sides = (-1,1)
palette.extend("f0cf93 974236 416379 316359 699391".split())


def frame(y):
    for i in sides:
        box(i*.93,y,1.25,.14,.19,2.5,1)
    box(0,y,2.38,1.74,.18,.24,1)


def sash(x,y,z,w,h):
    box(x,y,z,w,.064,h,18)
    for i in sides:
        box(x+i*w*.48,y-.04,z,.054,.067,h,2)
        box(x,y-.05,z+i*h*.48,w+.04,.071,.06,2)
    box(x,y-.051,z,.05,.072,h,3)
    box(x,y-.056,z+.1,w,.076,.04,3)


def entry():
    frame(0)
    for i in sides:
        box(i*.73,.01,1.13,.26,.132,2.26,16)
        box(i*.57,-.021,1.03,.09,.20,2.06,2)
        box(i*.526,.237,1.03,.061,.50,2.06,1)
        box(i*.77,-.011,.19,.30,.26,.38,6)
    box(0,.227,2.16,1.22,.61,.2,1)
    for j in range(7):
        box((j-3)*.14,.45,1.03,.138,.06,2.06,19 if j%2 else 11)
    box(0,.387,1.44,.52,.076,.47,15)
    box(0,.34,1.44,.45,.03,.39,18)
    for i in (-1,0,1):
        box(i*.116,.321,1.44,.024,.035,.395,1)
    box(-.31,.35,.89,.089,.16,.083,15)
    for i in sides:
        box(.30,.392,1.05+i*.74,.37,.073,.064,5)


def stall():
    frame(0)
    box(0,0,.448,1.74,.158,.896,16)
    for j in range(9):
        x=(j-4)*.191
        box(x,-.09,.454,.181,.06,.82,2 if j%2 else 1)
        rod((x,0,2.23),(x,-.81,1.94),.135,9 if j%2 else 8)
        box(x,-.817,1.87,.19,.078,.21,9 if j%2 else 8)
    box(0,-.18,.92,1.85,.64,.096,2)
    for i in sides:
        rod((i*.81,0,.42),(i*.81,-.41,.87),.062,1)
        rod((i*.92,0,1.54),(i*.92,-.70,1.95),.065,1)
    box(0,0,2.196,1.73,.14,.14,16)


def arcade():
    frame(0)
    for i in sides:
        x=i*.93
        box(x,-.97,1.17,.14,.15,2.34,1)
        box(x,-.49,2.34,.14,1.13,.11,2)
        for y in (0,-.97):
            box(x,y,.21,.14,.23,.42,6)
            rod((x,y,1.72),(x-i*.46,y,2.29),.08,2)
        rod((x,-.97,1.7),(x,-.46,2.31),.076,2)
    box(0,-.97,2.33,1.74,.15,.20,1)
    for j in range(6):
        box(0,-.015-j*.19,2.463,2,.188,.074,3)


def oriel():
    frame(0)
    box(0,.017,1.13,1.74,.116,2.26,16)
    for i in sides:
        rod((i*.49,-.06,.065),(i*.49,-.65,.58),.087,2)
        box(i*.655,-.35,1.28,.087,.65,1.38,1)
    box(0,-.37,.61,1.54,.80,.131,2)
    sash(0,-.69,1.32,1.33,1.30)
    for i in sides:
        box(i*.701,-.37,1.32,.025,.44,1.15,18)
        box(i*.723,-.37,1.32,.026,.49,.05,3)
    box(0,-.37,2.013,1.58,.80,.128,1)
    loft([[(x*w,y,z) for x,y in [(-1,front),(1,front),(1,0),(-1,0)]]
          for w,front,z in [(.84,-.86,2.077),(.58,-.23,2.42)]],17)


def jetty():
    box(0,-.25,.093,2,.71,.186,1)
    frame(-.49)
    box(0,-.484,1.23,1.74,.138,2.11,16)
    sash(0,-.59,1.48,.85,1.07)
    for i in sides:
        box(i*.644,-.604,1.48,.342,.11,1.06,19)
        for j in sides:
            box(i*.644,-.659,1.48+j*.34,.345,.045,.067,20)
        rod((i*.83,-.58,.23),(i*.10,-.58,.88),.078,1)
    box(0,-.65,.89,1.72,.28,.09,2)


def dormer():
    box(0,0,.14,2,.17,.28,1)
    for i in sides:
        rod((i*.95,0,.24),(i*.40,0,1.92),.077,1)
        loft([[(x,y,z) for x,y in [(min(i*.37,i*w),-.044),(max(i*.37,i*w),-.044),
                                     (max(i*.37,i*w),.077),(min(i*.37,i*w),.077)]]
              for z,w in [(.27,.954),(1.90,.415)]],16)
        box(i*.384,0,1.04,.095,.18,1.74,2)
        rod((i*.668,-.094,1.69),(i*.054,-.094,2.365),.097,17)
        rod((i*.668,.38,1.69),(i*.054,.38,2.365),.097,17)
        loft([[(x,y,z+delta) for x,y,z in [(min(0,i*.65),-.12,1.73 if i<0 else 2.43),(max(0,i*.65),-.12,2.43 if i<0 else 1.73),(max(0,i*.65),.51,2.43 if i<0 else 1.73),(min(0,i*.65),.51,1.73 if i<0 else 2.43)]] for delta in (0,.065)],17)
    box(0,.182,2.438,.138,.721,.122,1)
    box(0,0,.45,.74,.11,.34,16)
    sash(0,-.03,1.17,.68,1.13)
    loft([[(x*w,y,z) for x,y in [(-1,-.045),(1,-.045),(1,.1),(-1,.1)]]
          for w,z in [(.55,1.725),(.025,2.39)]],16)
    box(0,-.092,1.748,1.20,.099,.084,2)
    box(0,-.091,2.093,.084,.105,.598,1)


items = {
    entry: ("Recessed door","shop oak inset",None,(0,0,0,0)),
    stall: ("Striped stall","market counter awning",None,(-2,0,0,0)),
    arcade: ("Covered arcade","portico walk",None,(2,0,0,0)),
    oriel: ("Oriel window","projecting bay glass",None,(-2,0,2.5,0)),
    jetty: ("Jetty storey","upper shutters overhang",None,(0,0,2.5,0)),
    dormer: ("Dormer front","attic peak roof",None,(2,0,2.5,0)),
}
proxies = {
    "entry":[proxy(0,1.25,-.18,2,2.5,.54)],
    "stall":[proxy(0,.48,.18,2,.96,.64)],
    "arcade":[proxy(i*.91,1.14,y,.18,2.28,.19) for i in sides for y in (0,.97)] + [proxy(0,2.395,.49,2,.21,1.15)],
}
route = [(2,2),(2,-1)]
