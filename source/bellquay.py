"""Diving Bell Cargo Platform. Chamber, lifting frame and transfer deck."""
from math import cos, pi, sin
from source.collision import box as proxy
from source.mesh import box, loft, palette, pot, rod

title = "Diving Bell Cargo Platform"
theme = ["underground", "mining", "waterworks", "salvage"]
category = "structure"
palette.extend("222738 374258 536379 819497 c7d3c4 114551 206b74 30968d 5ebdad a0532d d47a32 f6b446 ffdb7c e35233 a23933 c8fbd4".split())
sides = (-1,1)


def moonpool():
    # Four unobstructed corner pads support the ballast feet around a 1.1 m well.
    for s in sides:
        box(s*.775,0,.12,.45,2,.24,17)
        box(0,s*.775,.12,1.1,.45,.24,18)
        for t in sides:
            box(s*.696,t*.694,.226,.269,.265,.06,26)
            box(s*.698,t*.694,.247,.167,.156,.026,16)
        for i in range(5):
            box(s*.602,(i-2)*.212,.241,.071,.131,.012,27)
            box((i-2)*.212,s*.602,.241,.124,.071,.012,27)
        box(s*.905,0,.243,.109,1.996,.034,22)
        box(0,s*.955,.234,1.863,.052,.021,22)


