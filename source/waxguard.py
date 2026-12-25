"""Voxel Hive Guardians. Six grounded creatures on a 62.5 mm grid."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","amber","hive"]
palette.extend("291629 472238 743438 ae4827 d9751c eba12c ffcd40 fff197 362444 5f345e 855177 b97a88 186069 3ca4a3 8adacc dbefe1".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/32,(2*y+d)/32,(2*z+h)/32,w/16,d/16,h/16,c)


title="Voxel Hive Guardians"
category="animal"


def face(y,z,c):
    cell(-4,y,z,8,5,6,c)
    for x in (-4,1):
        cell(x,y-1,z+2,3,1,3,16)
        cell(x+1,y-2,z+3,1,1,1,23)
        cell(x+1,y,z+6,1,1,2,17)
        cell(x+1,y-1,z+8,1,2,1,21)


def legs(n):
    for i in range(n):
        for x in (-7,3):
            y=i*3-3
            cell(x,y,3,4,2,2,17)
            cell(x if x<0 else x+2,y,0,2,2,3,18)


def bee():
    legs(3)
    cell(-4,-4,3,8,11,6,21)
    for y in (-2,3):
        cell(-5,y,3,10,2,7,16)
    cell(-1,7,4,2,4,2,17)
    face(-9,4,22)
    for s in (-1,1):
        for i in range(4):
            x=3+3*i
            cell(x if s>0 else -x-3,-2+i,9+i,3,7-i,2,29+i%3)


def queen():
    legs(3)
    cell(-4,-4,2,8,14,7,24)
    cell(-3,10,3,6,4,5,25)
    cell(-2,14,4,4,3,3,26)
    for y in (0,5,10):
        cell(-3,y,8,6,2,2,21)
    face(-8,6,25)
    cell(-5,-6,12,10,2,2,22)
    for x in (-4,-1,2):
        cell(x,-6,14,2,2,2 if x!=-1 else 4,23)
    for x in (-6,4):
        cell(x,-3,8,2,12,5,29)
        cell(x,-1,13,2,7,3,30)
        cell(x,1,16,2,4,2,31)


def ram():
    legs(4)
    cell(-5,-5,3,10,14,5,16)
    for x in (-5,0):
        cell(x,-3,8,5,11,3,28)
        cell(x+1,-2,11,3,8,2,29)
    face(-9,3,17)
    cell(-1,-13,6,2,5,2,19)
    cell(-1,-13,8,2,2,5,20)
    cell(-2,-14,13,4,3,2,22)


def grub():
    for i,h in enumerate([6,9,8,7,5,3]):
        w=4 if i<4 else 3
        cell(-w,-5+i*3,0,2*w,3,h,23 if i%2 else 21)
        cell(-w+1,-5+i*3,h,2*w-2,3,1,20)
    face(-9,2,22)
    for x in (-5,3):
        cell(x,-8,0,2,3,3,18)


def mite():
    cell(-5,-5,2,10,10,5,18)
    cell(-4,-3,7,8,7,2,30)
    cell(-2,-2,9,4,5,2,31)
    for x in (-5,-1,3):
        cell(x,-7,4,2,2,2,22)
    for i in range(4):
        for s in (-1,1):
            r=8 if i in (0,3) else 11
            cell(4 if s>0 else -r,-6+3*i,3,r-4,2,2,17)
            cell(r-2 if s>0 else -r,-6+3*i,0,2,2,3,16)


def scout():
    legs(3)
    cell(-3,-4,4,6,10,4,17)
    face(-9,4,20)
    cell(-2,5,6,4,4,6,19)
    cell(-3,7,10,6,5,5,21)
    cell(-2,6,15,4,4,2,22)
    cell(-1,3,15,2,3,2,16)
    for s in (-1,1):
        cell(-7 if s<0 else 3,-10,4,4,4,2,19)
        cell(-7 if s<0 else 5,-14,4,2,5,3,20)
        cell(-5 if s<0 else 2,-14,4,3,2,2,22)


items={
    bee:("Worker bee","splayed wings",(.764,.509,.873),(-3.256,2.107,0,0)),
    queen:("Amber queen","royal crest",(.798,.839,1.078),(.01,2.178,0,0)),
    ram:("Gate beetle","fork horn",(.736,.686,1.171),(3.375,2.226,0,0)),
    grub:("Wax grub","larval segments",(.451,.436,1.025),(-3.429,-2.097,0,0)),
    mite:("Glass mite","crystal shell",(.735,.486,.537),(.117,-1.855,0,0)),
    scout:("Tunnel scout","raised sting",(.732,.527,1.137),(3.281,-2.367,0,0)),
}
route=[(-5.434,0),(5.073,0)]
