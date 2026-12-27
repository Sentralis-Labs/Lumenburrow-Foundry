from math import sin, cos, tau
from source.mesh import box, rod, loft, palette, pot
from source.collision import box as proxy

palette.extend("323848 475464 667589 8aa4b5 b6cee1 d3e8ed f8f4e8 523630 885036 a7704b c49761 f1af3d e78a25 975343 345565 203442".split())
category = "structure"
theme = ["snow", "cliff", "trail", "mountain"]


def slab(x,y,z,w,d,h,c):
    # Chamfered stone with a small lip of snow above.
    corners=[(-1,-.64),(-.74,-1),(.59,-1),(1,-.52),(1,.76),(.63,1),(-.77,1),(-1,.82)]
    for a,b,s,t,col in ((0,.928,.846,1,c),(.916,1,1,.898,22)):
        loft([[(x+u*w*r/2,y+v*d*r/2,z+k*h) for u,v in corners] for k,r in ((a,s),(b,t))],col)


def stripe(x,y,z):
    box(x,y,z,.154,.143,.279,24)
    box(x,y,z+.071,.173,.168,.096,27)
    box(x,y,z+.143,.191,.184,.06,22)

title = "Cliffside Stair Runs"


def stair(direction,style):
    for i in range(8):
        x,z=direction*(i-3.5)*.375,(i+1)*.15
        h=z if style=="stone" else .15
        color=17+i%3 if style=="stone" else 24+i%2
        box(x,0,z-h/2-.015,.375,2.182,h-.03,color)
        box(x+direction*.024,0,z-.015,.327,2.182,.03,color)
        box(x-direction*.1635,0,z-.015,.048,2.182,.03,27 if i in (0,7) else 20)
        box(x,-1.082,z-.044,.312,.046,.068,22)
        if style!="stone" and i in (2,5,7):
            for y in (-.756,.756):
                box(x,y,(z-.111)/2,.143,.187,z-.111,23)
    for y in (-.943,.943):
        if style!="stone":
            rod((-direction*1.293,y,.071),(direction*1.362,y,1.133),.094,23)
        for i in (0,3,7):
            x,z=direction*(i-3.5)*.375,(i+1)*.15
            box(x,y,z+.429,.114,.119,.931,23)
            stripe(x,y,z+.914)
        rod((-direction*1.391,y,.916),(direction*1.398,y,2.031),.082,24)
        if style=="rope":
            for i in range(7):
                x,z=direction*(i-3.5)*.375,(i+1)*.15
                for a,b in ((.096,.926),(.762,.239)):
                    rod((x,y,z+a),(x+direction*.375,y,z+b),.028,26)
        elif style=="stone":
            for i in range(8):
                box(direction*(i-3.5)*.375,y,(i+1)*.15+.127,.375,.162,.29,16)
        elif style=="pickets":
            for i in (1,2,4,5,6):
                box(direction*(i-3.5)*.375,y,(i+1)*.15+.391,.082,.088,.83,25)
        else:
            for i in (2,5):
                x,z=direction*(i-3.5)*.375,(i+1)*.15
                box(x,y,z+.637,.093,.119,1.366,23)
                pot(x,y,z+1.217,[(0,.124),(.281,.118)],27,6)
                pot(x,y,z+1.464,[(0,.134),(.173,.028)],16,6)


def pickets():
    stair(1,"pickets")


def stone():
    stair(-1,"stone")


def lantern():
    stair(1,"light")


def rope():
    stair(-1,"rope")


def landing():
    box(0,0,.493,2.778,2.072,.986,17)
    box(0,0,1.046,3,2.774,.179,23)
    for i in range(10):
        box((i-4.5)*.3,0,1.152,.3,2.735,.096,25 if i%3 else 24)
    box(0,-1.212,1.641,2.916,.128,.142,23)
    for x in (-1.336,0,1.336):
        box(x,-1.212,1.435,.133,.116,.656,24)
        stripe(x,-1.212,1.772)
    for x in (-1.031,1.031):
        rod((x,-1.342,.988),(x,-.952,.339),.124,25)


def cairn():
    landing()
    for i in range(5):
        slab(.071*(-1)**i,1.113,1.192+.284*i,1.548-.21*i,.554-.042*i,.317,16+i%3)
    box(.036,1.107,2.793,.111,.119,.472,28)
    for x in (-1.077,1.021):
        slab(x,1.109,1.184,.639,.518,.449,18)


def rest():
    landing()
    for x in (-1.078,1.078):
        box(x,1.14,1.415,.134,.418,.483,23)
        box(x,1.296,1.773,.111,.151,1.204,23)
    box(0,1.111,1.672,2.666,.536,.123,26)
    for z in (1.924,2.179):
        box(0,1.208,z,2.656,.113,.204,24)
    box(0,1.21,2.299,2.634,.137,.069,22)


def gauge():
    landing()
    for x in (-1.278,1.278):
        rod((x,1.114,1.173),(0,1.114,2.423),.121,24)
    box(0,1.114,2.394,.296,.197,2.421,23)
    for i in range(8):
        box(.037*(i%2),1.009,1.651+i*.246,.276-.072*(i%2),.053,.111,27 if i%2 else 22)
    slab(0,1.114,3.558,.561,.473,.164,17)


def bells():
    landing()
    for x in (-.876,.876):
        box(x,1.122,2.127,.155,.168,1.881,23)
        rod((x,1.122,2.373),(x*.413,1.122,2.974),.092,25)
    box(0,1.122,2.971,2.314,.237,.197,24)
    box(0,1.122,3.089,2.332,.278,.062,22)
    for x in (-.414,0,.414):
        z=2.271 if x else 2.103
        pot(x,1.121,z,[(0,.187),(.237,.111),(.314,.064)],27,8)
        pot(x,1.121,z-.076,[(0,.041),(2.991-z,.04)],16,6)


items = {
    lantern: ("Lantern stair", "light ascent", None,(-4.5,1.5,0,0)),
    bells: ("Warning bell landing", "alarm bronze", None,(-1.5,1.5,0,0)),
    gauge: ("Snow staff landing", "marker measure", None,(1.5,1.5,0,0)),
    stone: ("Slate cliff stair", "stone descent", None,(4.5,1.5,0,0)),
    pickets: ("Larch picket stair", "timber ascent", None,(-4.5,-1.5,0,0)),
    rest: ("Seated stair landing", "rest bench", None,(-1.5,-1.5,0,0)),
    cairn: ("Cairn landing", "stone pile", None,(1.5,-1.5,0,0)),
    rope: ("Lattice rope stair", "woven descent", None,(4.5,-1.5,0,0)),
}
proxies = {}
flights = {"lantern":1,"pickets":1,"stone":-1,"rope":-1}
for fn in items:
    k=fn.__name__
    if k in flights:
        proxies[k]=[proxy(flights[k]*(i-3.5)*.375,(i+1)*.075,0,.375,(i+1)*.15,1.712) for i in range(8)]
        proxies[k]+=[proxy(0,1.12,y,2.942,2.21,.154) for y in (-.949,.949)]
    else:
        proxies[k]=[proxy(0,.6,0,3,1.2,2.735),proxy(0,1.496,1.222,2.862,.592,.142),
                    proxy(0,1.872,-1.107,2.524,1.344,.501)]
route = [(-2.921,1.5),(2.921,1.5)]
route_height = 2.13
