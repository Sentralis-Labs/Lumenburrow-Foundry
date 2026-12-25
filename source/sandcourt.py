"""Caravanserai Courtyard Modules. Sandstone arcade bays."""
from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("412c34 693934 934632 bb6840 d4874b e5a869 f4cd90 f9e5b5 153e51 16686e 27908c 72bfa2 a03932 cf5833 845033 e0ae56".split())
theme=["desert","inn","travel"]


def stripe(x,y,z,w,d,c):
    box(x,y,z,w,d,.045,c)


def star(x,y,z,r,c):
    for i in range(4):
        a=i*pi/2
        rod((x+r*cos(a),y,z+r*sin(a)),(x+r*cos(a+pi/2),y,z+r*sin(a+pi/2)),r*.157,c,4)



title="Caravanserai Courtyard Modules"
category="structure"


def entry():
    for s in (-1,1):
        x=1.215*s
        box(x,0,1.5,.57,.52,3,20)
        box(x,-.261,.327,.561,.143,.654,18)
        pot(x,-.301,.263,[(0,.207),(.218,.208),(.345,.141),(1.498,.131),(1.584,.22),(1.637,.222)],22,8)
        for z in (.21,.54,1.879):
            stripe(x,-.31,z,.547,.366,25)
        for j in range(8):
            def point(i):
                t=i/8
                return (.93*(1-t*t),2.041+.801*t)
            l,h=point(j)
            r,k=point(j+1)
            a,b=sorted([(l*s,h),(r*s,k)])
            loft([[(u,y,z) for u,z in [a,(a[0],3),(b[0],3),b]] for y in (-.26,.26)],21 if j%2 else 20)
            rod((a[0],-.264,a[1]),(b[0],-.264,b[1]),.069,23 if j%2 else 19)
    box(0,-.261,2.901,.234,.166,.189,25)
    stripe(0,-.25,2.968,3,.105,23)


def shade():
    for s in (-1,1):
        x=1.326*s
        box(x,0,1.5,.348,.379,3,21)
        box(x,-.382,2.596,.155,1.236,.138,17)
        rod((x,-.122,1.96),(x,-.852,2.586),.068,18)
        box(x,-.039,.278,.347,.484,.556,19)
    box(0,0,2.816,2.98,.391,.363,20)
    box(0,-.911,2.593,2.984,.107,.135,18)
    for i in range(10):
        x=-1.35+i*.3
        loft([[(u,y,z) for y,z in [(-1.016,2.616),(-.108,2.825),(-.108,2.879),(-1.016,2.67)]] for u in (x-.15,x+.15)],28 if i%2 else 22)
        box(x,-1.005,2.551,.298,.061,.178,29 if i%2 else 23)


def lattice():
    for s in (-1,1):
        box(1.18*s,0,1.5,.64,.419,3,21)
        box(.881*s,-.213,1.594,.141,.149,1.774,18)
    for z,h in ((.405,.816),(2.691,.618)):
        box(0,0,z,1.75,.415,h-.006,21)
    for z in (.796,2.399):
        box(0,-.163,z,2.022,.422,.136,17)
        stripe(0,-.379,z,1.934,.041,26)
    box(0,.094,1.596,1.754,.079,1.601,24)
    for j in range(4):
        for i in range(4):
            star((i-1.5)*.405,.05,.99+j*.401,.206,19)
    box(0,0,1.596,.087,.228,1.582,18)


def parapet():
    box(0,0,.256,3,.407,.512,20)
    stripe(0,-.214,.314,3,.077,25)
    box(0,0,.537,3,.478,.078,22)
    for i in range(6):
        x=-1.25+.5*i
        box(x,0,.631,.31,.402,.122,21)
        box(x,0,.735,.184,.389,.11,22)


def plinth():
    box(0,0,.09375,3,2.976,.1875,19)
    for i in range(6):
        for j in range(6):
            box((i-2.5)*.5,(j-2.5)*.5,.2125,.488,.488,.075,20 if (i+j)%2 else 21)
    for s in (-1,1):
        for j in range(6):
            box((j-2.5)*.5,s*1.491,.104,.42,.018,.078,25)


def corner():
    box(0,0,1.5,.863,.863,3,20)
    for z in (.184,2.866):
        box(0,0,z,1.017,1.017,.244,19)
    box(0,-.437,1.52,.515,.064,2.127,18)
    for s in (-1,1):
        box(s*.442,0,1.531,.084,.531,2.146,19)
        box(s*.396,-.406,1.556,.105,.114,2.475,22)
    for j in range(4):
        star(0,-.47,.768+.48*j,.211,26)


items={
    entry:("Pointed gateway","stone voussoirs",None,(0,-3.27,0,0)),
    shade:("Striped arcade","shaded bay",None,[(x,-3.27,0,0) for x in (-3,3)]),
    lattice:("Carved lattice","diamond window",(3,3,.421),[(x,3.27,0,180) for x in (-3,0,3)]),
    parapet:("Crenellated wall","stepped parapet",(3,.79,.478),[(x,y,3,0 if y<0 else 180) for x in (-3,0,3) for y in (-3.27,3.27)]),
    plinth:("Tiled plinth","sandstone pavers",(3,.25,3),[(x,y,0,0) for x in (-3,0,3) for y in (-1.5,1.5)]),
    corner:("Corner buttress","blue lozenges",(1.017,3,1.017),[(x,y,0,0 if y<0 else 180) for x in (-4.935,4.935) for y in (-3.27,3.27)]),
}
proxies={"entry":[proxy(s*1.215,1.5,0,.57,3,.522) for s in (-1,1)]+[proxy(0,2.646,0,1.86,.708,.522)],
         "shade":[proxy(s*1.326,1.5,0,.348,3,.402) for s in (-1,1)]+[proxy(0,2.753,.411,3,.482,1.173)]}
route_height=1.183
route=[(0,4.912),(0,-1.993)]
