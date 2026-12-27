"""Sphagnum Pools and Wet Hollows. Three metre square tiles."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("271d25 432827 693d2f 885036 94683a b68a4c d2a75c f5d581 344325 536336 8a954f cfcc7a 21474b 306561 51948a 87c6ac".split())
theme = ["peat","bog","wetland"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Sphagnum Pools and Wet Hollows"

def water():
    box(0,0,.086,3,3,.172,17)
    box(0,0,.202,2.999,2.999,.076,29)


def hummock(x,y,w,d,h,c):
    rings([(x,y,.218,w,d),(x,y,h-.046,w*.93,d*.91),(x,y,h,w*.673,d*.71)],c,8)


def path():
    water()
    box(0,0,.264,3,1,.094,18)
    box(0,0,.321,3,.983,.078,25)


def eye():
    path()
    for i in range(9):
        a = i*tau/9
        hummock(.963*cos(a),-.993+.309*sin(a),.355,.171,.372+i%3*.044,25+i%3)
    hummock(0,-.941,.698,.177,.258,28)
    for x in (-.725,0,.728):
        hummock(x,.851,.546,.317,.398,26)


def fingers():
    path()
    for i in range(7):
        x = (i-3)*.422
        s = (-1)**i
        hummock(x,s*.977,.187,.452,.383+i%3*.062,24+i%3)
        hummock(x,s*1.254,.153,.182,.533,27 if i%2 else 26)


def chain():
    path()
    for s in (-1,1):
        for i in range(3):
            x = i-.963
            hummock(x,s*.979,.433,.391,.257,28)
            for a in (0,1.6,3.14,4.72):
                hummock(x+.337*cos(a),s*.979+.327*sin(a),.104,.145,.327+i*.042,26+i%2)


def divide():
    path()
    for s in (-1,1):
        hummock(s*.636,s*.987,.807,.479,.411,24)
        for i in range(5):
            hummock(s*(.196+i*.25),s*(1.209-i*.099),.16,.247,.514+i*.046,25+i%3)


def kettle():
    water()
    hummock(0,0,.957,.781,.255,28)
    for i in range(15):
        a = i*tau/15
        hummock(1.079*cos(a),.936*sin(a),.367,.414,.461+.116*cos(3*a),25+i%3)
    for i in range(5):
        hummock(.113*i,.092*i,.169,.061,.268+i*.002,30)


def ridge():
    water()
    for i in range(5):
        for j in range(3):
            x = (i-2)*.561
            y = (j-1)*.857+.223*sin(2*i)
            hummock(x,y,.37,.321,.396+.124*j+.094*sin(i*2),24+(i+j)%4)


def crescent():
    water()
    for i in range(13):
        a = .803+i*.391
        r = .199+.208*sin(i*.255)
        hummock(.196+1.043*cos(a),sin(a),r+.026,r,.326+r*.656,24+i%4)
    for i in range(4):
        hummock(.537+i*.183,0,.213,.313-i*.056,.266+i*.011,30)


def sponge():
    water()
    for i in range(6):
        for j in range(5):
            if (2*i+j)%7 in (0,2):
                continue
            x,y = (i-2.5)*.478,(j-2)*.576
            hummock(x,y,.292,.315,.326+.143*sin(i*2+j)**2,25+(i+2*j)%3)
            for s in (-1,1):
                rod((x,y,.251),(x+s*.127,y+.036,.639+.153*cos(i*j)),.034,22,4)


items = {
    eye: ("Eye pool crossing","path pool",None,(-4.5,0,0,0)),
    fingers: ("Sphagnum fingers","tongue verge",None,(-1.5,0,0,0)),
    chain: ("String of bog pits","chain hollow",None,(1.5,0,0,0)),
    divide: ("Peat divide path","watershed",None,(4.5,0,0,0)),
    kettle: ("Dark kettle hollow","moss ring",(3,0.24,3),(-4.5,3,0,0)),
    ridge: ("Fluted peat ridges","undulating ribs",(3,0.24,3),(-1.5,3,0,0)),
    crescent: ("Half moon bank","shore crescent",(3,0.24,3),(1.5,3,0,0)),
    sponge: ("Wet sponge pockets","spore moss",(3,0.24,3),(4.5,3,0,0)),
}
proxies = {fn.__name__: [proxy(0,0.18,0,3,0.36,.96)]+
           [proxy(0,0.12,s*.99,3,0.24,1.02) for s in (-1,1)] for fn in list(items)[:4]}
route = [(-5.629,0),(5.629,0)]
route_height = 1.270
