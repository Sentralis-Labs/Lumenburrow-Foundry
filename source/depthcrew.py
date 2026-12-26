"""Voxel Deep Sea Explorers. Static dive rigs and salvage vehicles."""
from source.mesh import box,palette
theme=["voxel","sunken","salvage"]
palette.extend("111e37 1e3352 304f6e 467184 84a5ab 184553 167072 20a594 69e6c8 a8ffed 963658 e55562 ff9666 ffc356 dacc94 fceac1".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Deep Sea Explorers"
category="vehicle"
categories={"diver":"animal","lifter":"structure"}


def scout():
    for y in (-5,3):
        cell(-8,y,0,15,2,2,16)
        cell(-4,y,2,8,2,2,18)
    cell(-8,-4,3,16,8,7,29)
    cell(-10,-3,4,2,6,5,23)
    cell(-11,-2,5,1,4,3,25)
    cell(-4,-3,10,8,6,2,28)
    cell(-1,-1,12,2,2,3,16)
    cell(-3,-1,14,2,2,1,24)
    for y in (-5,4):
        for x in (-6,-1,4):
            cell(x,y,5,3,1,3,16)
            cell(x+1,y-1 if y<0 else y+1,6,1,1,1,25)
    cell(8,-2,5,3,4,3,18)
    cell(11,-1,2,1,2,9,27)
    cell(12,-5,6,1,10,1,27)


def diver():
    for x in (-3,1):
        cell(x,-4,0,2,6,1,29)
        cell(x,-1,1,2,3,4,17)
    cell(-3,-2,5,6,4,5,22)
    cell(-3,-3,6,6,1,1,29)
    cell(-4,-3,10,8,6,6,28)
    cell(-3,-4,11,6,1,4,16)
    cell(-2,-5,12,4,1,2,24)
    for x in (-3,1):
        cell(x,2,5,2,3,7,19)
        cell(x,5,8,2,1,1,17)
    cell(-5,-2,6,2,4,4,18)
    cell(-5,-4,5,2,3,2,29)
    cell(3,-2,8,3,4,2,18)
    cell(5,-2,10,2,3,3,22)
    cell(5,-2,13,2,3,2,29)
    cell(5,-4,13,2,2,2,25)


def crawler():
    for y in (-7,3):
        cell(-9,y,0,18,4,5,16)
        for x in range(-8,9,4):
            cell(x,y-1 if y<0 else y+4,1,2,1,3,19)
    cell(-8,-4,3,16,8,5,27)
    cell(-5,-3,8,7,6,4,17)
    cell(-6,-3,9,1,6,2,25)
    cell(3,-3,8,4,6,2,18)
    for y in (-3,2):
        cell(-12,y,6,5,1,2,29)
        cell(-14,y,4,2,1,4,18)
        cell(-16,y,3,4,1,1,29)
        cell(-16,y,8,4,1,1,29)


def bell():
    cell(-7,-7,0,14,14,2,16)
    cell(-6,-6,2,12,12,8,28)
    cell(-6,-6,11,12,12,1,28)
    cell(-5,-5,12,10,10,2,29)
    cell(-3,-3,14,6,6,1,28)
    for x in (-2,1):
        cell(x,-1,15,1,2,3,18)
    cell(-1,-1,17,2,2,1,18)
    for y in (-7,6):
        cell(-4,y,4,8,1,6,16)
        cell(-3,y-1 if y<0 else y+1,5,6,1,4,23)
    for x in (-7,6):
        cell(x,-3,5,1,6,4,17)
    cell(-7,-7,10,14,14,1,19)


def drone():
    cell(-5,-4,2,10,8,4,19)
    cell(-3,-5,2,6,1,4,16)
    cell(-2,-6,3,4,1,2,24)
    for x in (-8,5):
        cell(x,-6,0,3,12,3,27)
        cell(x,-4,3,3,8,2,28)
        cell(x,-7,1,3,1,1,25)
    cell(-1,-1,6,2,2,4,18)
    cell(-5,-2,10,10,4,1,22)
    for x in (-4,2):
        cell(x,-1,11,2,2,2,25)


def lifter():
    cell(-6,-6,0,12,12,2,17)
    for x in (-6,4):
        for y in (-6,4):
            cell(x,y,2,2,2,9,29)
        cell(x,-4,7,2,8,1,28)
    cell(-6,-6,11,12,12,2,18)
    for x in (-8,5):
        cell(x,-7,13,3,14,3,22)
        cell(x,-5,16,3,10,1,24)
    cell(-4,-3,13,8,6,2,19)
    cell(-1,-1,15,2,2,4,17)
    cell(-2,-2,19,4,4,1,29)
    cell(-4,-3,2,8,6,5,26)
    for x in (-3,2):
        cell(x,-4,2,1,8,6,20)


items={
    scout:("Survey submarine","periscope propeller",(2.42,1.32,1.119),(-3.721,2,0,0)),
    diver:("Torch diver","static suit",(1.053,1.931,.837),(0,2,0,0)),
    crawler:("Claw crawler","remote tracks",(2.68,1.254,1.728),(3.79,2,0,0)),
    bell:("Diving bell","porthole lift",(1.639,1.865,1.683),(-3.692,-2,0,0)),
    drone:("Sonar drone","survey floats",(1.843,.943,1.394),(0,-2,0,0)),
    lifter:("Recovery cage","salvage crate",(1.711,2.11,1.543),(3.761,-2,0,0)),
}
route=[(-6.48,0),(6.45,0)]