def chamber():
    # Open underside. An observation band wraps the squared-off service chamber.
    for x in sides:
        for y in sides:
            box(x*.633,y*.639,.093,.215,.202,.186,17)
            box(x*.632,y*.635,.92,.108,.108,1.532,26)
            box(x*.637,y*.638,1.296,.133,.136,.109,27)
        box(x*.596,0,.761,.107,1.26,1.126,22)
        box(0,x*.596,.761,1.192,.107,1.126,22)
        for z in (.236,1.237,1.709):
            box(0,x*.635,z,1.377,.135,.113,25)
            box(x*.635,0,z,.135,1.26,.113,25)
        box(0,x*.582,1.467,1.18,.07,.401,16)
        box(x*.582,0,1.467,.07,1.18,.401,16)
        for p in (-.384,0,.384):
            box(p,x*.636,1.467,.309,.06,.214,24)
            box(x*.636,p,1.467,.06,.309,.214,24)
    for i in range(6):
        x = (i-2.5)*.184
        box(x,-.66,.696,.117,.051,.587,21 if i%2 else 23)
    loft([[(x*r,y*r,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for r,z in [(.704,1.741),(.42,2.019)]],22)
    box(0,0,2.043,.681,.617,.081,17)
    for s in sides:
        box(s*.186,0,2.144,.092,.12,.196,26)
    box(0,0,2.216,.442,.119,.088,27)


def gantry():
    for s in sides:
        x = s*.899
        box(x,0,.086,.202,1.862,.172,18)
        box(x,0,1.537,.123,.268,2.904,21)
        for t in sides:
            rod((x,t*.815,.148),(x,t*.064,1.808),.079,22,4)
            box(x,t*.773,.181,.164,.214,.176,26)
        box(x,0,2.713,.164,.334,.186,26)
    box(0,0,3.008,1.991,.37,.217,21)
    box(0,-.163,3.015,1.674,.082,.089,27)
    for s in sides:
        box(s*.266,0,2.919,.097,.539,.466,18)
        rod((s*.197,0,2.839),(s*.234,0,2.839),.242,25,12)
    rod((-.21,0,2.839),(.21,0,2.839),.153,27,10)
    for x in (-.113,0,.113):
        pot(x,0,2.314,[(0,.026),(.428,.026)],16,7)
    box(0,0,2.307,.412,.166,.094,18)


def apron():
    box(0,0,.087,2,2,.174,17)
    for i in range(8):
        box(0,(i-3.5)*.25,.208,2,.243,.104,18 if i%3 else 19)
    for i in range(5):
        if i != 2:
            box((i-2)*.407,-.827,.26,.229,.063,.012,27)
    for x in (-.927,0,.927):
        box(x,-.935,.697,.075,.088,.966,22)
        box(x,-.935,.297,.14,.129,.154,26)
    box(0,-.935,1.176,2,.108,.085,27)
    box(0,-.935,.709,2,.063,.057,21)
    for s in sides:
        rod((.031*s,-.936,.728),(.887*s,-.936,1.137),.03,21,5)


def turntable():
    box(0,0,.092,2,2,.184,17)
    pot(0,0,.172,[(0,.897),(.088,.897)],21,16)
    pot(0,0,.251,[(0,.81),(.11,.81)],25,16)
    for i in range(16):
        a = i*pi/8
        pot(.748*cos(a),.748*sin(a),.351,[(0,.042),(.037,.042)],27,6)
    pot(0,0,.334,[(0,.686),(.081,.686)],18,16)
    for s in sides:
        box(0,s*.346,.451,1.531,.14,.082,16)
        box(0,s*.346,.493,1.534,.081,.018,19)
        for t in sides:
            box(.746*s,.346*t,.453,.064,.154,.098,27)
    box(0,0,.422,.61,.1,.034,20)
    for s in sides:
        rod((.043,s*.169,.423),(.277,0,.423),.041,20,5)


def conveyor():
    box(0,0,.09,2,2,.18,17)
    for s in sides:
        box(0,s*.609,.312,1.924,.144,.302,22)
        box(0,s*.618,.467,1.926,.131,.057,26)
        for i in range(6):
            box((i-2.5)*.312,s*.687,.314,.184,.037,.097,16)
    for i in range(8):
        x = (i-3.5)*.24
        rod((x,-.615,.39),(x,.615,.39),.112/cos(pi/8),19 if i%2 else 18,8)
        for s in sides:
            rod((x,.653*s,.39),(x,.723*s,.39),.05,27,8)
    box(.899,0,.53,.116,1.239,.103,29)


def capsule():
    # Flat pallet runners rest directly on the conveyor rollers.
    for s in sides:
        box(0,s*.346,.078,1.302,.14,.156,17)
        box(.469*s,0,.175,.123,1.051,.113,18)
    rod((-.577,0,.598),(.577,0,.598),.413,26,12)
    for s in sides:
        rod((s*.564,0,.598),(s*.671,0,.598),.446,17,12)
        rod((s*.648,0,.598),(s*.717,0,.598),.349,22,12)
        rod((s*.686,0,.598),(s*.748,0,.598),.172,24,10)
        rod((s*.303,0,.598),(s*.398,0,.598),.441,21,12)
        box(.347*s,0,1.081,.079,.146,.201,27)
    box(0,0,1.158,.756,.123,.061,25)
    box(0,-.401,.602,.388,.052,.202,16)
    box(0,-.438,.603,.251,.032,.074,28)


def beacon():
    for s in sides:
        box(0,s*.713,.076,.448,.244,.152,17)
        box(0,s*.713,1.234,.127,.125,2.272,22)
        box(0,s*.713,.468,.193,.178,.562,25)
        rod((0,s*.695,2.19),(0,s*.442,2.366),.077,21,4)
        for z in (.259,.639,1.947):
            box(0,s*.71,z,.182,.162,.078,27)
    box(0,0,2.398,.234,1.622,.174,18)
    for s in sides:
        pot(0,s*.436,2.472,[(0,.186),(.091,.186)],17,10)
        pot(0,s*.436,2.551,[(0,.151),(.233,.128),(.312,.051)],29 if s<0 else 31,10)
    box(0,0,2.272,.291,.639,.22,16)
    for i in range(3):
        box(0,(i-1)*.176,2.266,.317,.127,.109,31)


items = {
    moonpool: ("Diving well collar","moonpool hatch berth",None,(-2,1,0,0)),
    chamber: ("Open bottom service chamber","ballast diving bell",(1.382,2.043,1.382),(-2,1,.26,0)),
    gantry: ("Bell suspension gantry","winch bracing cable",None,(-2,1,.26,0)),
    apron: ("Braced handling apron","deck walkway rails",None,[(i,-1,0,0) for i in (-2,0,2)]),
    turntable: ("Indexed cargo turntable","transfer rail alignment",(2,.416,2),(0,1,0,0)),
    conveyor: ("Pallet receiver rollers","loading stop conveyor",(2,.502,2),(2,1,0,0)),
    capsule: ("Sealed freight capsule","waterproof pallet cargo",(1.42,1.047,.931),(2,1,.502,0)),
    beacon: ("Twin signal arch","beacon work lights",None,(0,-1,.26,0)),
}
proxies = {
    "moonpool": [proxy(s*.775,.13,0,.45,.26,2) for s in sides]+
                [proxy(0,.13,s*.775,1.1,.26,.45) for s in sides],
    "gantry": [proxy(s*.899,1.493,0,.19,2.986,.55) for s in sides]+
              [proxy(0,3.008,0,1.99,.212,.363)],
    "apron": [proxy(0,.13,0,2,.26,2), proxy(0,.716,.932,1.968,.92,.094)],
    "beacon": [proxy(0,1.162,s*.713,.173,2.324,.196) for s in sides]+
              [proxy(0,2.312,0,.237,.236,1.602)],
}
route = [(-2.809,1),(2.809,1)]
route_height = 1.17
