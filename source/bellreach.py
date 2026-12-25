"""Bellreach. A timber ferry station with an open waiting bay."""
from math import sin,cos,tau
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
palette.extend("392f38 624438 88553a ab7049 c9945f e4bc7c 325267 427783 629890 dea34e f7d787 9c4942".split())
title="Bellreach   /   Ferry landing"
theme=["river","medieval"]
category="structure"
sides=(-1,1)


def pier():
    for s in sides:
        for j in range(3):
            pot(s*1.788,(j-1)*2.192,0,[(0,.149),(.479,.149)],17,8)
        box(s*1.736,0,.402,.191,5,.214,16)
    box(0,0,.509,4,5,.084,17)
    for j in range(20):
        box(0,(j-9.5)*.25,.569,4,.241,.102,18+j%3)
    for s in sides:
        box(s*1.952,0,.691,.092,5,.154,17)


def cleats():
    box(0,0,.069,.421,1.193,.138,16)
    for s in sides:
        pot(0,s*.361,.122,[(0,.14),(.113,.126),(.383,.093),(.416,.163),(.514,.163)],22,8)
        for z in (.234,.292,.35):
            pot(0,s*.361,z,[(0,.144),(.053,.143)],20,10)
    rod((.113,-.351,.314),(.113,.351,.314),.034,20,6)


def bay():
    for s in sides:
        for j in sides:
            box(s*1.406,j*.737,1.168,.131,.142,2.336,17)
            box(s*1.406,j*.737,.167,.211,.223,.334,22)
        box(0,s*.737,2.327,3.189,.148,.274,18)
        box(s*1.321,0,.496,.486,1.585,.102,20)
        for j in sides:
            box(s*1.226,j*.512,.239,.095,.089,.478,17)
        box(s*1.461,0,.861,.087,1.599,.317,19)
        loft([[(x,y,z+h) for x,y,z in [(-1.746,min(0,s*1.027),2.32 if s<0 else 2.839),(1.746,min(0,s*1.027),2.32 if s<0 else 2.839),(1.746,max(0,s*1.027),2.32 if s>0 else 2.839),(-1.746,max(0,s*1.027),2.32 if s>0 else 2.839)]] for h in (0,.131)],23)
    box(0,0,2.964,3.596,.167,.144,22)


def ramp():
    loft([[(x,y,h+k*y*.25) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for h,k in [(0,0),(.345,1)]],17)
    for j in range(10):
        m=(j-5)*.2
        loft([[(x,y,h+y*.25) for x,y in [(-1,m),(1,m),(1,m+.197),(-1,m+.197)]]
              for h in (.317,.37)],18+j%2)
    for s in sides:
        rod((s*.916,-.948,.141),(s*.916,.948,.618),.044,22)


def paddles():
    for s in sides:
        box(s*.489,0,.073,.144,.59,.146,16)
        box(s*.489,0,.623,.085,.097,1.246,17)
    for z in (.223,1.127):
        box(0,0,z,1.187,.144,.094,19)
    for j in range(4):
        x=(j-1.5)*.251
        rod((x,-.091,.039),(x,-.091,1.561),.031,20,6)
        box(x,-.092,.089,.136,.072,.053,18)
        loft([[(x+a*w,-.091+b*.031,z) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for w,z in [(.028,1.326),(.099,1.473),(.11,1.876),(.074,1.948)]],23 if j%2 else 27)
        box(x,-.095,1.705,.212,.074,.067,26)
    box(0,-.117,.041,1.119,.152,.082,16)


def signal():
    box(0,0,.163,.384,.413,.326,22)
    box(0,0,1.136,.172,.17,2.272,17)
    box(0,-.196,2.128,.16,.963,.116,19)
    rod((0,-.479,1.661),(0,-.479,2.102),.034,16,6)
    pot(0,-.479,1.473,[(0,.224),(.076,.202),(.169,.127),(.331,.106),(.421,.051)],25,10)
    pot(0,-.479,1.367,[(0,.041),(.064,.071),(.133,.037)],26,8)
    rod((0,-.476,1.398),(0,-.512,.78),.018,21,6)


items={
    pier:("Ferry platform","wharf deck",(4,.62,5),(0,0,0,0)),
    cleats:("Mooring pair","posts rope",(.362,.592,1.103),(-1.488,1.661,.62,0)),
    bay:("Waiting bay","shelter benches",None,(0,-.544,.62,0)),
    ramp:("Boarding ramp","apron incline",None,(0,-3.5,0,0)),
    paddles:("Oar station","paddle stand",(1.158,1.887,.323),(1.412,1.644,.62,-12)),
    signal:("Signal bell","rope gong",(.322,2.211,.404),(1.466,-1.956,.62,-45)),
}
proxies={
    "bay":[proxy(s*1.305,1.127,0,.498,2.254,1.681) for s in sides]+[proxy(0,2.581,0,3.453,.766,2.032)],
    "ramp":[proxy(0,(.145+j*.05)/2,.9-.2*j,2,.145+j*.05,.2) for j in range(10)],
}
route=[(0,2.772),(0,-2.114)]
route_height=1.542
