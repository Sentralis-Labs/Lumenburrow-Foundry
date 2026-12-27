from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("191d2d 34323b 5a4947 886146 b68c5f ddb583 f6e3bc fff8e6 9aabba 728496 973e33 e37832".split())
theme = ["coast","dunes","wildlife"]
category = "animal"


from math import cos, sin, tau


title = "Shorebird Tracks and Feeding Signs"


def beach():
    pot(0,0,0,[(0,.49),(.051,.431)],21,10)


def printmark(x,y,k):
    for s in (-1,0,1):
        rod((x,y,.052),(x+s*k*.71,y+k*(1.06-.343*abs(s)),.052),k*.143,19,4)
    pot(x,y,.049,[(0,k*.189),(.009,k*.189)],19,6)


def trail():
    beach()
    for i in range(4):
        printmark(.043*(-1)**i,-.281+i*.151,.084)


def probe():
    beach()
    for i in range(12):
        x,y=.251*cos(i*2.39),.251*sin(i*2.39)
        pot(x,y,.049,[(0,.029),(.016,.018)],18,7)
    printmark(-.062,-.094,.097)
    printmark(.093,-.061,.097)


def flutter():
    beach()
    for s in (-1,1):
        for i in range(6):
            rod((s*(.119+i*.02),.043,.052),(s*(.181+.046*i),-.246+.053*i,.052),.023,20,5)
        printmark(s*.058,.071,.083)


def shell(x,y,r):
    pot(x,y,.041,[(0,r),(.052,r*.831),(.084,r*.219)],23,7)
    for i in range(5):
        a=tau*i/5
        rod((x,y,.12),(x+r*.94*cos(a),y+r*.94*sin(a),.071),.011,22,4)


def midden():
    beach()
    for i in range(6):
        shell(.187*cos(i*tau/6),.187*sin(i*tau/6),.084)
    shell(0,0,.112)


def crab():
    beach()
    pot(0,0,.048,[(0,.154),(.041,.15),(.096,.076)],26,8)
    for s in (-1,1):
        for i in range(3):
            y=(i-1)*.087
            rod((s*.091,y,.088),(s*.239,y*.73,.058),.019,27,5)
        rod((s*.123,.091,.078),(s*.23,.213,.087),.032,26,6)
        rod((s*.217,.201,.088),(s*.188,.293,.116),.023,27,5)


def plume():
    beach()
    rod((-.244,-.206,.052),(.254,.232,.136),.016,23,5)
    for i in range(8):
        x,y=-.17+i*.051,-.141+i*.045
        for s in (-1,1):
            b=.047+.031*min(i,7-i)
            rod((x,y,.066+i*.009),(x+.073+b*s,y+.067-b*s,.097+i*.01),.026,24+i%2,4)


def fish():
    beach()
    rod((-.316,0,.067),(.296,0,.067),.023,22,6)
    for i in range(6):
        x=(i-2.5)*.079
        for s in (-1,1):
            rod((x,0,.071),(x-.082,s*(.081+.013*i),.056),.014,23)
    pot(.278,0,.047,[(0,.108),(.081,.064)],25,6)
    for s in (-1,1):
        rod((-.261,0,.064),(-.357,s*.093,.071),.031,24,4)


def burrow():
    beach()
    pot(-.064,.051,.043,[(0,.225),(.079,.141)],20,10)
    pot(-.064,.051,.114,[(0,.093),(.015,.093)],17,10)
    for i in range(13):
        a=tau*i/13
        r=.24+.061*(i%3)
        pot(r*cos(a),r*sin(a),.041,[(0,.043),(.061,.021)],19+i%2,6)



items = {
    trail: ("Wader footprint trail","tracks",None,(-3,1.2,0,0)),
    probe: ("Bill probe circle","feeding",None,(-1,1.2,0,0)),
    flutter: ("Wing sweep marks","landing",None,(1,1.2,0,0)),
    midden: ("Discarded shells","midden",None,(3,1.2,0,0)),
    crab: ("Crab shell remains","forage",None,(-3,-1.2,0,0)),
    plume: ("Molted flight feather","feather",None,(-1,-1.2,0,0)),
    fish: ("Shore fish skeleton","feeding",None,(1,-1.2,0,0)),
    burrow: ("Sand burrow spoil","burrow",None,(3,-1.2,0,0)),
}
route = [(-5.442,0),(5.442,0)]
