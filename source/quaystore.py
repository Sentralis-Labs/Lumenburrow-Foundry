"""Flood bays on 3 m pitch. Plank deck at 1.2 m, gallery seat at 4 m."""
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("302630 48302c 6c3d2b a46138 c48a48 e8b961 f7e0a4 123740 17565a 248180 60ada0 744442 b35337 de9e41 4b535c 868c89".split())
sides = (-1,1)
theme = ["medieval","river","warehouse"]

title = "Raised River Warehouse Foundations and Flood Bays"


def trestle():
    for y in (-1.103,1.103):
        box(0,y,.856,2.298,.222,.197,18)
    for s in sides:
        x = 1.164*s
        for y in (-1.103,1.103):
            pot(x,y,0,[(0,.311),(.221,.256),(.311,.209)],30,8)
            box(x,y,.533,.281,.296,.614,17)
            for z in (.354,.743):
                box(x,y,z,.311,.327,.09,16)
            rod((x,y,.416),(.547*s,y,.809),.14,18)
            rod((x,y,.399),(x,y*.386,.867),.123,18)
        box(x,0,.88,.339,2.885,.16,17)


def grating():
    for s in sides:
        box(0,s*1.041,.069,3,.29,.138,17)
    for i in range(15):
        x = (i-7)*.2
        box(x,0,.187,.19,3,.102,19+i%2)
        for y in (-1.041,1.041):
            box(x,y,.231,.068,.086,.018,17)
    for y in (-1.462,1.462):
        box(0,y,.112,3,.076,.074,16)


def timbers():
    for s in sides:
        box(s*1.396,0,1.3,.208,.258,2.6,17)
        box(s*1.396,0,.156,.208,.322,.312,16)
        rod((s*1.389,0,2.068),(s*.87,0,2.687),.115,18)
    box(0,0,2.692,3,.295,.216,17)


def sluice():
    timbers()
    box(0,0,1.678,2.644,.144,1.884,20)
    box(0,0,.724,2.785,.243,.162,18)
    for x in range(-7,8):
        box(x*.176,0,.343,.056,.13,.686,30)
    for s in sides:
        rod((0,-.093,.739),(s*1.341,-.093,2.545),.099,17)
    for i in range(8):
        box(0,-.088,.929+i*.215,.33,.109,.093,19)
    box(0,-.154,1.638,.212,.103,1.65,18)


def portal():
    timbers()
    for s in sides:
        x = s*1.145
        box(x,0,1.306,.309,.182,2.612,24)
        box(s*.957,0,1.213,.101,.241,2.426,18)
        for i in range(6):
            box(x,-.097,.261+i*.374,.195,.077,.17,25)
        for z in (.14,2.38):
            box(s*1.171,-.111,z,.467,.107,.091,29)
    box(0,0,2.485,2.19,.198,.232,18)
    for x in (-.718,-.359,0,.359,.718):
        rod((x,-.085,2.488),(x,-.147,2.488),.069,21,6)


def stoplogs():
    timbers()
    for i in range(10):
        box(0,0,.1295+.257*i,2.622,.129,.256,18+i%3)
    for s in sides:
        for i in range(4):
            x = s*(.17+.33*i)
            box(x,-.089,1.884,.324,.069,1.308,24+i%2)
        for z in (1.391,2.398):
            box(s*.672,-.142,z,1.25,.096,.087,17)
        rod((s*.131,-.175,2.38),(s*1.194,-.175,1.41),.065,16)
        for z in (.181,.949):
            box(s*.881,-.072,z,.173,.127,.225,30)
            rod((s*.881,-.134,z),(s*.881,-.189,z),.043,21,8)
    box(0,-.104,1.164,2.734,.176,.141,16)


def stairs():
    for i in range(8):
        y = (i-3.5)*.294
        h = (i+1)*.15
        box(0,y,(h-.012)/2,1.789,.294,h-.012,17 if i%2 else 18)
        box(0,y-.083,h-.039,1.808,.128,.074,20)
        for s in sides:
            box(s*.779,y-.032,h-.017,.071,.211,.034,21)
    for s in sides:
        for i in (0,3,7):
            box(s*.858,(i-3.5)*.294,.561+i*.15,.096,.098,.89,16)
        rod((s*.858,-1.103,.964),(s*.858,1.103,2.09),.087,19)


def icebreaker():
    loft([[(x*w,y*d,z) for x,y in [(-1,1),(0,-1),(1,1)]]
          for w,d,z in [(.674,.44,0),(.518,.44,.688),(.431,.387,.85)]],30)
    for s in sides:
        rod((0,-.423,.193),(s*.615,.402,.193),.068,16)
        rod((0,-.388,.659),(s*.48,.407,.659),.061,16)
    box(0,.171,.873,.461,.283,.116,31)


def floodboard():
    for x in (-.417,.417):
        box(x,0,.079,.171,.447,.158,17)
        box(x,0,.57,.102,.129,1.082,18)
    for i in range(5):
        box(0,0,.243+i*.181,.793,.11,.177,19+i%2)
    box(0,0,1.128,1.085,.232,.131,16)
    for x in (-.419,.419):
        box(x,-.077,.617,.085,.042,.944,29)
        for z in (.225,.617,1.009):
            rod((x,-.081,z),(x,-.13,z),.029,16,6)


items = {
    trestle: ("Tarred pier undercroft","foundation pile brace",None,[(x,0,0,0) for x in (-3,0,3)]),
    grating: ("Drainage plank stage","slotted floor",(3,.24,3),[(x,0,.96,0) for x in (-3,0,3)]),
    sluice: ("Scupper vent wall","flood grate", (3,2.8,.261),(-3,0,1.2,0)),
    portal: ("Raised freight entrance","lintel door",None,(0,0,1.2,0)),
    stoplogs: ("Shutter and stop logs","flood bulkhead",(3,2.8,.295),(3,0,1.2,0)),
    stairs: ("River approach stair","stairs oak",None,(0,-2.676,0,0)),
    icebreaker: ("Upstream ice splitter","breakwater stone",(1.118,.828,.789),(-3,-1.883,0,0)),
    floodboard: ("Spare barrier panels","shoring planks",(.971,1.128,.241),(3,-1.151,1.2,0)),
}
proxies = {
    "trestle": [proxy(s*1.164,.43,y,.413,.86,.427) for s in sides for y in (-1.103,1.103)]+
               [proxy(s*1.164,.88,0,.339,.16,2.885) for s in sides],
    "portal": [proxy(s*1.201,1.184,0,.598,2.368,.284) for s in sides]+[proxy(0,2.584,0,3,.432,.293)],
    "stairs": [proxy(0,(i+1)*.075,(3.5-i)*.294,1.62,(i+1)*.15,.294) for i in range(8)]+
              [proxy(s*.858,1.037,0,.092,1.7,2.194) for s in sides],
}
route = [(0,1.102),(0,-1.084)]
route_height = 2.11
