"""Painted Minstrel Gallery. Three metre stage modules with a 30 cm deck."""
from source.collision import box as proxy
from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])



title="Painted Minstrel Gallery"
theme=["painted","medieval","court"]
category="structure"


def deck():
    box(0,.012,.115,3,2.976,.23,20)
    for i in range(15):
        box((i-7)*.2,0,.265,.198,3,.07,21 if i%3 else 22)
    for i in range(9):
        box((i-4)*.34,-1.483,.146,.147,.034,.129,27)


def column(x,y):
    paint(x,y,.3,[(0,.189),(.26,.191),(.321,.108),(2.336,.101),(2.462,.171),(2.577,.17)],[[24],[27],[25,24],[27],[20]],8)


def entry():
    deck()
    for s in (-1,1):
        column(1.234*s,0)
    box(0,0,2.982,3,.389,.236,20)
    for j in range(7):
        x=(j-3)*.394
        box(x,-.173,2.858,.369,.142,.378,29 if j%2 else 28)
        rod((x,-.194,2.855),(x,-.263,2.855),.087,27,4)


def curtain():
    deck()
    for s in (-1,1):
        column(1.247*s,1.256)
    rod((-1.423,1.253,2.813),(1.423,1.253,2.813),.08,27,8)
    for j in range(11):
        x=(j-5)*.203
        y=1.24-.061*(j%2)
        box(x,y,1.662,.21,.143,2.307,28+j%2)
        box(x,y-.069,.658,.198,.04,.088,27)
    for z,l in [(1.316,.218),(1.507,.551),(1.698,.876),(1.889,.551),(2.08,.218)]:
        box(0,1.087,z,l,.183,.155,27)


def choir():
    deck()
    for j in range(3):
        y=.261+j*.483
        h=.204*(j+1)
        box(0,y,.3+h/2,2.995,.483,h,20)
        box(0,y,.312+h,2.995,.483,.024,22)
        box(0,y-.244,.244+h,2.997,.042,.047,27)


def pennant():
    deck()
    for s in (-1,1):
        x=s*1.123
        column(x,1.061)
        rod((x-.353,1.061,2.576),(x+.353,1.061,2.576),.043,27,7)
        box(x,.947,1.809,.594,.208,1.577,24)
        for i in range(3):
            box(x,.927,.941-i*.102,.513-i*.127,.131,.112,25)
        for i in range(3):
            box(x+.157*(i-1),.82,1.827,.097,.074,.302 if i!=1 else .613,27)


def rail():
    deck()
    for x in (-1.31,0,1.31):
        pot(x,1.278,.3,[(0,.128),(.904,.114),(1.11,.089)],20,8)
        pot(x,1.278,1.403,[(0,.042),(.117,.125),(.247,.039)],27,8)
    for z in (.447,1.226):
        box(0,1.278,z,3,.197,.136,21)
    for j in range(10):
        x=(j-4.5)*.262
        paint(x,1.278,.48,[(0,.083),(.289,.039),(.366,.093),(.443,.039),(.703,.081)],[[24],[27],[27],[25]],6)


def rug():
    deck()
    box(0,0,.306,2.886,2.596,.012,24)
    for s in (-1,1):
        box(1.286*s,0,.315,.081,2.372,.006,27)
        box(0,1.102*s,.315,2.486,.076,.006,27)
    for i in range(7):
        a=i*pi*2/7
        pot(.564*cos(a),.564*sin(a),.311,[(0,.216),(.01,.216)],25,5)
    pot(0,0,.311,[(0,.431),(.016,.431)],28,8)
    pot(0,0,.326,[(0,.281),(.007,.281)],27,4)


items={
    curtain:("Diamond backdrop","drape curtain",None,(-3,2.463,0,0)),
    entry:("Valance entrance","open portal",None,(0,2.463,0,0)),
    choir:("Choir risers","tiered stage",None,(3,2.463,0,0)),
    pennant:("Twin standards","flag banner",None,(-3,-2.463,0,0)),
    rug:("Sunburst carpet","solo medallion",None,(0,-2.463,0,0)),
    rail:("Gallery balusters","back rail",None,(3,-2.463,0,0)),
}
base=proxy(0,.15,0,3,.3,3)
proxies={
    "entry":[base,proxy(0,2.886,0,2.085,.432,.481)]+[proxy(1.234*s,1.592,0,.382,2.584,.382) for s in (-1,1)],
    "curtain":[base,proxy(0,1.592,-1.222,2.843,2.584,.47)],
    "choir":[base]+[proxy(0,.312+.102*(j+1),-.261-j*.483,3,.024+.204*(j+1),.483) for j in range(3)],
    "pennant":[base]+[proxy(1.123*s,1.592,-1.061,.614,2.584,.452) for s in (-1,1)],
    "rail":[base,proxy(0,.816,-1.278,3,1.032,.243)],
    "rug":[base],
}
route=[(-5.392,0),(5.392,0)]
