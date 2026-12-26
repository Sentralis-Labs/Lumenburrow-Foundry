"""Voxel Golem Foundry. Four metre floor grid on a 375 mm plinth."""
from source.mesh import box,palette
from source.collision import box as proxy
palette.extend("1b1628 29223b 443854 605375 827497 a397ab 71384e af4743 e66432 ff9932 ffd357 fff49a 1f5360 319899 52dbcb b2ffeb".split())
theme=["voxel","rune","dungeon"]


def v(x,y,z,w,d,h,c):
    box(x/8,y/8,(z+h/2)/8,w/8,d/8,h/8,c)

title="Voxel Golem Foundry"
category="structure"


def channel():
    v(0,0,0,32,32,2,16)
    v(0,0,2,18,32,1,18)
    for s in (-1,1):
        v(15*s,0,2,2,32,1,17)
        v(12*s,0,2,2,32,1,25)
        v(13.5*s,0,2,1,32,1,24)
        v(s*10,0,2,2,32,1,19)


def gate():
    channel()
    for s in (-1,1):
        x=s*14
        v(x,0,3,4,8,28,19)
        for j in range(3):
            v(x,-4,6+8*j,2,2,5,17)
            v(x,-5,7+8*j,2,2,3,25)
    v(0,0,31,32,10,5,18)
    v(0,0,36,32,12,2,20)
    for j in range(5):
        v((j-2)*4,-5,32,2,2,3,26 if j==2 else 22)


def cradle():
    channel()
    v(0,0,3,20,20,2,17)
    v(0,0,5,16,16,1,29)
    v(0,0,6,12,12,1,19)
    for s in (-1,1):
        for t in (-1,1):
            v(9*s,9*t,5,3,3,8,20)
            v(9*s,9*t,13,3,3,2,30)
            v(9*s,9*t,15,2,2,3,28)


def press():
    channel()
    for s in (-1,1):
        v(13*s,0,3,6,12,25,17)
        for j in range(4):
            v(13*s,0,5+j*6,6,14,2,23)
    v(0,0,28,32,12,4,19)
    v(0,0,21,8,8,7,20)
    v(0,0,18,18,14,3,17)
    v(0,0,17,16,12,1,25)
    v(0,0,3,20,16,4,19)
    v(0,0,7,14,12,1,24)


def runes():
    channel()
    for s in (-1,1):
        for t in (-1,1):
            v(6*s,6*t,3,6,2,1,29)
            v(8*s,4*t,3,2,2,1,30)
    v(0,0,3,4,16,1,29)
    v(0,0,4,8,4,1,31)


def kiln():
    channel()
    v(0,5,3,22,18,16,17)
    v(0,5,19,18,14,5,18)
    v(0,5,24,10,10,7,19)
    v(0,5,31,12,12,2,16)
    v(0,-4,5,16,2,10,22)
    v(0,-5,6,14,2,8,24)
    for i in range(6):
        v(i*2-5,-6,6,1,2,4+i%3,26)
    for s in (-1,1):
        v(10*s,-5,3,4,6,15,20)
    v(0,-8,3,16,8,2,19)


items={
    gate:("Assembly gate","rune portal",None,(-4,3.146,0,0)),
    channel:("Molten gutter path","hot channel",None,(0,3.146,0,0)),
    cradle:("Activation cradle","charging altar",None,(4,3.146,0,0)),
    press:("Stone stamping press","forge hammer",None,(-4,-3.146,0,0)),
    runes:("Resonance inlay","floor glyph",None,(0,-3.146,0,0)),
    kiln:("Core kiln","fire oven",None,(4,-3.146,0,0)),
}
base=proxy(0,.1875,0,4,.375,4)
proxies={
    "gate":[base,proxy(0,4.3125,0,3,.875,1.5)]+[proxy(1.75*s,2.125,0,.5,3.5,1.125) for s in (-1,1)],
    "channel":[base],
    "runes":[base,proxy(0,.4375,0,2.25,.125,2)],
    "cradle":[base,proxy(0,.625,0,2.5,.5,2.5)]+[proxy(1.125*s,1.5,1.125*t,.375,1.5,.375) for s in (-1,1) for t in (-1,1)],
    "press":[base,proxy(0,2.1875,0,4,3.625,1.85)],
    "kiln":[base,proxy(0,1.6875,-.375,2.875,2.625,2.75),proxy(0,3.5625,-.625,1.5,1.125,1.5),proxy(0,.5,1.25,2,.25,.5)],
}
route=[(-6.797,0),(6.797,0)]
