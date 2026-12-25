"""Autumn Maple Sugar Bush. Fall color and regenerating forest floor."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("3e2530 5d3130 864537 b86738 c17b49 e3a65d ffdb8b fcf0c7 7f2336 b5302a e45724 f69326 ffc944 29413b 526746 95a544".split())
theme=["autumn","woodland","farm"]
title="Autumn Maple Sugar Bush"
category="vegetation"


def crown(x,y,z,r,c):
    pot(x,y,z-r*.473,[(0,.305*r),(.452*r,r),(1.096*r,.694*r),(1.367*r,.232*r)],c,6)


def fork():
    pot(0,0,0,[(0,.483),(.541,.317),(2.58,.212)],17,8)
    for j in range(6):
        a=pi*j/3
        x,y=cos(a),sin(a)
        rod((0,0,.482),(.797*x,.797*y,.118),.113,18)
        h=3.184+.653*(j%2)
        rod((0,0,1.591),(.909*x,.909*y,h),.151,17,5)
        crown(1.012*x,1.012*y,h,.931+.138*(j%2),24+j%4)
    rod((.059,0,2.11),(.036,0,4.372),.167,18)
    crown(.05,0,4.201,1.074,26)
    crown(.076,0,4.991,.733,27)


def wind():
    pot(0,0,0,[(0,.184),(.469,.073)],18,6)
    rod((0,0,.257),(-.82,.136,2.247),.084,17,5)
    for i in range(5):
        x,z=-.26-.112*i,1+.246*i
        y=.394 if i%2 else -.377
        rod((x,.077,z),(x-.639,y,z+.292),.043,18)
        crown(x-.644,y,z+.294,.489,26+i%3)
    crown(-.914,.121,2.256,.526,27)


def log():
    r=.279
    rod((-1.187,0,r*cos(pi/10)),(1.187,0,r*cos(pi/10)),r,17,10)
    for s in (-1,1):
        rod((1.164*s,0,.265),(1.212*s,0,.265),.219,20,10)
        rod((1.203*s,0,.265),(1.221*s,0,.265),.104,19,8)
        for j in range(3):
            crown((.901-.347*j)*s,-.046,.463,.211,29+j%3)
    rod((-.359,0,.46),(-.481,-.106,1.092),.033,18)
    crown(-.464,-.108,.934,.229,27)
    crown(-.568,-.092,1.163,.244,26)


def seed():
    pot(0,0,0,[(0,.057),(.123,.039)],18,7)
    for s in (-1,1):
        rod((0,0,.089),(.187*s,0,.312),.031,20)
        pot(.191*s,0,.26,[(0,.03),(.091,.068),(.15,.049)],18,7)
        loft([[(s*x,y,z) for x,z in [(.165,.35),(.241,.321),(.581,.516),(.634,.661),(.532,.671)]] for y in (.021*s,-.021*s)],21)
        rod((.214*s,-.022,.355),(.569*s,-.022,.611),.014,19)


def shoots():
    pot(0,0,0,[(0,.443),(.172,.361),(.559,.311)],17,9)
    pot(0,0,.541,[(0,.256),(.033,.249)],20,9)
    pot(0,0,.571,[(0,.118),(.007,.109)],19,8)
    for j in range(5):
        a=j*2*pi/5
        x,y=.459*cos(a),.459*sin(a)
        z=.672+j*.151
        rod((x*.59,y*.59,.139),(x,y,z),.038,18)
        crown(x,y,z,.196+j*.012,27+j%2)


def brush():
    pot(0,0,0,[(0,.241),(.113,.128)],29,6)
    for i in range(7):
        a=2.4*i
        x,y=.457*cos(a),.457*sin(a)
        z=.413+.098*(i%3)
        rod((0,0,.057),(x,y,z),.023,30)
        for r in (.68,1):
            pot(x*r,y*r,z*r-.039,[(0,.046),(.11,.194),(.158,.067)],28+i%4,5)


items={
    fork:("Forked maple","red crown",(.571,2.884,.571),(-3.728,2.849,0,0)),
    wind:("Leaning sapling","swept branches",(.324,1.386,.333),(1.641,2.267,0,0)),
    log:("Nurse log","moss seedling",(2.414,.526,.552),(3.54,-1.791,0,0)),
    seed:("Winged seeds","paired samara",None,(-1.495,-1.926,0,0)),
    shoots:("Coppice stump","young shoots",(.752,.573,.768),(-3.769,-2.078,0,0)),
    brush:("Autumn understory","leaf whorls",None,(.819,-1.664,0,0)),
}
route=[(-5.961,0),(5.811,0)]
