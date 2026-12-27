"""Gothic Council Ribs and Ceiling Bays. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("171820 292935 373849 4b495b 666374 908891 c7b8ae eaddbf 402534 622435 952c46 c64157 75422a ab7438 e4b55f ffdd89".split())
theme = ["gothic","council","hall"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Gothic Council Ribs and Ceiling Bays"


def paving():
    box(0,0,.059,3,3,.118,18)
    for i in range(5):
        box(0,(i-2)*.6,.137,3,.595,.046,19 if i%2 else 20)
    for s in sides:
        box(0,s*.821,.156,3,.043,.015,30)


def shaft():
    for s in sides:
        y=s*1.241
        pot(0,y,0,[(0,.251),(.214,.251),(.37,.174),(2.363,.174),
                   (2.49,.253),(2.718,.247),(2.83,.198),(3,.26)],19,8)
        for t in sides:
            pot(t*.174,y,0,[(0,.107),(.271,.093),(2.531,.059)],18,6)
        box(0,y,2.838,1.046,.345,.213,17)
        box(0,y,2.798,1.072,.364,.051,30)
    box(0,0,2.932,.217,2.57,.136,18)


def rib(x,y,u,v,z,r=.11):
    rod((x,y,.099),(x*.77,y*.77,.439),r,19,6)
    rod((x*.77,y*.77,.439),(u,v,z),r,20,6)


def top():
    for s in sides:
        box(0,s*1.239,.081,3,.407,.162,18)
        box(0,s*1.239,.159,3,.442,.067,29)


def fan():
    top()
    for s in sides:
        for x in (-1.294,-.659,0,.659,1.294):
            rib(x,s*1.24,0,0,1.041)
    pot(0,0,.774,[(0,.07),(.275,.254),(.363,.234)],26,8)


def ridge():
    top()
    for x in (-1.235,0,1.235):
        for s in sides:
            rod((x,s*1.24,.11),(x,s*.93,.632),.104,19,6)
            rod((x,s*.93,.632),(x,0,1.231),.104,20,6)
    box(0,0,1.243,3,.247,.159,25)
    box(0,0,1.338,3,.114,.062,30)


def star():
    top()
    for s in sides:
        for t in sides:
            rib(s*1.31,t*1.247,s*.062,t*.062,1.056)
            rod((0,t*1.247,.123),(s*.619,0,.857),.063,30,6)
            rod((s*.619,0,.857),(0,0,1.057),.051,30,6)
    pot(0,0,.819,[(0,.081),(.183,.172),(.321,.097)],27,6)


def foot():
    box(0,0,.104,1.211,.496,.208,18)
    box(0,0,.242,1.118,.437,.088,25)
    for x in (-.422,0,.422):
        box(x,-.251,.093,.099,.029,.116,30)


def wing():
    box(0,0,.061,1.048,.335,.122,17)
    for i in range(5):
        x=(i-2)*.214
        pot(x,0,.102,[(0,.076),(.51,.043),(.638,.073),(.787,.013)],19,6)
    box(0,0,.604,1.112,.177,.103,26)


def torch():
    pot(0,0,0,[(0,.216),(.176,.233),(.329,.112),(.94,.08),(1.153,.229)],18,8)
    pot(0,0,1.132,[(0,.24),(.061,.212),(.213,.116),(.347,.017)],31,7)
    for s in sides:
        rod((0,0,.663),(s*.286,0,1.261),.041,30,6)

items = {
    paving: ("Brass aisle paving","floor",(3,.16,3),[(x,0,0,0) for x in (-3,0,3)]),
    shaft: ("Paired ceiling shafts","columns",None,[(x,0,0.16,0) for x in (-3,0,3)]),
    fan: ("Converging fan ribs","fan vault",(3,1.145,2.92),(-3,0,3.16,0)),
    ridge: ("Red ridge ceiling","ridge bay",(3,1.369,2.92),(0,0,3.16,0)),
    star: ("Brass star tracery","star vault",(3,1.141,2.92),(3,0,3.16,0)),
    foot: ("Tiered seat plinth","footing",(1.211,.286,.496),(-2.11,-1.116,0.16,0)),
    wing: ("Pierced bench wing","end screen",(1.112,.886,.336),(.89,-1.152,0.16,0)),
    torch: ("Flame pedestal","light",(.48,1.479,.48),(3.89,-1.162,0.16,0)),
}
proxies = {"shaft":[proxy(0,1.5,s*1.241,.526,3,.511) for s in sides]+[proxy(0,2.932,0,.217,.136,2.57)]}
route = [(-4.128,0),(4.128,0)]
route_height = 1.070
