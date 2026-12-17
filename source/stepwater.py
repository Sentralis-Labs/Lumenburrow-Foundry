"""Stepwater. Hillside foundations for Paddygold."""
title="Stepwater   /   Mountain paddies"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("47303b 724337 996443 c28346 e8bb54 fce68a 48583e 708539 a1b94f bfd266 44878b 84cbbb 445053 65706a 959479".split())
category="structure"
theme=["rural","mountain"]


def bank():
    box(0,.117,.434,3,1.766,.868,17)
    for j in range(4):
        n=5+j%2
        pitch=3/n
        for k in range(n):
            box((k-(n-1)/2)*pitch,-.82,.107+j*.213,pitch-.011,.34,.214,28+(k+j)%3)
    box(0,0,.872,3,2,.056,23)
    for j in range(7):
        box((j-3)*.413,-.987,.801,.187,.026,.076,24 if j%2 else 22)


def shoulder():
    for j in range(4):
        r=.18*j
        ring=[(-1.5,-1),(.426-r,-1),(1.5,.111+r),(1.5,1),(-1.5,1)]
        loft([[(x,y,z) for x,y in ring] for z in [j*.213,(j+1)*.213]],28+j%3)
    loft([[(x,y,z) for x,y in ring] for z in [.852,.9]],24)
    for j in range(3):
        x=.287+.401*j
        pot(x,-.481+j*.418,.185,[(0,.202),(.157,.258),(.224,.176)],22+j%2,6)


def ascent():
    for j in range(5):
        box(0,-.8+j*.4,(j+1)*.09,1.397,.4,.18*(j+1),29+j%2)
        for s in [-1,1]:
            box(s*.641,-.814+j*.4,.174+j*.18,.112,.306,.026,23)
    for s in [-1,1]:
        box(-.613,s*.818,.868+.354*s,.085,.082,1.016,18)
    rod((-.613,-.864,.987),(-.613,.863,1.739),.067,19,6)


def cascade():
    for s in [-1,1]:
        for j in range(4):
            box(s*.339,-.173+j*.086,.119+j*.231,.211,.211,.238,29+j%2)
    loft([[(x,y,z) for x,y in [(-.275,y-.074),(.275,y-.074),(.275,y+.074),(-.275,y+.074)]] for y,z in [(-.29,0),(-.223,.115),(.044,.864),(.118,.937)]],26)
    box(0,.235,.923,.547,.26,.046,26)
    for j in range(6):
        x=.17*sin(j*2)
        pot(x,-.348+.107*cos(j*2),.006*j,[(0,.118),(.074,.167),(.126+.003*j,.093)],27,6)


def gate():
    for s in [-1,1]:
        box(s*.399,0,.734,.149,.318,1.468,17)
        box(s*.414,0,.111,.307,.444,.222,29)
        box(s*.399,0,1.458,.211,.367,.146,19)
    box(0,0,1.287,1.076,.237,.168,18)
    for j in range(4):
        box(0,0,.379+.145*j,.702,.123,.136,18+j%2)
    box(0,0,1.119,.096,.097,.788,28)
    for i in range(4):
        x,y=cos(i*pi/4),sin(i*pi/4)
        rod((-.288*x,-.288*y,1.591),(.288*x,.288*y,1.591),.039,20)
    pot(0,0,1.471,[(0,.074),(.183,.073)],17,8)


def bundle():
    for i in range(3):
        x,y=.161*cos(i*2.094),.161*sin(i*2.094)
        pot(x,y,0,[(0,.104),(.131,.129),(.198,.071)],16,6)
        for j in range(7):
            a=j*2.4
            rod((x+.026*cos(a),y+.026*sin(a),.136),(x+.159*cos(a),y+.159*sin(a),.538+j*.039),.036,23+j%3)
        pot(x,y,.264,[(0,.099),(.064,.114)],20,6)
    pot(0,0,.175,[(0,.264),(.064,.274)],19,10)


items={
    bank:("Stone riser","retaining foundation",(3,.9,2),[(x,y,z,0) for x in [-3,0] for y,z in [(0,0),(2,0),(2,.9)]]),
    shoulder:("Splayed return","terrace corner",None,[(3,0,0,0),(3,2,0,0),(3,2,.9,0)]),
    ascent:("Bank stairs","stone flight",None,(.537,-2,0,0)),
    cascade:("Stone chute","water drop",None,(-2.773,.681,.9,0)),
    gate:("Irrigation screw","sluice crank",(.996,1.314,.293),(-2.773,1.246,1.8,0)),
    bundle:("Transplant sheaf","mud roots",None,[(x,-.144,.9,0) for x in [-1.694,-.96,-.226]]),
}
proxies={"ascent":[proxy(0,(j+1)*.09,.8-j*.4,1.397,.18*(j+1),.4) for j in range(5)],
         "shoulder":[proxy(-.711,.45,0,1.511,.9,2)]}
route=[(-4.2,3.648),(3,3.648)]
