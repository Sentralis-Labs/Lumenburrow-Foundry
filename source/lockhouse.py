"""Lock Keeper Cottage. 2.5 m bays, a full-width gable and matched roof sections."""
from source.mesh import box, palette, pot, rod, loft
from source.collision import box as proxy
from math import cos, sin, pi

palette.extend("453135 704233 a96643 dc9b57 ffe5b2 386161 76a39a b8d6bc 993740 db5242 f59f31 394250 315e46 579251 99bb53 e8da74".split())
theme=["cozy","canal","rural"]


def beam(a,b,r,c):
    rod(a,b,r,c,4)


def roofboard(x,y,z,w,d,h,s,c):
    loft([[(u,y+t,z+s*t+q) for t,q in [(-d/2,0),(d/2,0),(d/2,h),(-d/2,h)]] for u in (x-w/2,x+w/2)],c)


title="Lock Keeper Cottage"
category="structure"


def edge():
    for s in (-1,1):
        box(1.18*s,0,1.4,.14,.238,2.8,17)
        box(1.156*s,-.131,.33,.166,.063,.397,21)
    box(0,0,2.695,2.367,.233,.21,18)


def wall():
    edge()
    box(0,0,1.312,2.252,.179,2.623,20)
    for z in (.21,.81,2.376):
        box(0,-.104,z,2.26,.081,.139,18)
    for i in range(8):
        box((i-3.5)*.273,-.102,.517,.243,.041,.46,21+i%2)
    for s in (-1,1):
        beam((s*1.131,-.11,1.033),(s*.506,-.11,2.389),.087,19)


def entry():
    edge()
    for s in (-1,1):
        box(s*.917,0,1.326,.444,.171,2.652,20)
        box(s*.714,-.021,1.173,.122,.227,2.346,21)
        box(s*.903,-.115,.318,.458,.099,.481,22)
        beam((s*1.071,-.07,1.937),(s*1.071,-.411,2.367),.06,17)
    box(0,0,2.479,1.469,.192,.353,20)
    box(0,-.052,2.322,1.588,.265,.124,21)
    roofboard(0,-.284,2.41,2.334,.603,.096,.259,24)
    for i in range(9):
        box((i-4)*.255,-.566,2.356,.253,.057,.113,25 if i%2 else 24)


def lookout():
    edge()
    box(0,0,.51,2.246,.201,1.02,21)
    box(0,0,2.504,2.246,.184,.227,20)
    for i in range(5):
        x=(i-2)*.431
        box(x,0,1.711,.434,.068,1.431,23)
        box(x-.151,-.041,1.673,.055,.023,1.223,20)
    for i in range(6):
        box((i-2.5)*.431,0,1.703,.067,.167,1.483,17)
    for z in (1.006,1.96,2.388):
        box(0,0,z,2.239,.174,.091,18)
    box(0,-.124,.942,2.373,.362,.128,19)
    for x in (-.813,0,.813):
        beam((x,-.103,.599),(x,-.263,.934),.075,17)


def floor():
    box(0,0,.036,2.5,2.5,.072,17)
    for j in range(10):
        y=(j-4.5)*.25
        u=(-.461 if j%2 else .413)
        for a,b in [(-1.25,u),(u,1.25)]:
            box((a+b)/2,y,.0985,b-a,.25,.053,18+(j+(a==u))%2)


def gable():
    loft([[(x,y,z) for x,z in [(-2.7,0),(0,1.62),(2.7,0)]] for y in (-.101,.101)],20)
    box(0,0,.071,5.39,.232,.142,17)
    for s in (-1,1):
        beam((s*2.557,-.091,.091),(0,-.091,1.572),.11,18)
        for i in (1,2,3):
            x=.564*i
            h=1.61-x*.6
            box(s*x,-.103,h/2,.095,.081,h,19)
    rod((0,-.082,.776),(0,-.173,.776),.414,21,12)
    rod((0,-.168,.776),(0,-.198,.776),.321,23,12)
    box(0,-.203,.776,.064,.058,.674,17)
    box(0,-.203,.776,.672,.058,.065,17)


def roof():
    for s in (-1,1):
        roofboard(0,s*1.5,.90,2.5,3,.127,-s*.6,17)
        for i in range(7):
            y=(i+.5)*3/7
            roofboard(0,s*y,1.911-y*.6,2.5,3/7,.102,-s*.6,24+i%2)
        box(0,2.962*s,.133,2.5,.146,.174,21)
    box(0,0,2.005,2.5,.241,.141,18)


items={
    floor:("Plank floor","square platform",(2.5,.125,2.5),[(x,y,0,0) for x in (-2.5,0,2.5) for y in (-1.25,1.25)]),
    wall:("Braced bay","timber plaster",(2.5,2.8,.2),[(-2.5,-2.6,0,0),(2.5,2.6,0,180),(-2.5,2.6,0,180),(-3.85,1.25,0,-90),(3.85,-1.25,0,90)]),
    entry:("Canal doorway","striped canopy",None,(0,-2.6,0,0)),
    lookout:("Watch window","multipane bay",(2.5,2.8,.2),[(2.5,-2.6,0,0),(0,2.6,0,180),(-3.85,-1.25,0,-90),(3.85,1.25,0,90)]),
    gable:("Porthole gable","round attic light",None,[(3.85,0,2.8,90),(-3.85,0,2.8,-90)]),
    roof:("Tiled saddle roof","twin pitch",None,[(x,0,2.62,0) for x in (-2.5,0,2.5)]),
}
proxies={"entry":[proxy(.9515*s,1.13,0,.597,2.26,.221) for s in (-1,1)]+[proxy(0,2.53,0,2.5,.54,.22)]}
route_height=1.057
route=[(0,3.88),(0,-1.855)]
