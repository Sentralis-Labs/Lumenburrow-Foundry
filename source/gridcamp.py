"""Voxel Expedition Base Camp Facilities. Modular game scenery."""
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

title = "Voxel Expedition Base Camp Facilities"

def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)

def briefing():
    for x in (-6,4):
        cell(x,-3,0,2,6,1,17)
        cell(x,-1,1,2,2,15,24)
    cell(-7,-2,6,14,1,10,26)
    cell(-6,-3,7,12,1,8,22)
    for i in range(4):
        cell(i*2-5,-4,8+i,2,1,1,30)
    cell(-8,-3,16,16,5,1,25)


def shower():
    cell(-6,-5,0,12,10,1,19)
    cell(-6,3,1,12,1,17,25)
    for x in (-6,5):
        cell(x,-5,1,1,9,16,24)
    cell(-5,-4,18,10,8,1,18)
    cell(-2,-2,17,4,4,1,20)
    cell(-4,-3,19,8,6,3,30)
    cell(-2,-1,22,4,2,1,16)


def stove():
    cell(-6,-4,0,12,8,1,18)
    cell(-5,-3,1,10,6,7,17)
    cell(-3,-4,2,6,1,3,29)
    cell(-2,-5,2,4,1,2,31)
    cell(2,0,8,2,2,9,18)
    cell(1,-1,17,4,4,1,19)
    cell(-4,-2,8,4,4,2,20)


def radio():
    cell(-4,-4,0,8,8,3,24)
    cell(-2,-2,3,4,4,5,25)
    cell(-1,-1,8,2,2,12,18)
    for i in range(3):
        cell(i-6,-1,11+i*3,5-i,2,1,21)
        cell(1,-1,11+i*3,5-i,2,1,21)
    cell(-1,-1,20,2,2,2,30)


def cot():
    for x in (-7,5):
        cell(x,-3,0,2,6,2,18)
    cell(-8,-3,2,16,6,1,25)
    cell(-7,-3,3,14,6,1,26)
    cell(-6,-2,4,3,4,1,22)
    cell(2,-3,4,5,6,1,30)


def rinse():
    for x in (-5,4):
        cell(x,-3,0,1,6,7,18)
    cell(-6,-3,7,12,6,1,19)
    cell(-4,-2,8,8,4,1,20)
    cell(-1,2,8,2,1,4,16)
    cell(-1,0,12,2,3,1,21)


def generator():
    cell(-6,-4,0,12,8,1,17)
    cell(-5,-3,1,6,6,6,30)
    cell(1,-2,1,4,4,4,18)
    for i in range(3):
        cell(-5+2*i,-4,2,1,1,4,16)
    cell(-3,-1,7,2,2,1,17)
    cell(4,1,5,1,1,3,19)


def barrel():
    cell(-4,-3,0,8,6,1,18)
    cell(-3,-3,1,6,6,8,25)
    for z in (2,7):
        cell(-4,-4,z,8,8,1,17)
    cell(-2,-2,9,4,4,1,26)
    cell(-1,-5,4,2,2,1,31)

items = {
    briefing: ("Expedition briefing map","route plan",(2,2.125,.75),(-4.5,1.5,0,0)),
    shower: ("Field shower stall","wash station",(1.5,2.875,1.25),(-1.5,1.5,0,0)),
    stove: ("Base camp heater","stove",(1.5,2.25,1),(1.5,1.5,0,0)),
    radio: ("Relay mast","antenna",(1.5,2.75,1),(4.5,1.5,0,0)),
    cot: ("Survey sleeping cot","bed",(2,.625,.75),(-4.5,-1.5,0,0)),
    rinse: ("Camp wash stand","basin",(1.5,1.625,.75),(-1.5,-1.5,0,0)),
    generator: ("Backup generator","power",(1.5,1,1),(1.5,-1.5,0,0)),
    barrel: ("Emergency water drum","water",(1.0,1.25,1.0),(4.5,-1.5,0,0)),
}
route = [(-5.280,0),(5.280,0)]
