from math import sin, cos, tau
from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy

palette.extend("271d25 432827 693d2f 885036 94683a b68a4c f5d581 cfcc7a 8a954f 536336 344325 306561 51948a 87c6ac d2a75c 21474b".split())
category = "structure"
theme = ["marsh", "restoration", "peat", "bog"]
water = .24
level = .36


def sod(x,y,z,w,d,h,c=24,lean=0):
    outline=[(-1,-.51),(-.51,-1),(.803,-.919),(1,-.471),(.891,.712),(.367,1),(-.692,.953),(-1,.62)]
    for a,b,r,s,col in ((0,.868,1,.904,17),(.854,1,.919,.817,c)):
        loft([[(x+u*w*scale/2+lean*e,y+v*d*scale/2,z+h*e) for u,v in outline]
              for e,scale in ((a,r),(b,s))],col)


def sedge(x,y,z,r):
    for i in range(5):
        a=tau*i/5
        rod((x,y,z),(x+r*cos(a)*.47,y+r*sin(a)*.42,z+r*(.733+.136*(i%3))),.109*r,23+i%3,3)
    rod((x,y,z),(x+.077,y,z+r*1.336),.047*r,21,3)

title = "Drain Plugs and Rewetting Fixtures"


def channel():
    box(0,0,.087,3,3,.174,16)
    box(0,-.25,.207,3,1.5,.066,27)
    for y,d in ((1,1),(-1.25,.5)):
        box(0,y,(level+.113)/2,3,d,level-.193,17)
        box(0,y,level-.043,3,d,.086,24)


def hurdle():
    channel()
    for i in range(6):
        y=.393-i*.263
        pot(0,y,.162,[(0,.053),(.847,.041)],18,5)
    for i in range(6):
        for j in range(7):
            a=.61-j*.242
            w=.072*(-1)**(i+j)
            z=.305+i*.107
            rod((w,a,z),(-w,a-.25,z),.058,19+i%2,5)
    for i in range(3):
        sod(-.247,.25-i*.468,.161,.542,.538,.394,23)


def barrel():
    channel()
    for i in range(3):
        x=(i-1)*.273
        rod((x,.591,.404),(x,-1.066,.404),.159,20,8)
        for y in (-.692,.232):
            rod((x,y-.047,.404),(x,y+.048,.404),.176,17,8)
    rod((0,.549,.628),(0,-1.05,.628),.143,21,8)
    for x in (-.394,.394):
        for y in (-.687,.273):
            pot(x,y,.148,[(0,.048),(.694,.039)],18,5)


def notch():
    channel()
    for y in (-.946,.458):
        box(0,y,.715,.219,.155,1.196,17)
        box(0,y,1.173,.232,.175,.115,21)
        rod((.024,y,.918),(.641,y,.219),.083,19)
    for z in (.315,.497,.679):
        box(0,-.249,z,.133,1.396,.172,19)
    for y in (-.707,.206):
        box(0,y,.853,.132,.492,.171,20)
    for x in (-.089,.089):
        for y in (-.82,.324):
            box(x,y,.602,.099,.092,.839,18)


def elbow():
    channel()
    for s in (-1,1):
        rod((-.344,-.214,.524),(.223,-.211+s*.818,.524),.154,25,6)
        for i in range(5):
            x=-.316+i*.148
            y=-.23+i*.193*s
            pot(x,y,.146,[(0,.132),(.566+.063*(i%3),.101)],18+i%3,6)
    sedge(-.428,-.205,.228,.521)


def pipe():
    channel()
    for y in (-.733,.237):
        sod(.03,y,.162,.923,.711,.721,24)
    rod((-.693,-.237,.402),(.724,-.237,.402),.235,16,10)
    for x in (-.664,.645):
        rod((x-.064,-.237,.402),(x+.064,-.237,.402),.276,30,10)
    rod((.696,-.237,.402),(.789,-.237,.402),.199,16,10)
    box(-.254,-.236,.628,.157,.717,.671,18)
    box(-.254,-.236,1.091,.062,.094,.384,16)
    box(-.254,-.236,1.262,.113,.384,.084,20)


def blocks():
    channel()
    for i in range(3):
        for j in range(4):
            x=.147*(-1)**(i+j)
            y=.421-j*.423
            sod(x,y,.159+i*.182,.845,.586,.238,18+i if i!=2 else 23)
    sedge(-.219,.041,.712,.382)


def stakes():
    channel()
    for i in range(9):
        y=.439-i*.173
        x=.552*cos(i*.393)
        box(x,y,.517,.183,.262,.734,19+i%2)
        box(x,y,.884+.027*(i%2),.19,.268,.067,21)
    for x,y in ((.519,.24),(-.514,-.743)):
        rod((x,y,.736),(x+.5,y,.226),.089,17)
        pot(x+.5,y,.139,[(0,.073),(.292,.066)],18,5)


def rill():
    channel()
    for y in (.268,-.747):
        box(0,y,.458,1.525,.519,.551,17)
        box(0,y,.768,1.541,.538,.115,24)
    for i in range(5):
        box((i-2)*.335,-.242,.229+i*.036,.335,.566,.178+i*.072,18+i%3)
    for y in (.016,-.502):
        box(0,y,.547,1.89,.093,.601,19)
    sedge(.361,.231,.801,.332)


items = {
    hurdle: ("Woven willow check", "wattle drain", None,(-4.5,1.5,0,0)),
    notch: ("Notched board weir", "spill slot", None,(-1.5,1.5,0,0)),
    pipe: ("Sleeved pipe plug", "sluice shoe", None,(1.5,1.5,0,0)),
    blocks: ("Staggered sod stack", "peat plug", None,(4.5,1.5,0,0)),
    barrel: ("Bound coir rolls", "fiber baffle", None,(-4.5,-1.5,0,0)),
    elbow: ("Chevron pile check", "timber elbow", None,(-1.5,-1.5,0,0)),
    stakes: ("Swept stake curtain", "palisade arc", None,(1.5,-1.5,0,0)),
    rill: ("Stepped bypass flume", "water chute", None,(4.5,-1.5,0,0)),
}
proxies = {}
for fn,w,h in ((hurdle,.83,.988),(notch,.477,1.309),(pipe,1.406,1.166),(blocks,1.083,.774),
               (barrel,.873,.795),(elbow,.959,.793),(stakes,1.274,.917),(rill,1.558,.839)):
    proxies[fn.__name__]=[proxy(0,.18,-1,3,.36,1),proxy(0,.18,1.25,3,.36,.5),
                          proxy(0,h/2,.25,w,h,1.495)]
route = [(-5.92,.36),(5.92,.36)]
route_height = 1.29
