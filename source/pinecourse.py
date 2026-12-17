"""Pinecourse. Modular canopy obstacles on a shared elevated deck."""
title="Pinecourse   /   Suspended spans"
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("312730 543433 794734 996142 b17a4d dca75b e5c27a 1c4243 2d6761 4b8a6b ab4935 e9903e".split())
category="structure"
theme=["forest","adventure"]
deck=.411


def ends():
    for s in [-1,1]:
        box(1.816*s,0,.334,.368,1.633,.154,18)
        for t in [-1,1]:
            pot(1.823*s,.752*t,0,[(0,.102),(2.55,.094)],17,6)
            for z in [.507,1.328,2.382]:
                pot(1.823*s,.752*t,z,[(0,.107),(.088,.107)],26,6)
        rod((-1.814,.755*s,2.441),(1.814,.755*s,2.441),.038,23,6)


def step():
    ends()
    for i in range(6):
        x=(i-2.5)*.558
        y=.222*(-1)**i
        box(x,y,.345,.455,.792,.132,20+i%2)
        for s in [-1,1]:
            rod((x,y+s*.356,.354),(x,s*.753,2.441),.021,22,5)


def crawl():
    ends()
    for i in range(13):
        a=i*pi/6
        y=.748*cos(a)
        z=1.141+.748*sin(a)
        if i<12:
            rod((-1.633,y,z),(1.633,y,z),.145,18+i%3,6)
    for s in [-1,1]:
        for i in range(12):
            a=i*pi/6
            b=(i+1)*pi/6
            rod((s*1.086,.832*cos(a),1.141+.832*sin(a)),(s*1.086,.832*cos(b),1.141+.832*sin(b)),.076,24)
        rod((s*1.086,0,2.004),(s*1.086,.748*s,2.441),.034,22)
    box(0,0,.438,3.264,1.039,.22,20)


def tunnel():
    ends()
    box(0,0,.344,3.266,1.34,.134,24)
    for s in [-1,1]:
        for i in range(8):
            x=(i-3.5)*.423
            rod((x,s*.697,.336),(x,s*.747,2.436),.026,22)
            if s>0:
                rod((x,-.747,2.436),(x,.747,2.436),.027,21)
        for i in range(6):
            box(0,s*(.703+.007*i),.565+i*.321,3.311,.042,.046,21)


def beam():
    ends()
    box(0,0,.291,3.266,.246,.24,19)
    for s in [-1,1]:
        rod((-1.818,s*.745,1.369),(1.818,s*.745,1.369),.044,21,7)
        for t in [-1,1]:
            rod((s*1.346,.092*t,.271),(s*1.346,.751*t,2.434),.032,24,6)


def slat():
    ends()
    for i in range(11):
        box((i-5)*.299,0,.353,.268,1.349,.116,19+i%3)
    for s in [-1,1]:
        rod((-1.816,.596*s,.288),(1.816,.596*s,.288),.048,22,6)
        for i in range(5):
            x=(i-2)*.691
            rod((x,s*.603,.276),(x,s*.747,2.448),.032,23,5)


def grid():
    ends()
    for i in range(7):
        box(0,(i-3)*.212,.333,3.286,.048,.077,24)
    for i in range(14):
        x=(i-6.5)*.243
        box(x,0,.381,.049,1.371,.06,22)
    for s in [-1,1]:
        for t in [-1,1]:
            rod((1.341*s,.644*t,.333),(1.341*s,.742*t,2.44),.028,20)


items={
    beam:("Balance timber","wobble beam",None,(-10,0,0,0)),
    grid:("Cargo web","knotted crossing",None,(-6,0,0,0)),
    tunnel:("Net tunnel","enclosed walk",None,(-2,0,0,0)),
    slat:("Plank ladder","slat bridge",None,(2,0,0,0)),
    step:("Swing steps","offset pads",None,(6,0,0,0)),
    crawl:("Barrel crawl","wood tunnel",None,(10,0,0,0)),
}
proxies={}
for m in items:
    p=[proxy(s*1.816,.334,0,.368,.154,1.633) for s in [-1,1]]
    p.extend(proxy(s*1.823,1.276,t*.752,.188,2.552,.188) for s in [-1,1] for t in [-1,1])
    if m==step:
        p.extend(proxy((i-2.5)*.558,.345,-.222*(-1)**i,.455,.132,.792) for i in range(6))
    else:
        p.append(proxy(0,.326 if m!=crawl else .463,0,3.264,.17,.246 if m==beam else 1.327))
    if m in (tunnel,crawl):
        top=2.388 if m==tunnel else 1.735
        p.extend(proxy(0,(top+.411)/2,.689*s,3.261,top-.411,.129) for s in [-1,1])
        p.append(proxy(0,top+.062,0,3.261,.124,1.371))
    proxies[m.__name__]=p
route_height=deck+.912
route=[(-11.878,0),(7.944,0)]
