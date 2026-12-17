"""Skerry. Storm shore in slate, bladderwrack and shell pink."""
from math import cos,sin,tau
from source.mesh import pot, loft, rod, box, palette

palette.extend("303e51 546072 717887 999395 da9478 eebc9a 7fc3ae 98a353 405f55 2e4844".split())
title="Skerry   /   Tide line"
category="structure"
theme=["coastal","nature"]


def rock(x,y,z,w,d,h,c,j=0):
    outline=[(-.92,-.67),(-.25,-1),(.74,-.82),(1,.22),(.51,.91),(-.49,.93),(-1,.23)]
    loft([[(x+w*a*r+t*j,y+d*b*r,z+h*t) for a,b in outline]
          for t,r in [(0,.97),(.58,1),(1,.71)]],c)


def stack():
    for x,y,r,h in ((0,0,.724,3.21),(.453,.312,.481,2.179),(-.612,-.188,.389,1.606),(.573,-.453,.343,.746)):
        rock(x,y,0,r,r*.91,h*.596,16,-.121)
        rock(x-.11,y,h*.524,r*.878,r*.84,h*.361,17,.128)
        rock(x+.015,y,h*.824,r*.913,r*.898,h*.166,18,-.095)
        rock(x-.081,y,h*.978,r*.698,r*.672,h*.044,23)


def pool():
    rock(0,0,0,1.2,.961,.189,16)
    loft([[(1.021*cos(j*tau/14),.753*sin(j*tau/14),h) for j in range(14)]
           for h in (.119,.221)],22)
    for j in range(13):
        a=j*tau/13
        rock(cos(a),.757*sin(a),.076,.313,.282,.191+.076*(j%3),17+j%3)
    for j in range(5):
        a=j*tau/5
        rod((.316,-.129,.236),(.316+.169*cos(a),-.129+.169*sin(a),.236),.029,10)
    pot(.316,-.129,.22,[(0,.067),(.055,.042)],10,10)
    rock(-.312,.289,.17,.209,.136,.121,18)


def colony():
    rock(0,0,0,.389,.299,.143,17)
    for x,y,r in ((0,0,.117),(-.163,-.11,.071),(.154,-.104,.084),(-.21,.056,.093),(.051,.166,.059),(.224,.046,.065)):
        pot(x,y,.091,[(0,r),(r*.933,r*.87),(r*1.403,r*.62)],21,7)
        pot(x,y,.091+r*1.403,[(0,r*.41),(.008,r*.38)],16,7)


def kelp():
    rock(0,0,0,.234,.221,.126,24)
    for j in range(6):
        dx=(j-2.5)*.147
        h=.482+j%3*.275
        rings=[]
        for k,r in enumerate((.014,.064,.051,.076,.011)):
            t=k/4
            x=dx*t+.047*sin(k*2+j)
            y=.064*(j%3-1)+.018*(j//3)
            rings.append([(x+i*r,y+a*.019,.079+h*t) for i,a in [(-1,-1),(1,-1),(1,1),(-1,1)]])
        loft(rings,23 if j%2 else 24)


def pine():
    rock(0,0,0,.502,.398,.251,17)
    rod((0,0,.18),(.157,0,1.062),.149,0,5)
    rod((.146,0,1.003),(-.488,0,1.639),.112,0,5)
    for j,(x,y,z,w) in enumerate([(.574,.026,1.289,.532),(-.873,.065,1.52,.62),(-.174,-.364,1.669,.529),(-.589,.033,1.959,.662)]):
        rod((.144-j*.169,0,1.004+j*.163),(x,y,z+.067),.067,1,4)
        loft([[(x-t*.178+w*r*cos(k*tau/6),y+w*.771*r*sin(k*tau/6),z+t*.374)
               for k in range(6)] for r,t in [(.851,0),(1,.27),(.532,1)]],24 if j%2 else 25)


def nest():
    rock(0,0,0,.802,.649,1.037,16)
    rock(.096,-.059,.941,.988,.683,.397,18)
    pot(.155,-.203,1.335,[(0,.241),(.107,.373)],2,10)
    for j in range(10):
        a=j*tau/10
        b=a+tau/10
        rod((.155+.335*cos(a),-.203+.335*sin(a),1.458),
            (.155+.346*cos(b),-.203+.346*sin(b),1.463),.041,1 if j%2 else 3)
    for x,y in ((.01,-.181),(.199,-.313),(.294,-.082)):
        pot(x,y,1.421,[(0,.052),(.084,.091),(.15,.064),(.19,.023)],8,7)


items={
    stack:("Sea stack","crag cliff",(1.689,2.998,1.408),(-1.973,1.061,0,0)),
    pool:("Tidal pool","starfish water",(2.213,.263,1.579),(-1.803,-1.187,0,13)),
    colony:("Barnacle colony","shell shore",None,(-.789,.063,0,0)),
    kelp:("Wrack fronds","seaweed kelp",None,[(1.012,-1.664,0,6),(2.053,-1.277,0,36)]),
    pine:("Windswept pine","coastal tree",(.299,1.403,.287),(2.344,1.091,0,-12)),
    nest:("Nesting ledge","eggs seabird",(1.571,1.346,1.191),(1.635,-.002,0,-21)),
}
categories={"kelp":"vegetation","pine":"vegetation"}
route=[(0,2.1),(0,-2.05)]
