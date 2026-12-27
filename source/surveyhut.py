"""Voxel Survey Shelter Bays. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("1b2130 374353 55646d 788583 948e82 c4c7bc dee3cc fff5dc 16392e 295a45 608368 97b77e 703429 b44124 eb6a25 ffb641".split())
theme = ["voxel","expedition","camp"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Voxel Survey Shelter Bays"


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)

def deck():
    cell(-12,-12,0,24,24,1,17)
    for i in range(8):
        cell(-12,i*3-12,1,24,3,1,19+i%2)


def surround():
    for x in (-12,9):
        cell(x,-1,0,3,3,20,24)
        cell(x,-2,0,3,1,3,18)
        cell(x,-2,16,3,1,2,30)
    cell(-9,-1,18,18,3,2,25)


def slot():
    surround()
    cell(-9,-1,0,18,3,8,25)
    cell(-9,-1,14,18,3,4,26)
    for x in (-5,4):
        cell(x,0,8,1,1,6,17)
    cell(-9,-3,7,18,2,1,30)


def lobby():
    surround()
    for x in (-9,6):
        cell(x,0,0,3,1,18,26)
        for z in (2,8,14):
            cell(x,-1,z,3,1,1,31)


def samples():
    surround()
    cell(-9,1,0,18,1,18,16)
    for i in range(3):
        for j in range(3):
            x,z=6*i-9,6*j
            cell(x,-2,z,6,3,1,18)
            cell(x+1,-1,z+1,4,2,4,20 if (i+j)%2 else 25)
            cell(x+2,-2,z+3,2,1,1,30)


def seat():
    for x in (-6,4):
        cell(x,-2,0,2,4,3,19)
    cell(-7,-2,3,14,4,1,24)
    cell(-7,2,3,14,1,3,25)


def scraper():
    cell(-6,-2,0,12,4,1,17)
    for i in range(6):
        cell(i*2-6,-2,1,1,4,1,30)


def battery():
    cell(-4,-2,0,8,4,5,18)
    for x in (-3,1):
        cell(x,-1,5,2,2,1,30)
    cell(-2,-3,2,4,1,2,25)
    cell(3,0,5,1,1,7,17)
    cell(3,0,12,1,1,2,30)


def canopy():
    cell(-12,-3,0,24,5,1,24)
    for i in range(3):
        cell(-12,-3+i,1+i,24,2,1,26 if i<2 else 30)
    for x in (-11,-8,7,10):
        cell(x,-4,0,1,1,1,30)

items = {
    deck: ("Striped survey floor","platform",(3,.25,3),[(x,0,0,0) for x in (-3,0,3)]),
    slot: ("Observation slit bay","window",(3,2.5,.5),(-3,1.25,0.25,0)),
    lobby: ("Storm entrance","entry",None,(0,1.25,0.25,0)),
    samples: ("Sample cubby wall","samples",(3,2.5,.5),(3,1.25,0.25,0)),
    seat: ("Block observation seat","bench",(1.75,.75,.571),(-3,-1.125,0.25,0)),
    scraper: ("Boot scraper grid","mat",(1.5,.25,.5),(0,-1.125,0.25,0)),
    battery: ("Radio battery bank","power",(1, .75,.5),(3,-1.125,0.25,0)),
    canopy: ("Stepped weather hood","shelter",(3,.5,.75),[(x,1.25,2.75,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.160
proxies = {"lobby":[proxy(s*1.125,1.125,0,.75,2.25,.5) for s in sides]+[proxy(0,2.375,0,3,.25,.5)]}