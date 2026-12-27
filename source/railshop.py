"""Engine Shed Repair Platforms and Access Bridges. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("22232d 30353c 414b54 647078 87939a c6c6b9 eadfc1 fef2d1 732f29 a94732 d46639 f6ba32 554039 916449 416477 729298".split())
theme = ["railway","industrial","maintenance"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Engine Shed Repair Platforms and Access Bridges"


def gantry():
    for x in (-1.945,0,1.945):
        box(x,0,.092,.281,1.938,.184,18)
        for y in (-.823,.823):
            box(x,y,.782,.165,.143,1.428,25)
            rod((x,y,.288),(x,-y,1.349),.057,17)
    box(0,0,1.443,4.4,2,.194,18)
    for i in range(10):
        box((i-4.5)*.423,-.949,1.501,.264,.134,.069,27)


def caged():
    gantry()
    for x in (-1.952,-.657,.657,1.952):
        box(x,.874,2.073,.083,.088,1.103,24)
    for z in (1.978,2.596):
        box(0,.877,z,4.313,.082,.101,25)
    for i in range(18):
        box((i-8.5)*.222,.871,2.307,.03,.06,.657,19)


def landing():
    gantry()
    for s in sides:
        x = s*1.652
        for t in sides:
            box(x+t*.403,.842,2.094,.083,.079,1.116,18)
        for z in (2.133,2.605):
            box(x,.846,z,.887,.092,.084,25)
    for i in range(9):
        box((i-4)*.244,.864,1.523,.157,.147,.038,22)


def openbay():
    gantry()
    for x in (-1.591,1.591):
        box(x,.824,2.083,.103,.117,1.12,17)
        box(x,.824,2.529,.26,.206,.211,27)
    box(0,.822,2.607,3.223,.101,.077,18)
    for i in range(10):
        x = (i-4.5)*.302
        box(x,.813,2.549,.178,.132,.177,22 if i%2 else 25)


def platform():
    for x in (-1.167,1.167):
        box(x,0,.084,.216,.384,.168,16)
        box(x,0,.592,.123,.137,1.063,25)
    for i in range(10):
        box((i-4.5)*.244,0,.70,.153,.055,.724,17)
    for z in (.309,1.119):
        box(0,0,z,2.633,.138,.092,19)


def toolboard():
    box(0,0,.078,1.677,.346,.156,16)
    for x in (-.664,.664):
        box(x,0,.846,.121,.114,1.529,18)
    box(0,0,1.163,1.412,.095,.956,20)
    for i in range(5):
        x = (i-2)*.23
        rod((x,-.074,1.379),(x,-.074,.752+i*.084),.046,24+i%3,5)
        rod((x,-.021,1.373),(x,-.126,1.373),.084,17,6)
    box(0,-.066,.652,1.517,.227,.124,25)


def crane():
    box(0,0,.121,.479,.408,.242,16)
    pot(0,0,.156,[(0,.116),(2.252,.089)],25,8)
    rod((0,0,2.286),(0,1.773,2.286),.121,19)
    rod((0,0,1.511),(0,.921,2.328),.063,17)
    rod((0,1.701,2.313),(0,1.701,1.397),.029,16,6)
    rod((-.116,1.701,1.389),(.116,1.701,1.389),.161,27,8)


def stepbridge():
    for i in range(10):
        x = (i-4.5)*.401
        h = (i+1)*.154
        box(x,0,h/2,.401,1.23,h,18)
        box(x-.153,0,h-.046,.095,1.237,.079,27)
    for s in sides:
        y = s*.575
        for i in (0,3,6,9):
            box((i-4.5)*.401,y,.602+i*.154,.072,.083,.923,25)
        rod((-1.885,y,1.012),(1.886,y,2.46),.066,25,5)


def crossing():
    for s in sides:
        box(0,s*.783,.136,.991,.204,.272,18)
    box(0,0,.126,.791,1.771,.252,17)
    box(0,0,.282,1.049,1.942,.116,20)
    for x in (-.477,.477):
        box(x,0,.31,.073,1.899,.074,27)


items = {
    caged: ("Mesh backed platform","work ledge",None,(-4.4,0,0,0)),
    landing: ("Bridge receiving bay","service platform",None,(0,0,0,0)),
    openbay: ("Overhead warning rail","clearance platform",None,(4.4,0,0,0)),
    platform: ("Portable deck railing","edge barrier",(2.411,1.164,.216),(-4.4,-.733,1.54,0)),
    toolboard: ("Trackside tool carrier","service tools",(1.531,1.616,.237),(0,-.734,1.54,0)),
    crane: ("Shed swivel jib","line hoist",(.359,2.363,.338),(4.734,.527,1.54,0)),
    stepbridge: ("Platform end stair","stairs",None,(-8.605,0,0,0)),
    crossing: ("Gangway dock plate","bridge landing",(1.019,.341,1.826),(0,1.971,1.2,0)),
}
proxies = {
    "caged": [proxy(0,.77,0,4.4,1.54,2),proxy(0,2.075,-.874,4.318,1.073,.088)],
    "landing": [proxy(0,.77,0,4.4,1.54,2)]+[proxy(s*1.652,2.077,-.842,.877,1.052,.079) for s in sides],
    "openbay": [proxy(0,.77,0,4.4,1.54,2),proxy(0,2.086,-.823,3.212,1.093,.092)],
    "stepbridge": [proxy((i-4.5)*.401,.077*(i+1),0,.401,.154*(i+1),1.23) for i in range(10)],
}
route = [(-6.172,.121),(6.174,.121)]
route_height = 2.45
