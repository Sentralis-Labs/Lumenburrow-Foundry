"""Seasonal Dune Hollows and Salt Pans. Three metre square tiles."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("483031 7d4233 a75136 c67a4d c5996d deb586 ebc89a f6dcb6 fcede2 363e4b 606574 8e9597 345967 59828a 89b2ad b6cec1".split())
theme = ["coast","sand","dunes"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Seasonal Dune Hollows and Salt Pans"


def pan():
    box(0,0,.079,3,3,.158,19)
    box(0,0,.171,2.999,2.999,.038,29)


def spit():
    pan()
    loft([[(x,y,z) for y,z in [(-.714,.171),(.714,.171),(.503,.3),(-.503,.3)]]
          for x in (-1.5,1.5)],22)


def salt(x,y,w,d,h):
    rings([(x,y,.168,w,d),(x,y,h-.028,w*.879,d*.896)],23)
    rings([(x,y,h-.047,w*.884,d*.91),(x,y,h,w*.763,d*.784)],24)


def ledges():
    spit()
    for s in (-1,1):
        for i in range(6):
            x = (i-2.5)*.466
            h = .297+.058*cos(i*2)
            salt(x,s*.898,.313,.346,h)
            salt(x+.031,s*1.293,.215,.172,h+.098)


def windrows():
    spit()
    for i in range(8):
        x = (i-3.5)*.358
        for s in (-1,1):
            rod((x-.126,s*.582,.228),(x+.126,s*1.389,.174),.059,17,5)
            pot(x,s*.988,.169,[(0,.133),(.179,.071)],21,5)


def pocket():
    spit()
    for s in (-1,1):
        rings([(0,s*.938,.16,1.314,.431),(0,s*.938,.212,1.101,.333)],28,9)
        for i in range(9):
            x = (i-4)*.311
            salt(x,s*(1.306-.02*(i-4)**2),.218,.191,.361+.069*sin(i))


def brine():
    spit()
    for x in (-.877,.125,.899):
        for s in (-1,1):
            for i in range(5):
                a = tau*i/5
                pot(x+.157*cos(a),s*.946+.212*sin(a),.166,
                    [(0,.143),(.163,.099),(.302+.107*sin(a),.041)],23+i%2,5)


def crust():
    pan()
    for i in range(6):
        for j in range(5):
            x,y = (i-2.5)*.467,(j-2)*.535+.042*(-1)**i
            salt(x,y,.253,.288,.264+.057*sin(2*i+j)**2)


def spring():
    pan()
    for i in range(14):
        a = tau*i/14
        salt(1.16*cos(a),1.01*sin(a),.322,.367,.297+.159*sin(3*a)**2)
    for i in range(3):
        w = .922-i*.258
        rings([(0,0,.172,w,.78*w),(0,0,.199+.006*i,w*.914,.698*w)],30-i,10)


def breach():
    pan()
    for i in range(7):
        y = (i-3)*.388
        x = .347*sin(y*3)
        for s in (-1,1):
            w = .678-s*x/2
            salt(x+s*w,y,w,.29,.381+.067*cos(y*3))
            rod((x+s*.151,y,.288),(x+s*.317,y,.428),.042,18,4)


def outwash():
    pan()
    for i in range(12):
        a = i*tau/18+.718
        r = .496+.042*i
        salt(r*cos(a),r*sin(a),.282,.21,.398+.089*cos(a*3))
    for i in range(9):
        x = .442+.476*sin(i)
        y = i*.127-.689
        pot(x,y,.176,[(0,.131),(.105,.089)],26+i%2,7)


items = {
    ledges: ("Salt stair fringe","shelf crust",None,(-4.5,0,0,0)),
    windrows: ("Rust strand lines","wrack lines",None,(-1.5,0,0,0)),
    pocket: ("Two briny pockets","brackish ponds",None,(1.5,0,0,0)),
    brine: ("Brine crystal heads","crystal field",None,(4.5,0,0,0)),
    crust: ("Dry salt polygons","cracked salt",(3,0.19,3),(-4.5,3,0,0)),
    spring: ("Blue slack spring","mineral pool",(3,0.19,3),(-1.5,3,0,0)),
    breach: ("Sinuous breach","breach channel",(3,0.19,3),(1.5,3,0,0)),
    outwash: ("Outwash curl","sediment drift",(3,0.19,3),(4.5,3,0,0)),
}
proxies = {fn.__name__: [proxy(0,0.15,0,3,0.3,.96)]+
           [proxy(0,0.095,s*.99,3,0.19,1.02) for s in (-1,1)] for fn in list(items)[:4]}
route = [(-5.629,0),(5.629,0)]
route_height = 1.210
