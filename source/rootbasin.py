"""Orchard Root Basins and Subsoil Water Control. Metric water management fittings."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("2f2428 4e3128 805034 a26940 c89054 e9b870 f2d9ac fbf0da 193829 2d5536 608145 8aac58 465960 567e89 93c8ce b74a3d".split())
theme = ["orchard","farm","irrigation"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Orchard Root Basins and Subsoil Water Control"


def bench():
    box(0,0,.121,2,1.762,.242,17)
    box(0,0,.312,2,1.768,.14,18)
    for i in range(6):
        x = (i-2.5)*.288
        box(x,-.874,.088,.167,.033,.059,19)
        box(x,-.876,.271,.229,.033,.032,20)


def berm():
    bench()
    pot(0,0,.362,[(0,.585),(.072,.537)],29,10)
    for i in range(13):
        a = tau*i/13
        x,y = .634*cos(a),.632*sin(a)
        pot(x,y,.334,[(0,.204),(.183,.196),(.279,.109)],20+i%3,6)
    pot(0,0,.4,[(0,.157),(.836,.094)],22,7)


def seep():
    bench()
    pot(0,0,.294,[(0,.23),(.394,.354),(.519,.19),(.718,.177)],19,10)
    pot(0,0,.962,[(0,.227),(.123,.17)],21,10)
    for i in range(8):
        x,y = cos(tau*i/8),sin(tau*i/8)
        rod((x*.203,y*.203,.391),(x*.812,y*.78,.378),.041,29)
        pot(x*.737,y*.71,.351,[(0,.088),(.101,.072)],28,6)


def fan():
    bench()
    for i in range(9):
        a = .314+2.515*i/8
        x,y = .89*cos(a),-.622+.97*sin(a)
        rod((0,-.677,.403),(x,y,.421),.054,24,6)
        pot(x,y,.386,[(0,.093),(.202,.106),(.281,.052)],25+i%2,6)
    box(0,-.658,.502,.298,.224,.269,21)


def overflow():
    bench()
    box(0,.26,.421,1.714,.93,.091,30)
    for s in (-1,1):
        box(s*.871,.256,.543,.097,1.113,.357,19)
        box(s*.562,-.241,.518,.701,.121,.319,18)
        rod((s*.166,-.69,.389),(s*.166,-.167,.55),.069,28,6)
    box(0,.744,.544,1.764,.154,.37,18)
    loft([[(x,y,z) for y,z in [(-.772,.347),(-.176,.401),(-.176,.498),(-.772,.392)]]
          for x in (-.178,.178)],29)


def sleeve():
    bench()
    for i in range(9):
        a = tau*i/9
        x,y = .43*cos(a),.43*sin(a)
        rod((x,y,.337),(x*.671,y*.671,1.319),.064,22,6)
    for z,r in [(.493,.464),(.971,.384),(1.258,.345)]:
        pot(0,0,z,[(0,r),(.068,r)],25,10)
    pot(0,0,.294,[(0,.259),(1.245,.124)],18,7)


def wicks():
    bench()
    box(0,0,.541,.839,.761,.367,25)
    box(0,0,.713,.759,.699,.096,29)
    for s in (-1,1):
        for i in range(5):
            x = (i-2)*.279
            rod((x*.51,s*.211,.758),(x,s*.831,.403),.042,21,5)
            pot(x,s*.752,.357,[(0,.103),(.144,.079)],20+i%2,5)


def basket():
    bench()
    for i in range(6):
        x = (i-2.5)*.251
        for s in (-1,1):
            box(x,s*.391,.616,.085,.083,.528,19)
        pot(x,0,.336,[(0,.213),(.241,.173),(.344,.086)],28+i%2,7)
    for j in range(6):
        for s in (-1,1):
            box(0,s*.414,.419+j*.077,1.512,.052,.049,20+j%2)
    for x in (-.732,.732):
        box(x,0,.632,.066,.872,.51,17)


def sample():
    bench()
    for x in (-.563,0,.563):
        pot(x,0,.363,[(0,.232),(.274,.182),(.357,.122)],19,7)
        pot(x,0,.651,[(0,.083),(.718,.083)],23,7)
        for i in range(5):
            box(x,-.084,.763+i*.114,.108,.043,.037,25 if .114*i<x+.299 else 31)
        pot(x,0,1.327,[(0,.136),(.081,.127)],24,7)


items = {
    berm: ("Straw catchment ring","basin mulch",(2,.593,1.762),(-3,1.531,0,0)),
    seep: ("Porous clay seep jar","wick pot",(2,.539,1.762),(-1,1.531,0,0)),
    fan: ("Radial root feeders","subsoil tubing",(2,.572,1.762),(1,1.531,0,0)),
    overflow: ("Basin overflow notch","weir pond",(2,.61,1.762),(3,1.531,0,0)),
    sleeve: ("Permeable trunk guard","soil guard",(2,.628,1.762),(-3,-1.531,0,0)),
    wicks: ("Capillary wick bed","wick mat",(2,.568,1.762),(-1,-1.531,0,0)),
    basket: ("Buried gravel crib","stone filter",(2,.605,1.762),(1,-1.531,0,0)),
    sample: ("Moisture sample wells","test ports",(2,.522,1.762),(3,-1.531,0,0)),
}
route = [(-3.520,0),(3.520,0)]
