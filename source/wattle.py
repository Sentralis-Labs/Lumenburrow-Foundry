"""Woven Hurdle Fences. Two metre repeats in an upright frame."""
from math import pi,cos,sin
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
palette.extend("372c36 573c31 7e5236 b87640 e8b467 f5d596 26433c 375637 526e32 789437 aeb942 b47724 893f28 563f46 877366 9e8057".split())
theme=["woodland","hazel","rural"]

title="Woven Hurdle Fences"
category="structure"


def panel(count,turn=False):
    def pt(x,y,z):
        return (.933-y,x+.933,z) if turn else (x,y,z)
    for i in range(5):
        x=.4665*(i-2)
        h=count*.116+.291-(i%2)*.049
        if turn and i==0: continue
        pot(*pt(x,0,0),[(0,.067),(h-.087,.059),(h,.032)],17+i%2,6)
    for j in range(count):
        z=.153+j*.116
        path=[(-1,.066*(-1)**j)]+[(.4665*(i-2),.066*(-1)**(i+j)) for i in range(5)]+[(1,.066*(-1)**j)]
        for (a,b),(c,d) in zip(path,path[1:]):
            loft([[pt(x,y+u,z+v) for u,v in [(-.022,-.042),(.022,-.042),(.022,.042),(-.022,.042)]] for x,y in [(a,b),(c,d)]],18+j%3)


def fence():
    panel(9)


def crop():
    panel(4)
    for x in (-.7,.7):
        box(x,.065,.279,.277,.144,.13,17)
        for j in (-1,0,1):
            rod((x+j*.076,.088,.284),(x+j*.076,.088,.553+.037*j),.024,22+j%2)


def corner():
    panel(7)
    panel(7,True)


def gate():
    for s in (-1,1):
        box(.924*s,0,.743,.152,.157,1.486,17)
        pot(.924*s,0,1.471,[(0,.076),(.166,.026)],18,6)
    box(0,0,1.465,1.973,.14,.122,18)
    for j in range(11):
        box(-.747+j*.147,0,.638,.124,.087,1.095+.127*cos(j*pi/5),18+j%2)
    for z in (.313,.973):
        box(0,-.067,z,1.638,.078,.095,17)
        box(-.735,-.112,z,.462,.056,.092,16)
    rod((-.766,-.07,.32),(.717,-.07,.957),.053,17)
    box(.761,-.092,.825,.383,.109,.071,16)


def stile():
    panel(6)
    for s in (-1,1):
        y=.385*s
        for x in (-.37,.37):
            box(x,y,.177,.123,.123,.354,17)
        box(0,y,.368,1.018,.292,.098,19)
        box(0,.159*s,.601,.698,.204,.096,19)
        for x in (-.232,.232):
            rod((x,.372*s,.332),(x,.174*s,.612),.057,18)
    for x in (-.4665,.4665):
        pot(x,0,.824,[(0,.064),(.825,.042)],17,6)
        pot(x,0,1.622,[(0,.069),(.106,.055)],19,6)


def brake():
    for s in (-1,1):
        box(.649*s,0,.059,.212,.658,.118,17)
        for t in (-1,1):
            rod((.65*s,.267*t,.07),(.65*s,0,.69),.061,18)
    box(0,0,.649,1.812,.253,.192,17)
    for i in range(7):
        x=(i-3)*.252
        pot(x,0,.686,[(0,.044),(.735,.033)],18+i%2,5)
    for j in range(3):
        for i in range(6):
            x=(i-3)*.252
            y=.039*(-1)**(i+j)
            rod((x,y,.824+.087*j),(x+.252,-y,.824+.087*j),.031,19+j)


items={
    fence:("Field hurdle","high weave",(2,1.241,.167),(-2,2.4,0,0)),
    crop:("Crop guard","short weave",(2,.634,.174),(-2,-2.14,0,0)),
    corner:("Corner return","right angle",None,(2,2.4,0,0)),
    gate:("Wicket gate","closed gate",(2,1.5,.173),(0,2.4,0,0)),
    stile:("Stepped stile","footboards",None,(2,-2.14,0,0)),
    brake:("Weaving brake","work stand",(1.793,1.272,.431),(3.93,.114,0,-90)),
}
proxies={"corner":[proxy(0,.512,0,2,1.024,.171),proxy(.933,.512,-.933,.171,1.024,2)],"stile":[proxy(0,.451,0,2,.902,.178)]+[proxy(0,.203,s*.385,1.015,.406,.292) for s in (-1,1)]}
route=[(0,3.15),(0,-1.62)]
