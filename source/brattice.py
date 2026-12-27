"""Original air gallery modules. Coordinates in metres with Z up."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

title = "Mine Ventilation and Brattices"
category = "structure"
theme = ["underground","mining","ventilation"]
D, S, M, O, B, J, F, A, W, R = range(len(palette),len(palette)+10)
palette.extend("202636 414c5d 8a9d9f 8f4726 c96521 ffb941 164641 317a73 f9e5b4 ab3834".split())
sides = (-1,1)


def jambs():
    for s in sides:
        box(.91*s,0,1.4,.18,.241,2.8,D)
        box(.911*s,-.122,.171,.157,.106,.342,M)
        box(.91*s,-.126,2.429,.151,.092,.177,B)
        rod((.91*s,-.209,2.433),(.91*s,-.156,2.433),.044,J,6)
    box(0,0,2.686,1.671,.223,.228,S)


def cloth():
    jambs()
    # Overlapping accordion folds of a flexible brattice.
    for i in range(8):
        x = (i-4)*.211
        y = (-1)**i*.076
        loft([[(x+u,v+w,z) for u,v,w in [(0,y,-.027),(.213,-y,-.027),(.213,-y,.027),(0,y,.027)]]
              for z in (.109,2.589)],B if i%2 else J)
    box(0,-.031,.084,1.764,.19,.168,F)
    for z in (.457,2.226):
        box(0,-.102,z,1.765,.076,.091,D)
        for x in (-.644,0,.644):
            box(x,-.148,z,.122,.044,.142,W)
    box(0,-.074,1.344,.591,.091,.396,F)
    box(-.041,-.133,1.344,.341,.033,.061,W)
    for s in sides:
        rod((.177,-.132,1.344),(.066,-.132,1.344+s*.119),.041,W)


def airlock():
    jambs()
    # A retracted crosscut door with an exposed overhead reel.
    for s in sides:
        box(s*.763,0,1.112,.164,.183,2.224,A)
        box(s*.727,-.094,1.128,.057,.112,2.256,J)
        box(s*.738,-.139,2.44,.135,.401,.241,S)
    box(0,.036,2.406,1.729,.133,.366,F)
    rod((-.806,-.229,2.46),(.806,-.229,2.46),.182,B,12)
    for x in (-.527,0,.527):
        rod((x-.059,-.229,2.46),(x+.059,-.229,2.46),.195,J,12)
    box(0,-.294,2.271,1.46,.091,.128,O)
    box(0,-.322,2.212,1.432,.151,.061,D)


def louver():
    jambs()
    box(0,0,.415,1.677,.148,.83,A)
    box(0,0,2.416,1.675,.174,.329,A)
    for s in sides:
        box(.734*s,-.086,1.557,.191,.231,1.588,F)
    for i in range(8):
        z = .933+i*.169
        loft([[(x,y,z+h) for y,h in [(-.293,-.121),(.063,0),(.063,.058),(-.293,-.063)]]
              for x in (-.688,.688)],M if i%2 else S)
        rod((.403,-.307,z-.095),(.526,-.314,z+.011),.03,B)
    box(.52,-.31,1.523,.073,.077,1.294,J)
    box(0,-.096,.396,1.302,.102,.337,S)
    for i in range(7):
        box((i-3)*.154,-.158,.399,.061,.047,.243,D)


def extractor():
    jambs()
    box(0,.046,1.293,1.676,.143,2.586,F)
    rod((0,.069,1.584),(0,-.164,1.584),.847,B,16)
    rod((0,-.141,1.584),(0,-.211,1.584),.731,D,16)
    for i in range(8):
        a = i*tau/8
        def corner(r,b):
            return (r*cos(a+b),1.584+r*sin(a+b))
        loft([[(x,y,z) for x,z in [corner(.131,0),corner(.667,.105),corner(.644,.538),corner(.17,.405)]]
              for y in (-.194,-.251)],W if i%2 else M)
    rod((0,-.178,1.584),(0,-.344,1.584),.176,J,12)
    for x in (-.341,0,.341):
        box(x,-.313,1.58,.039,.046,1.42 if x else 1.612,S)
    box(0,-.303,1.584,1.63,.062,.036,S)
    for s in sides:
        box(.736*s,-.19,1.584,.087,.276,.116,S)
    box(0,-.087,.359,.774,.26,.447,D)
    for i in range(4):
        box((i-1.5)*.149,-.227,.369,.079,.077,.203,B)


def ferrule(s):
    rod((s*.852,0,.953),(s,0,.953),.361,A,12)
    rod((s*.866,0,.953),(s*.929,0,.953),.423,J,12)


def saddle(x):
    box(x,0,.079,.231,.902,.158,D)
    box(x,0,.373,.122,.233,.521,M)
    box(x,0,.593,.214,.643,.132,S)


def scoop():
    saddle(-.383)
    saddle(.437)
    ferrule(1)
    rod((-.177,0,.953),(.9,0,.953),.338,F,12)
    loft([[(x,r*cos(tau*i/12),.953+r*sin(tau*i/12)) for i in range(12)]
          for x,r in [(-.806,.733),(-.109,.321)]],B)
    rod((-.873,0,.953),(-.78,0,.953),.784,J,12)
    rod((-.893,0,.953),(-.851,0,.953),.693,D,12)
    for i in range(6):
        y = .211*(i-2.5)
        box(-.889,y,.953,.052,.043,1.381-1.13*y*y,M)


def bellows():
    for s in sides:
        ferrule(s)
        saddle(s*.651)
    rod((-.877,0,.953),(.877,0,.953),.341,O,12)
    for i in range(9):
        x = (i-4)*.176
        loft([[(x+t,r*cos(tau*j/10),.953+r*sin(tau*j/10)) for j in range(10)]
              for t,r in [(-.077,.341),(0,.421),(.077,.341)]],B)
    for s in sides:
        box(0,s*.39,.954,1.826,.071,.091,F)
        box(0,s*.425,.954,.368,.047,.122,W)


def fork():
    for s in sides:
        saddle(s*.619)
        ferrule(s)
    rod((-.89,0,.953),(.89,0,.953),.349,S,12)
    rod((0,0,.942),(0,-.471,1.314),.309,A,12)
    rod((0,-.456,1.302),(0,-.548,1.375),.356,J,12)
    rod((0,-.535,1.364),(0,-.584,1.409),.302,F,12)
    rod((-.224,-.57,1.372),(.224,-.57,1.372),.061,R,6)
    for s in sides:
        rod((.464*s,0,.953),(.584*s,0,.953),.372,M,12)


def muffler():
    ferrule(-1)
    for s in sides:
        box(s*.517,0,.105,.211,1.12,.21,D)
    box(0,0,.894,1.442,.966,1.412,A)
    rod((-.913,0,.953),(-.663,0,.953),.329,S,12)
    for z in (.285,1.521):
        box(0,0,z,1.494,1.026,.114,F)
    box(0,-.471,.856,1.157,.124,.798,D)
    for i in range(7):
        x = (i-3)*.151
        box(x,-.552,.856,.084,.142,.729,M)
    for i in range(3):
        x=(i-1)*.411
        pot(x,0,1.584,[(0,.137),(.271,.137)],S,10)
        pot(x,0,1.806,[(0,.172),(.077,.172)],J,10)


items = {
    cloth: ("Folded canvas brattice","air curtain",(2,2.8,.263),(-3,1.812,0,0)),
    louver: ("Linked louver stopping","damper",(2,2.8,.327),(-1,1.812,0,0)),
    airlock: ("Reeled crosscut door","passage",None,(1,1.812,0,0)),
    extractor: ("Guarded exhaust rotor","fan",(2,2.8,.417),(3,1.812,0,0)),
    scoop: ("Bellmouth intake","air scoop",(1.887,1.526,1.247),(-3,-1.642,0,0)),
    bellows: ("Flexible duct joint","corrugated",(2,1.348,.842),(-1,-1.642,0,0)),
    fork: ("Angled takeoff duct","branch",(2,1.419,1.138),(3,-1.642,0,0)),
    muffler: ("Baffle discharge box","silencer",(1.742,1.751,.934),(5,-1.642,0,0)),
}
proxies = {"airlock":[proxy(s*.838,1.4,.041,.324,2.8,.293) for s in sides]
           + [proxy(0,2.487,.115,1.352,.626,.531)]}
route = [(1,2.74),(1,-2.562)]
