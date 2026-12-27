from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy

palette.extend("483031 7d4233 a75136 c67a4d c5996d deb586 ebc89a f6dcb6 fcede2 363e4b 606574 8e9597 345967 59828a 89b2ad b6cec1".split())
category = "structure"
theme = ["dune", "coast", "management", "beach"]
grade = .3


def grass(x,y,z):
    for i in range(-2,3):
        rod((x,y,z),(x+.077*i,y+.079*(i%2),z+.532-.069*abs(i)),.036,28+i%3,3)

title = "Dune Brush Stabilizers"


def sand():
    box(0,0,.1,3,3,.2,21)
    box(0,0,.243,3,3,.114,23)


def bundle(x,y,u,v,z,r):
    rod((x,y,z),(u,v,z),r,20,7)
    for t in (.183,.807):
        a,b=x+(u-x)*t,y+(v-y)*t
        rod((a,b,z),(a+(u-x)*.044,b+(v-y)*.044,z),r+.013,25,7)
    for i in (-1,0,1):
        rod((x+.079*i,y,z+.061),(u,v+.081*i,z+.097+.067*(i%2)),.042,19+i,4)


def cells():
    sand()
    for y in (-1.25,-.453,.372):
        bundle(-1.331,y,1.344,y,.409,.123)
    for x in (-1.196,-.41,.41,1.196):
        bundle(x,-1.318,x,.452,.483,.116)
        for y in (-1.25,.372):
            pot(x,y,.222,[(0,.05),(.464,.043)],26,5)


def wing():
    sand()
    for s in (-1,1):
        for i in range(8):
            x=s*(.086+i*.174)
            y=-1.109+i*.191
            box(x,y,.756,.123,.158,.973,26+i%2)
            box(x,y,1.214,.129,.166,.103,18)
        for z in (.494,.981):
            rod((0,-1.182,z),(s*1.391,.36,z),.056,20)
    grass(.064,-.612,.281)


def crest():
    sand()
    for j in range(3):
        y=.266-j*.357
        for i in range(7):
            x=(i-3)*.406
            z=.353+.157*(2-j)
            rod((x-.186,y,.231),(x+.073,y-.338,z+.125*(i%2)),.118,20+i%3,5)
        bundle(-1.267,y-.209,1.281,y-.209,.363+.116*(2-j),.092)


def toe():
    sand()
    for x in (-1.153,-.391,.391,1.153):
        box(x,-.233,.652,.121,1.213,.789,20)
        box(x,.288,.792,.145,.171,1.021,25)
    for i in range(4):
        box(0,-.791,.379+i*.121,2.639,.137,.099,26+i%2)
    for y in (-.533,-.183,.171):
        bundle(-1.355,y,1.355,y,.418,.147)
    grass(0,-1.013,.25)


def slalom():
    sand()
    for j in range(3):
        x=(j-1)*.859
        for i in range(4):
            y=-.937+i*.332
            box(x,y,.591,.128,.108,.685,26)
            box(x,y,.918,.139,.121,.117,18)
        for z in (.419,.678):
            rod((x,-1.173,z),(x,.289,z),.082,20)
    for x,y in ((-.427,.163),(.423,-1.013)):
        bundle(x-.431,y,x+.431,y,.55,.109)
        grass(x,-.381,.265)


def brush():
    sand()
    for i in range(13):
        x=(i-6)*.195
        rod((x,-.533,.242),(x+.148,-.179,1.304-.119*(i%3)),.046,17+i%3,4)
        for dx in (-.112,.127):
            rod((x+.067,-.353,.718),(x+dx,-.205,1.038),.038,20,4)
    for z in (.49,.825):
        rod((-1.341,-.522+(z-.241)*.361,z),(1.344,-.522+(z-.241)*.361,z),.058,27)
    for x in (-1.327,1.327):
        box(x,-.356,.741,.117,.148,1.066,25)


def net():
    sand()
    for i in range(10):
        x=(i-4.5)*.298
        rod((x,-1.286,.308),(x,.428,.308),.029,20)
    for i in range(6):
        y=-1.235+i*.311
        rod((-1.396,y,.335),(1.396,y,.335),.028,19)
        for x in (-1.327,1.327):
            pot(x,y,.247,[(0,.065),(.199,.049)],25,5)
    for x in (-.907,-.286,.304,.89):
        grass(x,-.451,.282)
        grass(x,.169,.263)


def steps():
    sand()
    for i in range(3):
        x=(i-1)*.828
        y=.142-.381*i
        for j in range(3):
            bundle(x-.495,y,x+.493,y,.395+j*.213,.119)
        for u in (-.291,.291):
            pot(x+u,y-.121,.22,[(0,.067),(.822,.055)],25,6)
        grass(x,y-.445,.239)


items = {
    brush: ("Twig windbreak", "branches fence", None,(-4.5,1.5,0,0)),
    toe: ("Brush pack crib", "toe wall", None,(-1.5,1.5,0,0)),
    wing: ("Chevron sand catcher", "wind fence", None,(1.5,1.5,0,0)),
    steps: ("Offset fascine tiers", "staggered bundles", None,(4.5,1.5,0,0)),
    cells: ("Checkerboard wattles", "square cells", None,(-4.5,-1.5,0,0)),
    crest: ("Raked dune thatch", "buried brush", None,(-1.5,-1.5,0,0)),
    net: ("Pinned mesh planting", "net runners", None,(1.5,-1.5,0,0)),
    slalom: ("Baffled sand pen", "permeable walls", None,(4.5,-1.5,0,0)),
}
proxies={}
for fn,z,d,h in ((brush,.395,.38,.912),(toe,.246,1.27,.812),(wing,.412,1.594,.931),
                 (steps,.336,1.114,.711),(cells,.43,1.875,.341),(crest,.286,1.293,.534),
                 (net,.474,1.72,.288),(slalom,.437,1.457,.63)):
    proxies[fn.__name__]=[proxy(0,.15,0,3,.3,3),proxy(0,.3+h/2,z,2.709,h,d)]
route = [(-5.93,.44),(5.93,.44)]
route_height = 1.224
