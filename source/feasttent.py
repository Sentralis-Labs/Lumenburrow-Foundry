"""Medieval Banquet Pavilion. Three metre canopy bays with open fronts."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("361a29 643339 985034 b96b3b d99448 eabd6f f8d997 fff0cb 691e40 9d2542 cd3e45 214555 387d7d 568044 804996 ebaa2b".split())
theme=["classic","banquet","medieval"]


def gem(x,y,z,r):
    loft([[(x+d,k,z+h) for d,h in [(0,-r),(r*.66,0),(0,r),(-r*.66,0)]] for k in (y+.033,y-.033)],31)


title="Medieval Banquet Pavilion"
category="structure"


def canopy():
    for s in (-1,1):
        for t in (-1,1):
            x,y=s*1.389,t*1.371
            rod((x,y,0),(x,y,2.471),.098,17,8)
            pot(x,y,.24,[(0,.108),(.133,.108)],31,8)
        box(0,s*1.371,2.316,3,.116,.139,18)
    for i in range(8):
        x=-1.5+i*.375
        for s in (-1,1):
            loft([[(x+d,y,3.338-.642*abs(y)+h) for d,y in [(0,min(0,1.5*s)),(.375,min(0,1.5*s)),(.375,max(0,1.5*s)),(0,max(0,1.5*s))]] for h in (0,.074)],25 if i%2 else 23)
            loft([[(x+d,y,z) for d,z in [(0,2.399),(.184,2.119),(.375,2.399)]] for y in [s*1.449+.047,s*1.449-.047]],25 if i%2 else 23)
    box(0,0,3.401,3,.137,.11,20)


def endbay():
    canopy()
    box(1.387,0,1.179,.111,2.851,2.358,24)
    loft([[(x,y,z) for y,z in [(-1.488,2.342),(1.488,2.342),(0,3.367)]] for x in (1.332,1.447)],25)
    for y in (-.937,0,.937):
        box(1.319,y,1.218,.063,.611,2.234,27)
        rod((1.307,y,1.39),(1.249,y,1.39),.222,31,8)


def herald():
    box(0,0,.081,2.997,.527,.162,17)
    for x in (-1.394,1.394):
        rod((x,0,.108),(x,0,2.381),.073,18,7)
    rod((-1.5,0,2.251),(1.5,0,2.251),.057,20,7)
    for i in range(3):
        x=(i-1)*.87
        box(x,0,1.442,.741,.083,1.621,25 if i==1 else 27)
        gem(x,-.066,1.512,.37)
        for z in (.767,2.037):
            box(x,-.05,z,.742,.029,.066,22)


def dais():
    box(0,0,.151,3,1.488,.302,18)
    box(0,0,.321,3,1.492,.068,21)
    box(0,0,.36,1.231,1.487,.027,25)
    for s in (-1,1):
        box(.511*s,0,.377,.052,1.488,.014,31)
        gem(.993*s,-.741,.159,.125)


def trestle():
    for s in (-1,1):
        for t in (-1,1):
            rod((1.082*s,.471*t,.079),(1.082*s,-.297*t,.831),.089,17,6)
        box(1.082*s,0,.06,.199,1.132,.12,18)
    box(0,0,.438,2.452,.172,.115,18)
    box(0,0,.851,3,1.179,.107,20)
    box(0,0,.914,.758,1.254,.046,25)
    for s in (-1,1):
        box(0,.612*s,.684,.758,.037,.462,25)
    gem(0,-.644,.698,.139)


def firecup():
    pot(0,0,0,[(0,.488),(.207,.412),(.417,.179),(1.119,.133)],17,8)
    pot(0,0,1.104,[(0,.154),(.263,.549),(.427,.529)],31,10)
    for i in range(9):
        a=i*2*pi/9
        pot(.373*cos(a),.373*sin(a),1.483,[(0,.09),(.235,.078)],24,6)
        pot(.373*cos(a),.373*sin(a),1.708,[(0,.046),(.142,.009)],22,6)


items={
    canopy:("Striped canopy","open bay",None,(-3,3,0,0)),
    endbay:("Closed gable bay","heraldic end",None,(0,3,0,0)),
    herald:("Banner screen","three diamonds",(2.952,2.291,.351),(4.621,2.871,0,0)),
    dais:("Runner dais","paired lozenges",(3,.367,1.488),(-4.292,-2.319,0,0)),
    trestle:("High table","crossed braces",(2.977,.897,1.168),(.062,-2.157,0,0)),
    firecup:("Candle bowl","nine flames",(.641,1.486,.688),(4.63,-2.116,0,0)),
}
proxies={n:[proxy(x,1.153,y,.191,2.306,.191) for x in (-1.389,1.389) for y in (-1.371,1.371)]+[proxy(0,2.806,0,3,1.002,3)] for n in ("canopy","endbay")}
proxies["endbay"].append(proxy(1.387,1.153,0,.151,2.306,2.488))
route=[(-7.369,0),(7.247,0)]
