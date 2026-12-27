"""Harbor Launch Ramps and Dock Approaches. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("172330 233443 3b4851 66727c 92a2a6 caced1 eadfc1 fef2d1 842c1a bb4822 f57728 ffb645 51423d 755842 966f51 b38c64".split())
theme = ["marine","dock","launch"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Harbor Launch Ramps and Dock Approaches"


def ramp(w,d,y,a,b,base,c):
    corners = [(-w/2,y-d/2,a),(w/2,y-d/2,b),(w/2,y+d/2,b),(-w/2,y+d/2,a)]
    loft([[(x,y,max(0,z-base)) for x,y,z in corners],corners],c)


def crest():
    box(0,0,.38,4,3,.76,19)
    for i in range(16):
        box((i-7.5)*.25,0,.78,.248,3,.04,28+i%3)
    for s in sides:
        box(0,1.36*s,.818,4,.197,.036,17)
        for i in range(6):
            box((i-2.5)*.69,1.36*s,.841,.301,.136,.01,26)


def slip():
    ramp(4,3,0,.8,.32,.8,20)
    for s in sides:
        ramp(4,.156,s*1.36,.892,.412,.128,16)
        ramp(4,.224,s*.939,.821,.341,.042,19)
        for i in range(10):
            x = i*.4-1.8
            box(x,s*.939,.579-.12*x,.061,.224,.038,18)


def toe():
    ramp(4,3,0,.32,.08,.32,18)
    for i in range(14):
        x = (i-6.5)*.28
        box(x,0,.195-.06*x,.152,2.83,.034,19+i%2)
    for s in sides:
        ramp(4,.156,s*1.36,.412,.172,.13,16)
        for i in range(5):
            box(1.77,s*(.41+i*.2),.131,.114,.111,.085,26)


def depth():
    box(0,0,.052,.419,.322,.104,17)
    box(0,0,.986,.181,.111,1.854,22)
    for i in range(17):
        box(-.021*(i%2),-.059,i*.1+.212,.169-.06*(i%2),.015,.035,24 if i%5 else 16)
    box(0,0,1.94,.228,.154,.058,26)


def pennant():
    pot(0,0,0,[(0,.22),(.11,.22),(.16,.066),(1.62,.043)],19,8)
    for s in sides:
        rod((0,0,1.5),(.475,0,1.5+s*.201),.034,26)
    rod((.454,0,1.69),(.454,0,1.31),.037,26)


def hose():
    box(0,0,.046,.612,.381,.092,18)
    for s in sides:
        box(.19*s,0,.316,.082,.108,.548,19)
    rod((0,-.151,.521),(0,.126,.521),.156,18,10)
    for i in range(4):
        rod((0,.122-i*.071,.521),(0,.061-i*.071,.521),.241,17 if i%2 else 16,12)
    rod((0,-.19,.521),(0,-.09,.521),.106,26,8)
    rod((.301,0,.102),(.179,0,.512),.041,16,6)


def channel():
    box(0,0,.055,.246,2.314,.11,17)
    for i in range(14):
        box(0,(i-6.5)*.167,.127,.246,.098,.034,20)


def kerbstop():
    box(0,0,.041,.882,.351,.082,18)
    for s in sides:
        rod((s*.342,0,.05),(s*.164,0,.34),.097,19)
    rod((-.446,0,.332),(.446,0,.332),.132,16,8)
    for s in sides:
        rod((s*.229,0,.332),(s*.382,0,.332),.14,26,8)


items = {
    crest: ("Planked ramp head","dock entrance",(4,.8,3),(-4,0,0,0)),
    slip: ("Grooved descent","launch incline",None,(0,0,0,0)),
    toe: ("Submerged tread apron","ramp end",None,(4,0,0,0)),
    depth: ("Water depth staff","gauge",(.419,1.969,.322),(3.165,1.721,0,0)),
    pennant: ("Hollow lead pennant","alignment marker",(.342,1.612,.31),(-5.391,1.023,.8,0)),
    hose: ("Slip rinse hose","wash reel",(.612,.762,.381),(-4.697,-1.026,.8,0)),
    channel: ("Runoff cover","drain",(.246,.144,2.314),(-2.338,0,.8,0)),
    kerbstop: ("Orange roller stop","wheel chock",(.882,.462,.351),(-3.664,1.019,.8,0)),
}
proxies = {slug:[proxy((i-4.5)*.4,(a-(i+.5)*b)/2,0,.4,a-(i+.5)*b,3) for i in range(10)]
           for slug,a,b in (("slip",.8,.048),("toe",.32,.024))}
route = [(-5.54,0),(-2.87,0)]
route_height = 1.71
