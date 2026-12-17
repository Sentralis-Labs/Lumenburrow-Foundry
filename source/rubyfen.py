"""Rubyfen. Cranberry harvest on flooded peat."""
title="Rubyfen   /   Harvest water"
from source.mesh import box,pot,rod,palette
from math import pi,cos,sin
palette.extend("36212e 583133 8d463c ba703a d89946 1d414c 236270 3c9489 86cab1 345833 628434 95ae4d a81b43 e74746 f3b19d".split())
category="structure"
theme=["rural","autumn"]
categories={"vine":"vegetation","mat":"vegetation"}


def vine():
    pot(0,0,0,[(0,.416),(.081,.367)],17,6)
    for j in range(5):
        a=j*pi*.4
        x=.43*cos(a)
        y=.43*sin(a)
        rod((0,0,.051),(x,y,.184),.036,25)
        pot(x*.71,y*.71,.133,[(0,.127),(.092,.066)],26,4)
        pot(x,y,.153,[(0,.073),(.106,.101)],30,5)
        pot(x,y,.247,[(0,.048),(.04,.033)],20,4)


def mat():
    box(0,0,.041,1.173,.887,.082,17)
    for j in range(4):
        for i in range(3):
            x,y=(j-1.5)*.26,(i-1)*.264
            pot(x,y,.063,[(0,.191),(.128,.108)],25+(j+i)%3,4)
            if i!=j%3:
                pot(x+.039,y,.161,[(0,.077),(.11,.059)],28+i%2,4)


def harvest():
    box(0,0,.074,2.778,1.432,.148,22)
    for s in [-1,1]:
        box(0,s*.69,.133,2.78,.127,.266,17)
    for i in range(12):
        for j in range(5):
            x=(i-5.5)*.212
            y=(j-2)*.158+.146*sin(i*.85)
            pot(x,y,.131,[(0,.084),(.082,.057)],28+(i+j)%2,5)
    for i in [-1,1]:
        box(.411*i,.536*i,.149,.351,.041,.014,24)


def sluice():
    for s in [-1,1]:
        box(.78*s,0,.986,.217,.301,1.972,17)
        box(.786*s,0,.095,.347,.846,.19,18)
    box(0,0,1.799,1.92,.294,.218,18)
    for i in range(5):
        box(0,0,.332+i*.205,1.452,.124,.198,18+i%2)
    for x in [-.518,.518]:
        box(x,-.08,.749,.081,.094,1.089,5)
    pot(0,0,1.09,[(0,.041),(1.082,.042)],6,7)
    for j in range(8):
        a=j*pi/4
        b=(j+1)*pi/4
        rod((.303*cos(a),.303*sin(a),2.143),(.303*cos(b),.303*sin(b),2.143),.037,28)
    for s in [-1,1]:
        rod((-.214,.214*s,2.143),(.214,-.214*s,2.143),.027,28)


def rakes():
    for s in [-1,1]:
        box(.811*s,0,.677,.114,.123,1.354,17)
        box(.811*s,0,.073,.168,.728,.146,18)
    box(0,0,1.161,1.882,.097,.158,18)
    for j in [-1,0,1]:
        x=j*.506
        rod((x,-.253,.264),(x,-.039,1.846+.094*j),.046,19)
        box(x,-.227,.278,.416,.104,.147,6)
        for i in range(6):
            box(x+(i-2.5)*.068,-.236,.13,.033,.049,.26,7)


def corral():
    pot(0,0,0,[(0,1.013),(.096,1.01)],22,12)
    for i in range(12):
        a=i*pi/6
        b=(i+1)*pi/6
        rod((.927*cos(a),.927*sin(a),.147),(.927*cos(b),.927*sin(b),.147),.122,19+i%2,6)
    for i in range(40):
        a=i*2.401
        r=.111*i**.5
        pot(r*cos(a),r*sin(a),.078,[(0,.106),(.092,.069)],28+i%2,6)


items={
    sluice:("Flood gate","sluice valve",(1.697,1.843,.433),(-3.074,1.828,0,0)),
    harvest:("Flooded strip","floating cranberries",None,(0,1.983,0,0)),
    rakes:("Harvest combs","berry rake stand",(1.687,1.376,.463),(3.262,1.888,0,0)),
    vine:("Bloom runners","pink cranberry flowers",None,(-3.109,-1.956,0,0)),
    mat:("Berry mat","ripe cranberry",None,(-.022,-1.965,0,0)),
    corral:("Floating ring","gathered berries",None,(3.183,-1.969,0,0)),
}
route=[(-4,0),(4,0)]
