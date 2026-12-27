"""Floating Peat Mats and Quaking Bog. Three metre square tiles."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("271d25 432827 693d2f 885036 94683a b68a4c d2a75c f5d581 344325 536336 8a954f cfcc7a 21474b 306561 51948a 87c6ac".split())
theme = ["peat","bog","wetland"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Floating Peat Mats and Quaking Bog"

def water():
    box(0,0,.086,3,3,.172,17)
    box(0,0,.202,2.999,2.999,.076,29)


def hummock(x,y,w,d,h,c):
    rings([(x,y,.218,w,d),(x,y,h-.046,w*.93,d*.91),(x,y,h,w*.673,d*.71)],c,8)


def mattress(x,y,w,d,h):
    rings([(x,y,.224,w*.889,d*.844),(x,y,h-.063,w,d),(x,y,h,w*.926,d*.925)],18,7)
    rings([(x,y,h-.048,w*.968,d*.938),(x,y,h+.034,w*.862,d*.834)],26,7)
    for i in range(5):
        a = i*tau/5
        rod((x,y,h-.086),(x+w*1.065*cos(a),y+d*1.061*sin(a),.251),.024,21,5)


def strip():
    water()
    for i in range(6):
        x = (i-2.5)*.5
        box(x,0,.273,.5,1.124,.112,17)
        box(x,0,.331,.5,.992+.088*sin(i)**2,.058,24+i%3)


def tongue():
    strip()
    mattress(-.047,1.014,1.221,.418,.401)
    for i in range(4):
        mattress((i-1.5)*.659,-.794,.283,.286,.342+i%2*.076)


def stitches():
    strip()
    for s in (-1,1):
        for i in range(5):
            x = (i-2)*.562
            y = s*(.903+i%2*.224)
            mattress(x,y,.328,.342,.391+i*.027)
            rod((x-.124,y,.33),(x+.21,y-s*.412,.311),.048,21)


def parted():
    strip()
    for s in (-1,1):
        for j in (-1,1):
            mattress(s*.844,j*1.002,.597,.472,.316+.081*(s==j))
            for i in range(4):
                x = s*(.19+i*.196)
                rod((x,j*.41,.281),(x-.116,j*1.311,.268),.042,17)


def sink():
    strip()
    for s in (-1,1):
        for i in range(5):
            x = (i-2)*.579
            h = .288+abs(i-2)*.123
            hummock(x,s*.984,.323,.443,h,24+i%2)
            rings([(x,s*.984,h-.06,.271,.338),(x,s*.984,h+.064,.18,.246)],27,5)


def raft():
    water()
    mattress(0,0,1.297,1.112,.43)
    for i in range(7):
        a = i*tau/7
        hummock(.915*cos(a),.693*sin(a),.383,.312,.573+.064*sin(a*3),24+i%3)
    for i in range(4):
        x = (i-1.5)*.143
        rod((x,0,.421),(2*x,.113,.979-.08*i),.038,22)


def stringer():
    water()
    for i in range(6):
        x = (i-2.5)*.432
        mattress(x,.722*sin(x*2),.341,.409,.412+i*.021)
        rod((x,.69*sin(x*2),.379),(x,-.065,.265),.056,20,5)


def breakup():
    water()
    for i in range(4):
        a = i*tau/4+.176
        mattress(.871*cos(a),.88*sin(a),.548,.531,.447)
        for j in range(3):
            b = a+j*.267
            rod((.371*cos(b),.371*sin(b),.359),(.078*cos(b),.116*sin(b),.242),.036,21)


def spine():
    water()
    for i in range(5):
        y = (i-2)*.553
        mattress(0,y,.544,.31,.457)
        for s in (-1,1):
            x = s*(.631+.152*cos(i))
            hummock(x,y,.617,.217,.394+.113*sin(i+s),25+i%3)
    for x in (-.127,.154):
        rod((x,-1.305,.411),(x,1.342,.442),.063,18,5)


items = {
    tongue: ("Attached turf tongue","bank mat",None,(-4.5,0,0,0)),
    stitches: ("Stitched root margins","fibrous edges",None,(-1.5,0,0,0)),
    parted: ("Rafts with tear lines","dividing mats",None,(1.5,0,0,0)),
    sink: ("Submerged peat saddle","low hummocks",None,(4.5,0,0,0)),
    raft: ("Root bound raft","floating island",(3,0.24,3),(-4.5,3,0,0)),
    stringer: ("Trailing turf fragments","broken trail",(3,0.24,3),(-1.5,3,0,0)),
    breakup: ("Radial mat rupture","sink pool",(3,0.24,3),(1.5,3,0,0)),
    spine: ("Floating peat spine","wetland branches",(3,0.24,3),(4.5,3,0,0)),
}
proxies = {fn.__name__: [proxy(0,0.18,0,3,0.36,.96)]+
           [proxy(0,0.12,s*.99,3,0.24,1.02) for s in (-1,1)] for fn in list(items)[:4]}
route = [(-5.629,0),(5.629,0)]
route_height = 1.270
