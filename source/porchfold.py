from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy

palette.extend("302730 513328 7d5037 a87046 d9a36a e1b578 f8e1b2 fbf0cf 153331 275145 4e765d 86a766 8f3b30 b55a34 d27b37 eea849 6c9891 a6cbb8 dce5cb".split())
category = "structure"
theme = ["porch", "garden", "house", "modular"]


def plinth(h):
    if h>.2:
        box(0,0,.382,2.983,2.983,.764,22)
        box(0,0,.133,3,3,.266,18)
    box(0,0,h-.106,3,3,.088,18)
    for i in range(6):
        box((i-2.5)*.5,0,h-.031,.5,3,.062,19 if i%2 else 20)


def column(x,y,h):
    box(x,y,h+1.21,.144,.15,2.444,25)
    box(x,y,h+.264,.219,.232,.571,24)
    box(x,y,h+.562,.248,.246,.079,21)


def leaf(a,b,z,h,style):
    # Vertical leaf with jambs along its hinge axis and horizontal rails.
    (x,y),(u,v)=a,b
    dx,dy=u-x,v-y
    w=(dx*dx+dy*dy)**.5

    def beam(t,r,low,rise,d,c):
        loft([[(x+f*dx-s*dy/w,y+f*dy+s*dx/w,k)
              for f,s in ((t,-d),(r,-d),(r,d),(t,d))] for k in (low,low+rise)],c)
    beam(0,1,z,.093,.041,24)
    beam(0,1,z+h-.093,.093,.041,24)
    if style=="linen":
        beam(.04,.96,z+.08,h-.168,.022,23)
        beam(.04,.96,z+.174,.126,.031,29)
        beam(.04,.96,z+h-.32,.108,.031,24)
    if style=="slats":
        for i in range(9):
            beam(.04,.96,z+.127+i*(h-.328)/8,.085,.028,25 if i%2 else 26)
    if style=="cross":
        for i,j in ((.05,.95),(.95,.05)):
            rod((x+i*dx,y+i*dy,z+.056),(x+j*dx,y+j*dy,z+h-.051),.052,24)
    if style=="mesh":
        for i in range(4):
            beam(.19+i*.2,.241+i*.2,z+.049,h-.119,.031,26)
        beam(0,1,z+h*.66,.085,.038,25)


def fold(points,z,h,style):
    for a,b in zip(points,points[1:]):
        leaf(a,b,z,h,style)
    for x,y in points:
        pot(x,y,z,[(0,.052),(h,.052)],23,6)
        pot(x,y,z+h-.144,[(0,.066),(.127,.066)],28,6)

title = "Convertible Porches and Screens"


def concertina():
    plinth(.15)
    for x in (-1.321,1.321):
        column(x,1.274,.15)
    box(0,1.247,2.603,3,.224,.201,18)
    fold([(i*.408,1.293 if i%2 else .973) for i in range(-3,4)],.15,2.35,"linen")


def reveal():
    plinth(.15)
    for s in (-1,1):
        column(s*1.33,1.323,.15)
        fold([(s*(1.316-i*.127),1.291 if i%2==0 else .921) for i in range(4)],.15,2.316,"slats")
        rod((s*1.325,1.298,1.956),(s*.764,1.298,2.593),.069,19)
    box(0,1.285,2.574,3,.282,.214,24)
    box(0,1.276,2.702,3,.351,.066,30)


def parapet():
    plinth(.15)
    fold([(-1.382,1.262),(-.739,.977),(0,1.291),(.739,.977),(1.382,1.262)],.15,1.062,"cross")
    for x in (-1.338,1.338):
        box(x,1.269,.724,.164,.175,1.184,18)
        pot(x,1.269,1.28,[(0,.129),(.102,.113),(.231,.052)],31,6)


def wicket():
    plinth(.15)
    for s in (-1,1):
        column(s*1.294,1.242,.15)
        fold([(s*1.305,1.271),(s*.924,.952),(s*.794,1.409)],.15,1.289,"mesh")
        box(s*.764,1.362,.826,.166,.159,1.364,25)
        box(s*.764,1.362,1.541,.197,.204,.122,30)
    box(0,1.242,2.573,2.9,.246,.236,24)
    for i in range(7):
        box((i-3)*.363,1.242,2.812,.282,.116,.259,19 if i%2 else 26)


