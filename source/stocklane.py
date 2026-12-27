from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy
from math import sin, cos, tau

palette.extend("2e2929 583728 7b5235 97643d c48f56 e6bb83 e0d6b5 f8f3d8 5c2928 8a3e34 b65849 364045 64615a 889360 687448 556041".split())
theme=["pasture","livestock","transport","rural"]
category="structure"


def ground():
    box(0,0,.054,3,3,.108,30)


def post(x,y,h=1.65):
    box(x,y,h/2,.143,.154,h,18)
    box(x,y,h-.164,.166,.166,.118,25)
    box(x,y,h,.173,.172,.116,22)


def line(x,y,u,v,n=3):
    for z in (.419,.879,1.321)[:n]:
        rod((x,y,z),(u,v,z),.098,19 if z<1 else 22)

title="Livestock Transfer Lanes"


def flare():
    ground()
    for s in (-1,1):
        post(-1.356,s*1.331)
        post(1.341,s*.831)
        line(-1.356,s*1.331,1.341,s*.831)
        rod((-1.356,s*1.331,.337),(1.341,s*.831,1.372),.067,25)


def arch():
    ground()
    for s in (-1,1):
        for x in (-.658,.658):
            post(x,s*.953,2.649)
        line(-1.492,s*.953,1.492,s*.953)
    for x in (-.658,.658):
        box(x,0,2.475,.197,2.254,.213,25)
    box(0,0,2.573,1.64,.622,.138,23)


def siding():
    ground()
    for y in (-.978,.978):
        for x in (-1.338,0,1.338):
            post(x,y)
        for i in range(5):
            box(0,y,.316+i*.268,2.91,.114,.219,18+i%3)
        for x in (-1.281,1.281):
            box(x,y-.082,.912,.096,.051,1.29,27)


def swivel():
    ground()
    for y in (-1.211,.891):
        for x in (-1.303,1.303):
            post(x,y,1.821)
    line(-1.301,.891,1.301,.891)
    for s in (-1,1):
        x=s*.19
        line(s*1.303,-1.211,x,-.777)
        box(x,-.777,.897,.133,.149,1.097,25)
        for z in (.414,1.301):
            pot(s*1.303,-1.211,z,[(0,.126),(.09,.126)],27,7)


def quiet():
    ground()
    for y in (-1.112,1.112):
        for x in (-1.391,1.391):
            post(x,y)
        line(-1.396,y,1.396,y,2)
        for i in range(9):
            box((i-4)*.293,y,1.046,.251,.086,1.134,22 if i%3 else 25)
    for x in (-1.123,0,1.123):
        box(x,0,.111,.094,1.612,.015,21)


def spur():
    ground()
    for x in (-1.337,1.337):
        post(x,-1.129)
        post(x,.926)
        post(.769*x,1.324)
        line(x,.926,.769*x,1.324)
    line(-1.337,-1.129,1.337,-1.129)
    box(0,-1.14,.93,1.221,.178,.296,25)
    box(.31,-1.234,.928,.356,.037,.093,23)


def bend():
    ground()
    corners=[(-1.373,-1.163),(.507,-1.163),(1.163,-.519),(1.163,1.381)]
    for x,y in corners:
        post(x,y)
    for a,b in zip(corners,corners[1:]):
        line(*a,*b)
    post(-.873,.911)
    line(-.873,.911,-1.409,.911)
    line(-.873,.911,-.873,1.411)


def turn():
    ground()
    for i in range(7):
        a=i*tau/24
        x,y=-1.391+2.628*sin(a),1.386-2.628*cos(a)
        post(x,y)
        if i:
            line(u,v,x,y)
            rod((u,v,.501),(x,y,1.308),.051,25)
        u,v=x,y
    pot(-1.056,1.062,.078,[(0,.301),(1.391,.223)],25,9)


items={
    flare:("Funnel approach","taper",None,(-4.5,1.5,0,0)),
    arch:("Transfer portal","lintel",None,(-1.5,1.5,0,0)),
    quiet:("Sight break lane","screen",None,(1.5,1.5,0,0)),
    turn:("Sweep turn","curve",None,(4.5,1.5,0,180)),
    siding:("Solid cheek lane","boards",None,(-4.5,-1.5,0,0)),
    swivel:("Paired swing leaves","hinge",None,(-1.5,-1.5,0,0)),
    spur:("Reserve lane branch","junction",None,(1.5,-1.5,0,0)),
    bend:("Chamfered return","corner",None,(4.5,-1.5,0,0)),
}
proxies={}
for fn in items:
    p=proxies[fn.__name__]=[proxy(0,.054,0,3,.108,3)]
    if fn in (turn,bend):
        p.extend([proxy(-.551,.844,1.079,1.83,1.516,.164),
                  proxy(1.058,.844,-.441,.174,1.516,1.992),
                  proxy(.741,.844,.812,.512,1.516,.528),
                  proxy(-1.167,.844,-1.117,.598,1.516,.573)])
    elif fn==spur:
        p.append(proxy(0,.844,1.117,2.847,1.516,.19))
        p.extend([proxy(x,.844,-1.148,.53,1.516,.511) for x in (-1.179,1.179)])
    else:
        d={flare:.837,swivel:.79,arch:.946,quiet:1.11,siding:.977}[fn]
        p.extend([proxy(0,.844,y,2.878,1.516,.174) for y in (-d,d)])
        if fn==arch:
            p.append(proxy(0,2.494,0,1.537,.253,2.119))
route=[(-5.938,1.5),(4.377,1.5)]
route_height=1.053
