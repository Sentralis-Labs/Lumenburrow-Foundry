from math import sin, cos, tau
from source.mesh import loft, rod, palette, pot

palette.extend("442629 65322a 87432e a65732 ce6a35 dd8b38 edb854 f4ce7b 3d492f 535935 747039 959444 536643 788457 9da670 c5bb73".split())
category = "vegetation"
theme = ["dry forest", "deciduous", "scrub"]


def bud(x,y,z,w,d,h,c,turn=0):
    # Four creases around an offset tip suggest a dry, folded leaf mass.
    loft([[(x+w*(s*cos(a*tau/4+turn)+shift),y+d*s*sin(a*tau/4+turn),z+h*k)
           for a in range(4)] for k,s,shift in ((-.43,.348,0),(0,1,0),(.57,.243,.31))],c)


def stem(a,b,r=.048,c=18):
    rod(a,b,r,c,3)

title = "Dry Deciduous Thickets"


def stool():
    pot(0,0,0,[(0,.241),(.226,.15)],17,6)
    for i in range(5):
        a=i*tau/5
        x,y=.622*cos(a),.477*sin(a)
        z=1.23+.287*(i%2)
        stem((0,0,.108),(x,y,z),.073)
        bud(x,y,z,.469,.293,.735,24+i%4,a)
        bud(x*.717,y*.717,z*.69,.283,.276,.453,21+i%2)


def tumble():
    pot(0,0,0,[(0,.172),(.173,.139)],16,5)
    for i in range(6):
        a=i*tau/6+.4
        x,y=.689*cos(a),.538*sin(a)
        stem((0,0,.108),(x,y,.327),.058,17)
        bud(x,y,.328,.445,.319,.419,25+i%3,a)
    bud(0,0,.352,.718,.537,.519,24)
    bud(.103,-.034,.607,.577,.416,.379,28)


def droop():
    pot(0,0,0,[(0,.13),(.718,.079)],16,5)
    for i in range(5):
        a=i*tau/5
        x,y=.628*cos(a),.41*sin(a)
        z=1.293+.163*(i%3)
        stem((0,0,.582),(x,y,z),.062)
        stem((x,y,z),(x*1.44,y*1.44,z-.521),.033)
        bud(x*1.429,y*1.429,z-.551,.177,.178,.809,20+i%3)
    bud(0,0,1.063,.614,.47,.588,26)


def comb():
    pot(0,0,0,[(0,.251),(.318,.167)],17,5)
    for i in range(-4,5):
        x=i*.251
        z=1.874-.057*i*i
        y=.241*sin(2*i)
        stem((0,0,.123),(x,y,z),.054)
        bud(x,y,z-.072,.247,.215,.612,21+i%3,.54)


def runner():
    pot(0,0,0,[(0,.154),(.157,.104)],16,4)
    stem((-1.234,0,.113),(1.237,0,.113),.108,17)
    for i in range(-3,4):
        x=i*.366
        y=.307*sin(i*2)
        z=.544+.143*(i%3)
        stem((x,0,.109),(x,y,z))
        bud(x,y,z,.323,.283,.671,28+i%3)
    bud(-.91,.037,.394,.309,.185,.416,21)
    bud(.469,-.138,.386,.354,.171,.411,20)


def hollow():
    pot(0,0,0,[(0,.387),(.552,.246)],17,6)
    for i in range(4):
        a=i*tau/4+.57
        x,y=.859*cos(a),.569*sin(a)
        z=1.058+.092*i
        stem((0,0,.312),(x,y,.73),.117,16)
        stem((x,y,.695),(x,y,z),.063)
        bud(x,y,z,.403,.337,.442,28+i%3)
        bud(x*.953,y*.953,z+.173,.249,.206,.486,20+i%2)


def gust():
    pot(-.461,0,0,[(0,.166),(.271,.109)],17,4)
    for i in range(4):
        x=i*.188-.567
        y=(i-1.5)*.231
        z=.761+.242*i
        stem((-.464,0,.182),(x,y,z),.083)
        stem((x,y,z),(x+1.038,y,z+.134),.051)
        bud(x+.311,y,z+.063,.536,.367,.498,24+i%3)
        bud(x+.897,y,z+.151,.493,.256,.273,27+i%3)


def spray():
    pot(0,0,0,[(0,.095),(.919,.069)],17,5)
    for i in range(6):
        a=i*2.429
        x,y=.536*cos(a),.49*sin(a)
        z=.802+i*.209
        stem((0,0,.426+i*.088),(x,y,z),.043)
        bud(x,y,z,.338,.366,.49,25+i%2)
        pot(x,y,z+.064,[(0,.081),(.391,.047)],21+i%3,3)


items = {
    stool: ("Five shoot coppice", "regrowth stool", (.329,.31,.295),(-4.5,1.8,0,0)),
    comb: ("Ochre comb shrub", "upright fan", (.319,.439,.261),(-1.5,1.8,0,0)),
    spray: ("Gold spike scrub", "terminal flowers", (.122,.848,.115),(1.5,1.8,0,0)),
    gust: ("Leaning wind hedge", "swept branches", None,(4.5,1.8,0,0)),
    tumble: ("Prostrate olive mound", "spreading low", None,(-4.5,-1.8,0,0)),
    runner: ("Root sucker row", "linked shoots", None,(-1.5,-1.8,0,0)),
    hollow: ("Open bowl thicket", "cupped habit", (.561,.466,.406),(1.5,-1.8,0,0)),
    droop: ("Pendant rust brush", "weeping tips", (.149,.643,.132),(4.5,-1.8,0,0)),
}
route = [(-5.91,0),(5.91,0)]