def lift():
    plinth(.9)
    box(0,1.321,1.419,3,.213,1.072,22)
    for x in (-1.317,1.317):
        column(x,1.313,.9)
        rod((x,1.295,3.035),(x,.271,3.24),.054,19)
    box(0,1.241,1.968,2.783,.424,.11,18)
    box(0,.822,3.321,2.872,1.264,.136,25)
    for x in (-.944,0,.944):
        box(x,.821,3.402,.889,1.196,.051,26)
    box(0,.223,3.302,2.925,.142,.217,30)


def table():
    plinth(.9)
    box(0,1.352,1.798,2.932,.159,1.831,25)
    for i in range(7):
        box((i-3)*.411,1.248,2.199,.348,.086,.779,22)
    box(0,1.052,1.741,2.532,.789,.117,19)
    box(0,.732,1.727,2.571,.112,.138,20)
    for x in (-1.006,1.006):
        rod((x,1.267,1.113),(x,.744,1.713),.089,24)
        rod((x,1.147,1.748),(x,1.274,1.748),.076,31,8)


def stack():
    plinth(.9)
    for x in (-1.311,1.311):
        column(x,1.299,.9)
    box(0,1.279,3.333,2.956,.215,.152,24)
    fold([(-1.328+i*.156,1.327 if i%2==0 else .947) for i in range(6)],.9,2.384,"cross")
    box(-.938,1.132,1.126,1.022,.583,.127,18)
    box(-.938,1.132,2.986,1.022,.583,.132,18)


def shutter():
    plinth(.9)
    for x in (-1.28,0,1.28):
        column(x,1.237,.9)
    box(0,1.212,3.304,2.942,.241,.223,24)
    box(0,1.237,1.417,2.957,.172,1.059,22)
    for s in (-1,1):
        fold([(s*.059,1.291),(s*.431,.939),(s*1.291,1.217)],1.942,1.264,"slats")
    box(0,1.12,1.943,2.958,.344,.108,19)


items = {
    lift: ("Lift panel hatch", "hatch prop", None,(-4.5,1.5,0,0)),
    table: ("Drop leaf ledge", "counter brace", None,(-1.5,1.5,0,0)),
    stack: ("Nested lattice stack", "storage screen", None,(1.5,1.5,0,0)),
    shutter: ("Folding window shutters", "shutter louver", None,(4.5,1.5,0,0)),
    reveal: ("Open screen threshold", "entry screens", None,(-4.5,-1.5,0,0)),
    parapet: ("Zigzag balustrade", "rail folding", None,(-1.5,-1.5,0,0)),
    concertina: ("Canvas concertina", "fabric partition", None,(1.5,-1.5,0,0)),
    wicket: ("Hinged wicket entrance", "gate entry", None,(4.5,-1.5,0,0)),
}
proxies = {}
for fn,(_,_,_,(x,y,z,yaw)) in items.items():
    h=.9 if y>0 else .15
    k=fn.__name__
    p=proxies[k]=[proxy(0,h/2,0,3,h,3)]
    if fn in (reveal,wicket,stack):
        gap=.658 if fn==wicket else .824
        for s in (-1,1):
            if fn==stack:
                center,width=((-.924,1.031) if s<0 else (1.313,.184))
            else:
                width=1.454-gap
                center=s*(gap+width/2)
            p.append(proxy(center,h+1.131,-1.183,width,2.261,.545))
        p.append(proxy(0,h+2.432,-1.255,2.901,.262,.26))
    else:
        rise={parapet:1.296,table:1.793}.get(fn,2.472)
        p.append(proxy(0,h+rise/2,-1.211,2.881,rise,.508))
        if fn==table:
            p.append(proxy(0,h+.846,-.819,2.543,.122,.323))
        if fn==lift:
            p.append(proxy(0,h+2.398,-.533,2.875,.149,.701))
route = [(-5.854,1.5),(5.854,1.5)]
route_height = 1.074
