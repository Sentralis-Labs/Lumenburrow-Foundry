"""Shoreline Haul Out Rails and Hull Supports. Modular game scenery."""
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

title = "Shoreline Haul Out Rails and Hull Supports"


def bed():
    for s in sides:
        box(0,s*1.231,.331,4,.411,.662,19)
        box(0,s*1.231,.715,4,.232,.113,16)
        box(0,s*1.231,.784,4,.318,.032,21)


def haul():
    bed()
    for i in range(8):
        x = (i-3.5)*.5
        box(x,0,.326,.247,2.617,.208,18)
        for s in sides:
            box(x,s*.842,.534,.16,.104,.238,17)


def service():
    bed()
    box(0,0,.432,4,2.3,.17,17)
    for i in range(12):
        box((i-5.5)*.333,0,.658,.326,2.205,.284,29+i%3)


def terminal():
    bed()
    box(0,0,.351,4,2.29,.268,16)
    for i in range(10):
        x = (i-4.5)*.394
        rod((x,-1.128,.637),(x,1.128,.637),.172,19 if i%2 else 20,10)
        for s in sides:
            rod((x,s*.823,.637),(x,s*1.038,.637),.181,26,10)


def bolster():
    box(0,0,.095,.59,2.824,.19,17)
    for s in sides:
        rod((0,s*1.235,.128),(0,s*.831,.665),.142,20)
        rod((0,s*.677,.597),(0,s*1.074,.757),.134,16,8)
        rod((0,s*1.215,.184),(0,s*1.215,.384),.071,26,8)


def nose():
    box(0,0,.081,.711,.556,.162,18)
    rod((.253,0,.11),(-.213,0,1.256),.132,17)
    rod((-.218,0,.11),(-.141,0,.912),.089,19)
    rod((-.222,-.299,1.184),(-.222,.299,1.184),.186,26,8)


def keeper():
    box(0,0,.056,.929,.293,.112,16)
    for s in sides:
        box(s*.398,0,.272,.102,.182,.39,20)
    rod((-.419,0,.37),(.419,0,.37),.142,24,8)
    for x in (-.219,0,.219):
        rod((x-.044,0,.37),(x+.044,0,.37),.149,26,8)


def cable():
    box(0,0,.09,.57,.59,.18,18)
    pot(0,0,.166,[(0,.21),(.27,.166),(.32,.274),(.39,.274)],17,10)
    for i in range(3):
        pot(0,0,.214+i*.081,[(0,.228),(.055,.228)],29,10)
    pot(0,0,.555,[(0,.111),(.087,.122)],26,8)


def cradle():
    box(0,0,.081,.531,.302,.162,16)
    for s in sides:
        rod((0,0,.133),(s*.419,0,.737),.104,19)
        rod((s*.316,0,.59),(s*.467,0,.799),.119,28)


items = {
    haul: ("Open haul bed","rail ties",None,(-4,0,0,0)),
    service: ("Flush work crossing","quay deck",(4,.8,2.872),(0,0,0,0)),
    terminal: ("Ridged recovery bed","rollers",(4,.8,2.872),(4,0,0,0)),
    bolster: ("Twin bilge bolster","hull support",(.59,.69,2.824),(-3.168,0,.8,0)),
    nose: ("Angled bow rest","bow roller",(.71,1.37,.59),(1.467,.18,.8,0)),
    keeper: ("Guide fairlead","rope stop",(.929,.519,.293),(-1.24,-.871,.8,0)),
    cable: ("Warping drum","line capstan",(.57,.642,.59),(-1.378,.737,.8,0)),
    cradle: ("Forked timber saddle","spar support",(.393,.661,.302),(.081,.756,.8,0)),
}
proxies = {"haul":[proxy(0,.4,s*1.231,4,.8,.411) for s in sides]+[proxy(0,.339,0,4,.182,2.05)]}
route = [(-.711,0),(.749,0)]
route_height = 1.71
