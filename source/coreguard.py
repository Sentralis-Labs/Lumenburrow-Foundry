"""Voxel Rune Golems. Static workers for the foundry."""
from source.mesh import box,palette
from source.collision import box as proxy
palette.extend("1b1628 29223b 443854 605375 827497 a397ab 71384e af4743 e66432 ff9932 ffd357 fff49a 1f5360 319899 52dbcb b2ffeb".split())
theme=["voxel","rune","dungeon"]


def v(x,y,z,w,d,h,c):
    box(x/8,y/8,(z+h/2)/8,w/8,d/8,h/8,c)

title="Voxel Rune Golems"
category="animal"


def stance(w,h,c):
    for s in (-1,1):
        v(w*s,-1,0,4,6,3,17)
        v(w*s,-4,1,2,1,1,c)
        v(w*s,0,3,3,4,h-3,19)
    v(0,0,h,2*w+4,6,3,18)


def helm(z,c):
    v(0,0,z,7,6,6,19)
    v(0,-3,z+2,6,2,2,16)
    for s in (-1,1):
        v(1.5*s,-4,z+2,1,1,2,c)
    v(0,0,z+6,9,7,1,20)


def heart(z,c):
    v(0,0,z,10,7,7,17)
    v(0,-4,z+1,6,1,5,19)
    v(0,-5,z+2,4,1,3,c)
    v(0,-5.75,z+3,2,1,1,c+1)
    for s in (-1,1):
        v(6*s,0,z+4,4,8,4,20)
        v(6*s,0,z+3,3,6,1,c)


def sentinel():
    stance(3,6,30)
    heart(9,30)
    helm(16,30)
    for s in (-1,1):
        v(s*7,0,7,3,4,5,18)
        v(s*7,-1,4,4,5,4,19)
        for j in (-1,1):
            v(s*7+j,-4,4,1,2,3,17)


def smelter():
    stance(4,4,25)
    heart(7,25)
    helm(14,26)
    for s in (-1,1):
        v(s*5,2,14,2,3,8,18)
        v(s*5,2,22,3,4,2,17)
        v(s*5,2,24,2,3,1,25)
        v(s*7,0,6,3,4,5,18)
        v(s*7,-3,5,4,6,4,19)
    v(0,-8,6,16,4,2,17)
    v(0,-8,8,12,3,1,25)


def hammer():
    stance(3,7,26)
    heart(10,26)
    helm(17,26)
    v(7,0,6,4,5,8,18)
    v(7,0,4,5,6,4,17)
    v(-7,0,9,3,5,5,18)
    v(-7,-4,8,4,7,4,19)
    v(-7,-6,3,2,2,14,17)
    v(-8,-6,17,6,4,5,20)
    for x in (-10,-6):
        v(x,-6,16.5,1,5,6,24)


def oracle():
    stance(2,6,29)
    v(0,0,9,7,5,8,19)
    for s in (-1,1):
        v(s*5,0,14,4,4,4,20)
        v(s*6,-1,8,2,3,6,18)
        v(s*6,-3,7,3,4,3,29)
    for i in range(3):
        v(0,-3,10+i*2,5-i,1,1,30)
    v(0,0,17,10,6,6,17)
    v(0,-3,18,4,2,4,30)
    v(0,-4,19,2,1,2,16)
    for i in range(5):
        v((i-2)*2,0,23,1,4,4-abs(i-2),29)


def mason():
    stance(4,5,24)
    v(0,0,8,12,7,7,19)
    helm(15,25)
    for s in (-1,1):
        v(7*s,0,7,3,5,8,17)
        v(7*s,-3,6,4,5,3,20)
        v(5*s,-5,9,4,5,1,18)
    for i in range(3):
        v(0,-6,10+2*i,12-i*2,5,2,22+i)


def drill():
    stance(3,4,30)
    heart(7,29)
    helm(14,30)
    for s in (-1,1):
        v(s*7,-1,8,4,5,3,18)
        v(s*7,-4,7,5,5,5,20)
        for i in range(4):
            v(s*7,-7-2*i,7+i//2,5-i,2,5-i,17 if i%2 else 29)


items={
    sentinel:("Gate sentinel","guard fists",(2.25,2.875,1.281),(-3.944,2.93,0,0)),
    smelter:("Ember smelter","fire tray",(2.25,3.125,1.734),(0,2.93,0,0)),
    hammer:("Forge striker","maul hammer",(2.562,3,1.624),(3.944,2.93,0,0)),
    oracle:("Rune oracle","eye crown",(1.875,3.375,1.14),(-3.944,-2.93,0,0)),
    mason:("Brick mason","stack labour",(2.25,2.75,1.564),(0,-2.93,0,0)),
    drill:("Crystal borer","drill arms",None,(3.944,-2.93,0,0)),
}
proxies={
    "drill":[proxy(0,1.313,0,2.25,2.626,1.125)]+[proxy(s*.875,1.1875,1.15,.625,.625,1.2) for s in (-1,1)],
}
route=[(-5.996,0),(5.996,0)]
