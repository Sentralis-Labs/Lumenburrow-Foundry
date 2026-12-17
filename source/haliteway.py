"""Haliteway. Dry lake road modules, four metre pitch."""
title="Haliteway   /   Salt roads"
from source.mesh import box,rod,pot,loft,palette
from math import pi,cos,sin
category="structure"
theme=["fantasy","desert"]
palette.extend("392137 673738 844434 a75639 c07743 da9f5e e8bc7c f0cf97 f0dfbb fff1d4 244254 2d6c75 5facab a1d9c7".split())

ports={"run":"EW","bend":"ES","fork":"EWS","cross":"EWNS","end":"S","bay":"EW"}
directions={"E":(1,0),"W":(-1,0),"N":(0,1),"S":(0,-1)}


def path(k):
    box(0,0,.081,4,4,.162,21)
    box(0,0,.17,4,4,.016,23)
    box(0,0,.184,2,2,.012,20)
    for key,(x,y) in directions.items():
        if key in ports[k]:
            box(1.5*x,1.5*y,.184,2-abs(x),2-abs(y),.012,20)
            for s in [-1,1]:
                box(1.5*x+s*y*.606,1.5*y+s*x*.606,.192,.104+.896*abs(x),.104+.896*abs(y),.004,19)
        else:
            for i in range(5):
                a=(i-2)*.378
                b=1.445+.083*(-1)**i
                if k=="bay" and key=="N":continue
                pot(b*x+a*y,b*y+a*x,.177,[(0,.279),(.029+.014*(i%2),.223)],24,6)
    for s in [-1,1]:
        for t in [-1,1]:
            for j in range(3):
                x=s*(1.284+j*.224)
                y=t*(1.293+.377*(j%2))
                pot(x,y,.177,[(0,.231),(.056,.195)],24+j%2,6)


def rock(x,y,r,h):
    pot(x,y,.178,[(0,r),(h*.742,.788*r),(h,.523*r)],18,6)
    pot(x,y,.178+h*.876,[(0,.694*r),(h*.186,.491*r)],21,6)


def run():
    path("run")
    for s in [-1,1]:
        box(0,s*.606,.192,2,.104,.004,19)
        rock(.709*s,1.583*s,.322,.432)


def bend():
    path("bend")
    rock(-1.415,1.415,.502,1.183)
    rock(-1.526,.56,.271,.57)
    for r in [.394,1.606]:
        for j in range(8):
            def arc(h):
                return [(1-d*cos(i*pi/16),-1+d*sin(i*pi/16),h)
                        for d,i in [(r+.052,j),(r-.052,j),(r-.052,j+1),(r+.052,j+1)]]
            loft([arc(.19),arc(.194)],19)


def fork():
    path("fork")
    for j in range(4):
        rock((j-1.5)*.616,1.55,.33,.446+j*.241)
    for s in [-1,1]:
        box(0,s*.606,.192,2,.104,.004,19)
        box(s*.606,-.777,.196,.104,.446,.004,19)


def cross():
    path("cross")
    for i in range(2):
        for s in [-1,1]:
            box(s*.606*i,s*.606*(1-i),.192+i*.004,2-i*1.896,.104+i*1.896,.004,19)
    pot(0,0,.189,[(0,.453),(.019,.398)],22,8)
    pot(0,0,.208,[(0,.284),(.012,.282)],18,4)


def end():
    path("end")
    for i in range(7):
        a=i*pi/6
        rock(1.54*cos(a),1.55*sin(a),.424,.747+.421*(i%2))
    for s in [-1,1]:
        box(s*.606,-.41,.192,.104,1.18,.004,19)
    box(0,.335,.208,1.63,.342,.036,22)


def bay():
    path("bay")
    box(0,1.38,.184,2,.76,.012,20)
    for s in [-1,1]:
        box(0,s*.606,.192,2,.104,.004,19)
        rod((s*.97,.608,.194),(s*.577,1.39,.194),.036,19)
    box(0,1.39,.193,1.18,.079,.006,19)
    for i in range(3):
        rock((i-1)*.547,-1.612,.23,.234)

floor=(4,.19,4)
items={
    run:("Cart ruts","straight road",floor,(0,6,0,90)),
    bend:("Arc turn","right angle",floor,[(-4,2,0,0),(-4,-2,0,90),(4,-2,0,180)]),
    fork:("Three way fork","split track",floor,[(4,2,0,0),(0,-2,0,180)]),
    cross:("Four ways","compass stone",floor,(0,2,0,0)),
    end:("Rock bowl","end stop",floor,(0,10,0,0)),
    bay:("Pull aside","passing place",floor,(8,2,0,0)),
}
route=[(-4,-2),(9,-2)]
route_height=1.17

from source.collision import box as proxy


def stone(x,y,w,h):
    return proxy(x,.19+h/2,-y,w,h,w)


proxies={k:[proxy(0,.095,0,*floor)] for k in ports}
proxies["bend"]+=[stone(-1.415,1.415,.818,1.164),stone(-1.526,.56,.41,.545)]
proxies["run"]+=[stone(.709*s,1.583*s,.483,.421) for s in [-1,1]]
proxies["fork"]+=[stone((j-1.5)*.616,1.55,.511,.446+j*.241) for j in range(4)]
proxies["end"]+=[stone(1.54*cos(i*pi/6),1.55*sin(i*pi/6),.616,.747+.421*(i%2)) for i in range(7)]
proxies["bay"]+=[stone((i-1)*.547,-1.612,.363,.23) for i in range(3)]
