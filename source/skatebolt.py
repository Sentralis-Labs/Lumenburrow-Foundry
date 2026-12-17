"""Skatebolt. Six static street obstacles."""
title="Skatebolt   /   Municipal park"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("211c32 303146 47415a 5c5874 827a87 a6a3ae c6c7c6 efe5cc 14625e 24a393 aada59 ff993f dc5041 723c5b b95975".split())
category="structure"
theme=["modern","urban"]

curve=[(-1.5+2*sin(i*pi/24),.024+2*(1-cos(i*pi/24))) for i in range(13)]+[(1.5,2.024)]
ramp=[(-1,.022),(1,.672)]
boxline=[(-2.25,.02),(-.942,.694),(.942,.694),(2.25,.02)]


def ribbon(path,w):
    for i,((x,h),(u,v)) in enumerate(zip(path,path[1:])):
        loft([[(x,-w,0),(u,-w,0),(u,w,0),(x,w,0)],
              [(x,-w,h),(u,-w,v),(u,w,v),(x,w,h)]],21)
        for s in [-1,1]:
            y=s*(w+.009)
            loft([[(x,y-.014,0),(u,y-.014,0),(u,y+.014,0),(x,y+.014,0)],
                  [(x,y-.014,h*.893),(u,y-.014,v*.893),(u,y+.014,v*.893),(x,y+.014,h*.893)]],24 if i%2 else 25)


def quarter():
    ribbon(curve,1.69)
    rod((.516,-1.711,2.017),(.516,1.711,2.017),.046,17,8)
    for s in [-1,1]:
        box(1.391,s*1.538,2.429,.092,.091,.858,18)
    box(1.39,0,2.841,.11,3.162,.11,26)
    box(1.39,0,2.435,.079,3.163,.079,18)


def pyramid():
    loft([[(-a,-a,h),(a,-a,h),(a,a,h),(-a,a,h)] for a,h in [(1.861,0),(1.861,.038),(.713,.912)]],21)
    box(0,0,.936,1.417,1.417,.048,18)
    for s in [-1,1]:
        box(0,s*.631,.963,1.316,.061,.006,27)
        box(s*.631,0,.963,.061,1.19,.006,27)


def kicker():
    ribbon(ramp,.869)
    for x in [.49,.663]:
        loft([[(u,y,.022+(u+1)*.325+h) for u,y in [(x,-.851),(x+.086,-.851),(x+.086,.851),(x,.851)]] for h in [0,.005]],26)
    box(.992,0,.328,.03,1.745,.65,18)

def funbox():
    ribbon(boxline,1.162)
    box(0,.674,.886,1.873,.496,.384,18)
    box(0,.674,1.098,1.889,.509,.041,27)
    for s in [-1,1]:
        box(s*.849,-.381,.697,.118,1.411,.006,23)


def rail():
    for x in [-1.443,0,1.443]:
        box(x,0,.044,.29,.511,.088,17)
        box(x,0,.322,.094,.096,.555,24)
        box(x,0,.142,.098,.101,.071,26)
    rod((-1.661,0,.629),(1.661,0,.629),.062,18,12)


def pad():
    box(0,0,.106,3.182,1.66,.212,18)
    box(0,0,.249,3.262,1.722,.074,21)
    for s in [-1,1]:
        box(0,s*.82,.289,3.24,.078,.006,25)
        for i in range(7):
            box(s*(1.451-.147*i),-.846,.115,.075,.032,.109,26)


items={
    quarter:("Quarter pipe","curved deck",None,(-5.354,2.816,0,0)),
    pyramid:("Pyramid bank","four slopes",None,(0,2.816,0,0)),
    funbox:("Fun box","grind ledge",None,(5.354,2.816,0,0)),
    kicker:("Kicker","launch ramp",None,(-5.354,-2.641,0,0)),
    rail:("Grind bar","round rail",None,(0,-2.641,0,0)),
    pad:("Manual pad","balance platform",(3.262,.286,1.722),(5.354,-2.641,0,0)),
}


def steps(points,w):
    return [proxy((x+u)/2,(h+v)/4,0,u-x,(h+v)/2,2*w)
            for (x,h),(u,v) in zip(points,points[1:])]


def split(points):
    return [(x+(u-x)*i/6,h+(v-h)*i/6)
            for (x,h),(u,v) in zip(points,points[1:]) for i in range(6)]+[points[-1]]


proxies={
    "quarter":steps(curve,1.69)+[proxy(1.39,2.445,0,.106,.842,3.162)],
    "kicker":steps(split(ramp),.869),
    "funbox":steps(split(boxline),1.162)+[proxy(0,.906,-.674,1.877,.424,.5)],
    "rail":[proxy(x,.283,0,.102,.566,.112) for x in [-1.443,0,1.443]]+[proxy(0,.629,0,3.322,.122,.122)],
    "pyramid":[proxy(0,.48,0,1.426,.96,1.426)],
}
for j in range(4):
    r=.713+.287*j
    h=.912-.874*(j+.5)/4
    for s in [-1,1]:
        proxies["pyramid"].extend([proxy(s*(r+.1435),h/2,0,.287,h,2*r),
                                   proxy(0,h/2,s*(r+.1435),2*r+.574,h,.287)])
route=[(-7.2,0),(7.2,0)]
