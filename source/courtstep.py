"""Neighboring garden apartments on a five-riser court."""
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("302730 513328 7d5037 a87046 d9a36a e1b578 f8e1b2 fbf0cf 153331 275145 4e765d 86a766 8f3b30 b55a34 d27b37 eea849".split())
sides = (-1,1)
theme = ["medieval","garden","townhouse"]

title = "Garden Apartment Entries and Split Level Courts"


def mosaics():
    box(0,0,.056,3,3,.112,18)
    for i in range(7):
        for j in range(7):
            x,y = (i-3)*.428,(j-3)*.428
            c = 29 if max(abs(i-3),abs(j-3))==3 else 21+(i+j)%2
            box(x,y,.126,.42,.42,.048,c)
    for x in (-1.471,1.471):
        box(x,0,.078,.058,3,.074,25)


def undercroft():
    box(0,.035,.382,3,2.93,.764,22)
    for i in range(8):
        x = (i-3.5)*.364
        box(x,-1.427,.421,.319,.112,.47,18)
        for j in range(3):
            box(x,-1.474,.301+j*.117,.294,.051,.057,25)
    for z in (.086,.801):
        box(0,0,z,3,3,.172,17)
    for i in range(12):
        box(0,(i-5.5)*.25,.843,3,.244,.114,19+i%2)


def passage():
    for s in sides:
        x = s*1.143
        box(x,0,1.116,.714,.32,2.232,22)
        box(s*.784,-.148,1.084,.122,.175,2.168,25)
        box(x,-.128,.189,.714,.146,.378,18)
        for z in (.917,1.449):
            rod((x,-.132,z),(x,-.236,z),.164,26,8)
            rod((x,-.221,z),(x,-.267,z),.083,31,6)
    box(0,0,2.44,3,.32,.48,22)
    box(0,-.143,2.215,1.981,.221,.137,25)
    for i in range(9):
        box((i-4)*.212,-.178,2.448,.171,.157,.189,24+i%3)
    box(0,0,2.688,3,.42,.124,17)


def landing():
    box(-1.2,0,.075,.6,3,.15,20)
    for i in range(5):
        x = -.72+i*.36
        h = .3+i*.15
        box(x,0,(h-.065)/2,.36,3,h-.065,18+i%2)
        box(x,0,h-.035,.36,2.994,.07,29+i%2)
        for s in sides:
            box(x,s*1.176,h-.028,.168,.233,.04,20)
    box(1.2,0,.45,.6,3,.9,20)
    for y in (-1.27,1.27):
        for i in (0,2,4):
            box(-.72+i*.36,y,.683+i*.15,.131,.132,.822,25)
        rod((-.916,y,1.009),(.891,y,1.762),.093,17)


def oriel():
    box(0,0,1.328,3,.24,2.656,22)
    box(0,0,2.677,3,.286,.146,17)
    for i in range(3):
        y = -.285 if i==1 else -.192
        x = (i-1)*.649
        box(x,y,1.481,.662,.429,1.254,24)
        for s in sides:
            box(x+s*.143,y-.205,1.497,.234,.084,1.092,26)
        for z in (1.298,1.751):
            box(x,y-.231,z,.574,.091,.052,25)
    for z in (.831,2.118):
        box(0,-.272,z,2.212,.659,.124,18)
    for x in (-.781,.781):
        rod((x,-.085,.427),(x,-.497,.817),.113,17)
    for i in range(9):
        x = (i-4)*.26
        loft([[(u,y,z) for y,z in [(-.659,2.103),(-.061,2.381),(-.061,2.485),(-.659,2.207)]]
              for u in (x-.129,x+.129)],28+i%3)


def canopy():
    for x in (-1.281,1.281):
        box(x,0,.142,.216,.259,.284,17)
        box(x,0,1.25,.152,.171,2.446,25)
        rod((x,0,1.953),(x*.591,0,2.468),.085,18)
        rod((x,0,1.949),(x,.761,2.473),.094,18)
    box(0,0,2.408,3,.173,.158,17)
    for x in (-1.281,0,1.281):
        box(x,.571,2.501,.166,1.421,.129,18)
    for y in (.12,1.104):
        box(0,y,2.543,2.884,.087,.091,17)
    for i in range(10):
        box((i-4.5)*.294,.552,2.598,.185,1.517,.091,25+i%2)


def numbers():
    box(0,0,.113,.426,.438,.226,18)
    box(0,0,.734,.128,.148,1.181,25)
    box(0,0,1.361,.754,.177,.463,17)
    for i in range(3):
        x = (i-1)*.208
        for s in sides:
            rod((x,-.117,1.264),(x+s*.053,-.117,1.478),.041,21)
    box(0,0,1.623,.759,.241,.095,29)


def seats():
    for x in (-.581,.581):
        box(x,0,.213,.145,.428,.426,25)
        box(x,.148,.539,.101,.123,.937,24)
    for i in range(4):
        box(0,(i-1.5)*.128,.442,1.591,.117,.079,18+i%2)
    for x in (-.578,.578):
        box(x,.158,.686,.069,.1,.578,24)
        rod((x,.157,.852),(x,-.199,.584),.063,25)
    box(0,.143,.908,1.383,.133,.184,18)
    for i in range(6):
        box((i-2.5)*.189,.078,.908,.092,.047,.09,21)


items = {
    mosaics: ("Garden tile threshold","floor border",(3,.15,3),(-3,0,0,0)),
    undercroft: ("High vented plinth","raised floor",(3,.9,3),(3,0,0,0)),
    passage: ("Pair of flower jambs","door entry",None,(-3,1.116,.15,0)),
    landing: ("Double landing court flight","five risers",None,(0,0,0,0)),
    oriel: ("Canted garden window","projecting bay",None,(3,1.113,.9,0)),
    canopy: ("Lower arrival pergola","slatted canopy",None,(-3,-.714,.15,0)),
    numbers: ("Apartment tally marker","number board",(.439,1.606,.316),(-4.119,-1.191,.15,0)),
    seats: ("Neighbor rail seat","rest bench",(1.452,.621,.483),(3,-1.03,.9,0)),
}
proxies = {
    "passage": [proxy(s*1.116,1.07,0,.76,2.14,.361) for s in sides]+[proxy(0,2.445,0,3,.61,.371)],
    "landing": [proxy(-1.2,.075,0,.6,.15,3),proxy(1.2,.45,0,.6,.9,3)]+
               [proxy(-.72+i*.36,.15+i*.075,0,.36,.3+i*.15,3) for i in range(5)]+
               [proxy(0,1.171,s*1.27,1.763,.957,.118) for s in sides],
    "oriel": [proxy(0,1.375,0,3,2.75,.234),proxy(0,1.535,.369,2.12,1.476,.467)],
    "canopy": [proxy(s*1.281,1.191,0,.164,2.38,.17) for s in sides]+[proxy(0,2.517,-.552,2.934,.197,1.517)],
}
route = [(-3,1.098),(-3,-1.356)]
route_height = 1.06
