"""Underflow. Passage tiles for a submerged dungeon."""
title="Underflow   /   Drowned passages"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("272038 403152 51486a 6d6480 9994a3 b5c2bc 153956 206580 309fa3 82e0cd c38f50 ffe5a2".split())
category="structure"


def pool(w,d):
    box(0,0,.182,w,d,.364,22)
    box(0,0,.392,w,d,.056,23)
    for j in range(7):
        x=(j-3)*w*.116
        for k in range(3):
            y=(k-1)*d*.26+.196*sin(j*4+k)
            box(x,y,.426,.046,.124*d+.124*cos(j*7+k),.016,24 if j%3 else 25)


def passage():
    pool(3.046,4)
    for s in [-1,1]:
        for i in range(5):
            box(s*1.758,(i-2)*.8,.357,.484,.8,.714,17+i%2)
            box(s*1.758,(i-2)*.8,.747,.484,.8,.079,19)
        for i in range(4):
            x=s*(1.974+.066*sin(i*4))
            pot(x,(i-1.5)*.999,.014,[(0,.437),(.94,.359),(1.253+.274*cos(i),.246)],17+i%2,6)


def pier():
    for s in [-1,1]:
        for t in [-1,1]:
            x,y=.634*s,.551*t
            pot(x,y,0,[(0,.31),(.253,.293),(.463,.172),(1.214,.171)],18,8)
            pot(x,y,.876,[(0,.208),(.183,.219)],26,8)
        box(.622*s,0,1.181,.231,2.009,.201,17)
    for i in range(7):
        box(0,(i-3)*.29,1.313,1.889,.284,.153,19+i%2)


def shelf():
    for i in range(4):
        x=(i-1.5)*.876
        y=.179*sin(i*3.8)
        pot(x,y,0,[(0,.467),(.487,.416),(.537,.518),(.714,.469)],18,7)
        pot(x,y,.707,[(0,.474),(.097,.416)],20,7)
        rod((x-.171,y,.802),(x+.168,y,.802),.021,25)


def rapids():
    pool(3.046,4)
    for s in [-1,1]:
        box(s*1.758,0,.357,.484,4,.714,18)
        box(s*1.758,0,.747,.484,4,.079,19)
        for i in range(6):
            y=(i-2.5)*.554
            x=s*(1.173+.127*sin(i))
            pot(x,y,.327,[(0,.434),(.271,.319),(.528+.229*cos(i),.112)],17+i%2,6)
            for t in [-1,1]:
                rod((x*.672,y,.449),(x*.476+t*.091,y-.332-.157*cos(i+t),.441),.038,25,4)
    for i in range(7):
        x=(i-3)*.176
        rod((x,-.368+.422*sin(5*i),.428),(x+.088*cos(i),.325+.421*sin(5*i),.446),.027,24 if i%3 else 25,4)


def weir():
    box(0,0,.511,3.077,.616,1.022,17)
    for i in range(7):
        x=(i-3)*.431
        box(x,0,1.042,.426,.718,.14,19+i%2)
        if i%2:
            box(x,-.027,1.126,.273,.741,.096,24)
            box(x,-.368,.809,.271,.089,.708,23)
            pot(x,-.419,.389,[(0,.253),(.151,.167)],25,7)


def arch():
    for s in [-1,1]:
        x=1.312*s
        for i in range(5):
            box(x,0,.2775+i*.549,.548,.739,.555,17+i%2)
        for h in [.211,2.56]:
            box(x,0,h,.788,.918,.342,19)
            box(x,0,h+.141,.844,.976,.077,26)
    for j in range(11):
        a,b=j*pi/11,(j+1)*pi/11
        loft([[(r*cos(t),y,2.716+r*sin(t)) for t,r in [(a,.99),(b,.99),(b,1.492),(a,1.492)]] for y in [-.404,.404]],18+j%2)
    rod((0,-.386,3.946),(0,-.534,3.946),.217,25,6)


items={
    passage:("Cavern channel","waterway straight",None,(0,2,0,0)),
    rapids:("Rocky current","water rush",None,(0,-2,0,0)),
    arch:("Flood arch","submerged opening",None,(0,-.164,0,0)),
    pier:("Landing pier","stone dock",(1.791,1.323,1.914),(-3.148,.193,0,0)),
    shelf:("Crossing shelf","stepping stones",None,(0,1.821,0,0)),
    weir:("Overflow sill","cascade wall",(3.017,1.126,.643),(0,3.529,0,0)),
}
proxies={k:[proxy(1.774*s,.431,0,.449,.862,3.996) for s in [-1,1]] for k in ["passage","rapids"]}
proxies["arch"]=[proxy(1.217*s,1.278,0,.631,2.556,.768) for s in [-1,1]]+[proxy(0,3.631,0,2.131,1.11,.747)]
proxies["shelf"]=[proxy((i-1.5)*.876,.402,-.179*sin(i*3.8),.744,.804,.659) for i in range(4)]
route_height=1.401
route=[(0,3.771),(0,-.926)]
