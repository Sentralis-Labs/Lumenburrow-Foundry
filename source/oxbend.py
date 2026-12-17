"""Oxbend. Lowland willow margins."""
title="Oxbend   /   Still water"
from source.mesh import pot,rod,loft,palette
from math import cos,sin,pi
palette.extend("352435 543636 785041 96684e d19b65 24483b 396344 699747 9db751 c7d275 eff4cc".split())
category="vegetation"
theme=["nature","wetland"]


def willow():
    pot(0,0,0,[(0,.466),(.515,.26),(2.27,.195)],17,7)
    pot(0,0,2.06,[(0,1.09),(.618,1.268),(1.214,.781)],22,8)
    for j in range(10):
        a=2*pi*j/10
        h=.53+.293*(j%5)
        loft([[(r*cos(a+b),r*sin(a+b),z) for r,b in [(u-.15,-w),(u,-w),(u,w),(u-.15,w)]]
              for u,w,z in [(1.549,.026,h),(1.563,.213,2.354),(1.046,.269,2.943)]],23+j%3)


def pollard():
    pot(0,0,0,[(0,.511),(.609,.301),(1.153,.472),(1.319,.392)],18,8)
    pot(0,0,1.316,[(0,.337),(.013,.336)],20,8)
    for j in range(8):
        a=j*pi/4
        p=(.664*cos(a),.664*sin(a),1.636+.282*(j%3))
        rod((.31*cos(a),.31*sin(a),1.221),p,.059,17)
        pot(*p,[(0,.114),(.376,.027)],23+j%3,4)


def roots():
    pot(0,0,0,[(0,.702),(.218,.534)],17,7)
    for j in range(9):
        a=j*2*pi/9
        p=(.636*cos(a),.636*sin(a),.197+.111*(j%3))
        rod((0,0,.14),p,.105,18+j%2)
        rod(p,(1.057*cos(a+.184),1.057*sin(a+.184),.096),.087,18+j%2)
    pot(0,0,.193,[(0,.471),(.158,.248)],22,7)


def snag():
    h=.36*cos(pi/8)
    rod((-1.214,0,h),(1.214,0,h),.36,17,8)
    for s in [-1,1]:
        rod((1.21*s,0,h),(1.229*s,0,h),.293,20,8)
    rod((-.403,0,h),(-.755,.146,1.145),.147,18,5)
    rod((-.625,.092,.967),(-.348,.251,1.195),.069,18)
    for j in range(4):
        pot(j*.286-.016,0,.605,[(0,.201),(.159,.108)],22+j%2,6)


def crowfoot():
    for x,y,h in [(-.26,.087,.186),(.132,-.161,.224),(.301,.222,.142)]:
        pot(x,y,0,[(0,.226),(.058,.261)],22,5)
        rod((x,y,.039),(x,y,h),.023,23)
        for j in range(5):
            a=j*2*pi/5
            pot(x+.087*cos(a),y+.087*sin(a),h-.022,[(0,.044),(.046,.081)],26,4)
        pot(x,y,h,[(0,.074),(.044,.048)],15,4)


def hollow():
    for j in range(7):
        a=j*pi/4-pi/4
        h=.773+.223*(j%3)
        x,y=.548*cos(a),.548*sin(a)
        pot(x,y,0,[(0,.302),(h,.207)],17+j%3,5)
        pot(x,y,h-.027,[(0,.181),(.059,.142)],22+j%2,5)
    pot(0,0,0,[(0,.492),(.079,.421)],16,7)


items={
    willow:("Curtain willow","long hanging leaves",(.551,2.087,.551),(-3.155,2.317,0,0)),
    pollard:("Pollard crown","willow shoots",(.681,1.326,.681),(.46,2.1,0,0)),
    hollow:("Hollow bole","shaded cavity",None,(3.04,2.1,0,0)),
    roots:("Root fan","radial roots",None,(-3.1,-1.96,0,0)),
    snag:("Moss log","stranded branch",(2.425,.653,.614),(.24,-1.941,0,0)),
    crowfoot:("Water crowfoot","white flowers",None,(3.06,-1.96,0,0)),
}
route=[(-4,0),(4,0)]
