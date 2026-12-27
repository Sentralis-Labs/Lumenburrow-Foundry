"""Rail Inspection Pits and Protected Crossings. Modular game scenery."""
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

title = "Rail Inspection Pits and Protected Crossings"

def pair():
    for s in sides:
        box(0,s*.6,1.459,4.4,.096,.105,17)
        box(0,s*.6,1.523,4.4,.134,.034,20)
        for i in range(11):
            x = (i-5)*.393
            box(x,s*.6,1.353,.172,.27,.111,18)
            box(x,s*.673,1.429,.091,.117,.067,16)


def sideslab():
    box(0,0,.074,4.4,3.86,.148,17)
    for s in sides:
        y = s*1.19
        box(0,y,.677,4.4,1.48,1.246,18)
        box(0,s*1.35,1.361,4.4,1.16,.218,19)
        for i in range(10):
            x = (i-4.5)*.435
            box(x,s*.809,1.447,.278,.126,.038,27)
    pair()


def trench():
    sideslab()
    for x in (-1.53,0,1.53):
        for s in sides:
            box(x,s*.441,.791,.73,.08,.196,16)
            box(x,s*.403,.791,.636,.044,.109,23)
    for i in range(8):
        box((i-3.5)*.521,0,.163,.354,.711,.039,19)


def crossing():
    sideslab()
    box(0,0,.744,4.4,.924,1.236,17)
    for i in range(13):
        x = (i-6)*.338
        box(x,0,1.427,.326,.98,.214,28+i%2)
        for s in sides:
            box(x,s*.386,1.522,.178,.102,.036,27)


def access():
    sideslab()
    for i in range(8):
        x = -1.947+i*.493
        h = .313+i*.164
        box(x,0,(h+.123)/2,.493,.913,h-.123,18)
        box(x-.19,0,h,.099,.876,.037,27)
    box(1.974,0,.821,.452,.922,1.419,19)


def screen():
    for x in (-1.82,0,1.82):
        box(x,0,.077,.206,.29,.154,17)
        box(x,0,.52,.095,.098,1.001,27)
    for z in (.403,.977):
        box(0,0,z,3.841,.082,.101,25)
    for i in range(15):
        x = (i-7)*.219
        box(x,0,.672,.052,.064,.548,18)


def handset():
    box(0,0,.08,.527,.471,.16,17)
    box(0,0,.659,.147,.136,1.137,18)
    box(0,0,1.219,.577,.282,.553,24)
    for i in range(3):
        x = (i-1)*.131
        rod((x,-.12,1.324),(x,-.209,1.324),.049,22+i,7)
    box(0,-.171,1.114,.415,.149,.089,16)
    rod((-.171,-.206,1.111),(.164,-.206,1.111),.069,27,7)


def jack():
    box(0,0,.076,.929,.613,.152,17)
    pot(0,0,.11,[(0,.217),(.642,.17)],25,8)
    for z in (.239,.669):
        pot(0,0,z,[(0,.221),(.102,.218)],16,8)
    pot(0,0,.694,[(0,.098),(.367,.109)],20,9)
    box(0,0,1.067,.467,.313,.119,27)
    rod((.062,0,.229),(.632,0,.874),.036,20,7)
    rod((.527,0,.766),(.717,0,.983),.054,16,7)


def lamps():
    box(0,0,.081,1.801,.332,.162,17)
    for i in range(4):
        x = (i-1.5)*.392
        pot(x,0,.12,[(0,.144),(.199,.127)],25,8)
        rod((x,0,.284),(x,-.058,.473),.043,16)
        rod((x,.027,.496),(x,-.153,.565),.171,18,8)
        rod((x,-.137,.559),(x,-.188,.577),.127,23,8)


def lockout():
    for x in (-.618,.618):
        box(x,0,.082,.286,.431,.164,17)
        box(x,0,.659,.095,.128,1.304,18)
    box(0,0,1.071,1.766,.147,.334,25)
    for i in range(6):
        x = (i-2.5)*.265
        rod((x-.098,-.081,.937),(x+.084,-.081,1.196),.063,27)


items = {
    trench: ("Illuminated inspection well","pit rails",None,(-4.4,0,0,0)),
    crossing: ("Flush timber crossing","track bridge",(4.4,1.54,3.86),(0,0,0,0)),
    access: ("Stepped pit return","stair trench",None,(4.4,0,0,0)),
    screen: ("Inspection edge screen","guard fence",(3.809,1.013,.137),(-4.4,1.677,1.47,0)),
    handset: ("Pit intercom post","call station",(.414,1.433,.327),(-1.676,1.511,1.47,0)),
    jack: ("Axle support jack","lift post",(.698,1.119,.511),(3.774,1.404,1.47,0)),
    lamps: ("Low work light bank","inspection lamps",(1.728,.547,.321),(5.46,1.632,1.47,0)),
    lockout: ("Closed track warning","barrier safety",(1.631,1.265,.29),(1.218,1.457,1.47,0)),
}
ledges = [proxy(0,.735,s*1.19,4.4,1.47,1.48) for s in sides]
proxies = {
    "trench": ledges+[proxy(0,.091,0,4.4,.182,.9)],
    "crossing": ledges+[proxy(0,.77,0,4.4,1.54,.9)],
    "access": ledges+[proxy(-1.947+i*.493,(.313+i*.164)/2,0,.493,.313+i*.164,.9) for i in range(8)]+
              [proxy(1.974,.761,0,.452,1.522,.9)]
}
route = [(-6.12,1.331),(6.136,1.331)]
route_height = 2.38
