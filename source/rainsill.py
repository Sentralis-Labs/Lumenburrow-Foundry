"""Rainsill. A street rain garden with a stepped kerb."""
title="Rainsill   /   Street planting"
from source.mesh import box,pot,rod,loft,palette
from math import pi,cos,sin
palette.extend("292635 503637 785041 9c6b4b b35725 d17e22 e8a222 f7c531 f9e068 f7ef9e 364252 506373 84949b a4b1ae 366966 779544".split())
theme=["urban","autumn"]

category="structure"
from source.collision import box as proxy


def inlet():
    box(0,0,.036,2,.472,.072,26)
    for s in [-1,1]:
        box(s*.695,0,.182,.61,.472,.22,28)
        box(s*.695,0,.312,.61,.481,.04,29)
        box(s*.576,-.24,.202,.185,.02,.052,22)
    for i in range(6):
        box((i-2.5)*.132,0,.092,.039,.461,.04,27)


def basin():
    box(0,0,.054,2,2,.108,26)
    for s in [-1,1]:
        box(s*.897,0,.154,.206,2,.118,28)
    box(0,0,.122,1.588,1.984,.029,30)
    for i in range(19):
        a=i*2.397
        r=.181+i*.032
        x,y=r*cos(a),r*sin(a)
        pot(x,y,.113,[(0,.148),(.079,.167),(.124+i%4*.023,.091)],26+i%4,7)
    for j in range(3):
        x,y=.43*(j-1),.678*(-1)**j
        for i in range(5):
            a=i*2*pi/5
            rod((x,y,.112),(x+.169*cos(a),y+.167*sin(a),.447+.064*(i%3)),.046,31 if i%2 else 23)


def drain():
    box(0,0,.236,.924,.921,.472,28)
    box(0,0,.509,.773,.758,.093,26)
    for j in range(9):
        box((j-4)*.083,0,.572,.039,.754,.033,27)
    for s in [-1,1]:
        box(0,s*.464,.306,.717,.026,.131,26)
        for i in range(7):
            box((i-3)*.096,s*.481,.303,.029,.027,.126,27)
        box(s*.432,0,.495,.074,.841,.052,29)


def grate():
    for s in [-1,1]:
        box(0,s*.489,.109,2,.116,.218,26)
        box(s*.947,0,.109,.106,.856,.218,27)
    for i in range(17):
        box((i-8)*.104,0,.17,.061,.916,.066,28)
    for x in [-.781,.781]:
        box(x,0,.211,.084,.981,.016,22)

def gauge():
    pot(0,0,0,[(0,.257),(.114,.239),(.173,.085),(1.313,.057)],27,10)
    box(0,-.111,.849,.174,.091,1.08,29)
    for j in range(13):
        box(-.021,-.163,.383+j*.076,.116 if j%3==0 else .064,.016,.024,26)
    pot(0,0,1.274,[(0,.142),(.324,.142),(.439,.248)],30,12)
    pot(0,0,1.699,[(0,.257),(.051,.257)],22,12)
    pot(0,0,1.75,[(0,.219),(.006,.219)],26,12)


def seat():
    box(0,0,.166,2,.641,.332,28)
    for x in [-.813,0,.813]:
        box(x,0,.371,.113,.697,.078,26)
    for j in range(5):
        box(0,(j-2)*.142,.447,1.984,.129,.074,18+j%2)
    for x in [-.739,.739]:
        box(x,0,.568,.055,.502,.04,27)
        for s in [-1,1]:
            box(x,s*.231,.518,.055,.046,.116,27)


items={
    inlet:("Inlet curb","street runoff",None,(-3.048,-1.956,0,0)),
    basin:("Stone bed","planted basin",(2,.206,2),(-3.048,1.731,0,0)),
    drain:("Overflow slot","flood bypass",(.924,.588,.921),(3.048,-1.956,0,0)),
    grate:("Step grate","metal slats",(2,.219,1.094),(0,-1.956,0,0)),
    gauge:("Rain gauge","measuring funnel",(.211,1.722,.312),(0,1.731,0,0)),
    seat:("Seat wall","timber slats",(2,.482,.683),(3.048,1.731,0,0)),
}
proxies={"inlet":[proxy(s*.695,.166,0,.61,.332,.472) for s in [-1,1]]+[proxy(0,.056,0,.78,.112,.472)]}
route=[(-4,0),(4,0)]
