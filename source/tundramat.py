"""Tundramat. Arctic ground cover."""
title="Tundramat   /   Dwarf flora"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("242437 473847 805546 b27857 eeb254 ffeece f4f6ef 9cb6c0 667b8e 376155 83a55b c63849".split())
category="vegetation"
theme=["nature","arctic"]


def willow():
    pot(0,0,0,[(0,.217),(.113,.164)],18,6)
    for i in range(5):
        y=(i-2)*.184
        x=.69+.193*sin(i*4)
        h=.273+.121*sin(i*2.5)
        rod((0,0,.084),(x,y,h),.044,18)
        rod((x,y,h),(x+.27,y,h+.115),.026,19)
        pot(x+.073,y,h-.044,[(0,.122),(.11,.211),(.197,.061)],26 if i%2 else 25,5)


def berry():
    pot(0,0,0,[(0,.476),(.079,.382)],25,7)
    for i in range(6):
        x,y=.348*cos(i*1.047),.348*sin(i*1.047)
        pot(x,y,.044,[(0,.196),(.079,.231),(.135,.093)],26,5)
        pot(x,y,.153,[(0,.042),(.077,.065),(.102,.041)],27,4)


def cotton():
    pot(0,0,0,[(0,.194),(.087,.127)],25,6)
    for i in range(6):
        x,y=.252*cos(i*1.047),.252*sin(i*1.047)
        h=.488+.154*sin(i*2.3)
        rod((.24*x,.24*y,.058),(x,y,h),.014,26)
        pot(x,y,h-.026,[(0,.046),(.092,.084),(.163,.041)],22,5)


def bloom():
    pot(0,0,0,[(0,.265),(.083,.221),(.129,.17)],25,7)
    for j in range(2):
        x=(-1)**j*.113
        h=.227+j*.093
        rod((x,0,.087),(x,0,h),.018,26)
        for i in range(5):
            a=i*1.257+j
            rod((x,0,h),(x+.122*cos(a),.122*sin(a),h+.04),.059,27)
        pot(x,0,h-.013,[(0,.041),(.062,.038)],21,6)

def moss():
    pot(0,0,0,[(0,.426),(.079,.419)],25,6)
    for j in range(8):
        a=j*2.399
        r=.148+.036*j
        pot(r*cos(a),r*sin(a),.029,[(0,.152),(.115,.171),(.169+.049*cos(j),.087)],25+j%2,5)


def lichen():
    pot(0,0,0,[(0,.419),(.331,.507),(.491,.326),(.567,.232)],24,7)
    for j in range(6):
        a=j*1.047
        pot(.211*cos(a),.211*sin(a),.501,[(0,.096),(.083,.116),(.107,.074)],20 if j%3 else 26,5)


items={
    willow:("Wind willow","dwarf shrub",None,(.491,.184,0,0)),
    berry:("Bearberry mat","red fruit",None,(-1.437,-.709,0,0)),
    cotton:("Cotton grass","white tufts",None,(-.831,.556,0,0)),
    bloom:("Saxifrage","alpine flower",None,(.804,-.643,0,0)),
    moss:("Cushion moss","tundra patch",None,(1.709,-.719,0,0)),
    lichen:("Ochre lichen","frost rock",(.779,.485,.766),(-1.767,.495,0,0)),
}
route=[(0,1.681),(0,-1.719)]
