"""Kitespur ridge wind pump. Ground referenced components."""
from math import sin,cos,tau
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
title="Kitespur   /   Wind pump"
theme=["rural","fantasy"]
category="structure"
palette.extend("372d32 66433a 925932 b57945 e5b667 224458 397480 7ca396 c9653e fde5af 6d6261 998a78".split())
sides=(-1,1)


def pump():
    for s in sides:
        for t in sides:
            rod((s*.807,t*.807,.029),(s*.291,t*.291,4.39),.137,17,4)
            box(.8*s,.8*t,.094,.313,.313,.188,21)
        for j in range(3):
            w=.8-j*.171
            z=.192+j*1.419
            rod((-s*w,-w,z),(s*(w-.17),.17-w,z+1.419),.066,19)
            rod((w,-s*w,z),(w-.17,s*(w-.17),z+1.419),.066,19)
            rod((-s*w,w,z),(s*(w-.17),w-.17,z+1.419),.066,19)
            rod((-w,-s*w,z),(.17-w,s*(w-.17),z+1.419),.066,19)
    box(0,0,4.357,.907,.891,.241,18)
    pot(0,0,0,[(0,.335),(.228,.335),(.353,.193),(4.49,.193)],22,8)
    rod((0,-1.437,4.493),(0,.677,4.493),.149,21,10)


def vane():
    for j in range(8):
        a=tau*j/8
        def blade(r,t,y):
            return (r*sin(a)+t*cos(a),y,1.66+r*cos(a)-t*sin(a))
        rod(blade(.08,0,0),blade(1.58,0,0),.056,18)
        loft([[blade(r,t,y) for r,t in [(.531,-.09),(1.66,-.095),(1.66,.438),(.531,.081)]]
              for y in (-.041,.041)],25 if j%2 else 24)
        rod(blade(1.18,-.102,-.048),blade(1.18,.297,-.048),.039,20)
    rod((0,-.252,1.66),(0,.21,1.66),.309,22,12)
    rod((0,-.312,1.66),(0,-.248,1.66),.164,20,8)


def platform():
    for s in sides:
        for t in sides:
            box(s*.941,t*.479,.704,.155,.155,1.408,17)
        box(0,.48*s,.617,2.136,.124,.186,18)
        box(.941*s,0,1.375,.149,1.134,.141,19)
    for j in range(11):
        box((j-5)*.193,0,.756,.187,1.096,.121,19+j%2)
    box(0,.479,1.375,1.976,.147,.143,18)
    for j in range(3):
        box(0,-.628-j*.228,.614-j*.21,.96,.251,.128,18)
    for s in sides:
        rod((s*.386,-1.122,.078),(s*.386,-.421,.689),.107,17)


def gears():
    box(0,0,.078,1.594,.767,.156,17)
    for x,r,n in [(-.317,.402,12),(.413,.239,8)]:
        box(x,.161,.481,.219,.235,.833,18)
        rod((x,-.316,.616),(x,.321,.616),.122,21,8)
        rod((x,-.226,.616),(x,-.058,.616),r,22,n)
        for j in range(n):
            a=(j+(.5 if n==8 else 0))*tau/n
            rod((x+r*.91*cos(a),-.141,.616+r*.91*sin(a)),
                (x+(r+.082)*cos(a),-.141,.616+(r+.082)*sin(a)),.082,20)
        rod((x,-.339,.616),(x,-.308,.616),.087,24,6)


def tank():
    pot(0,0,0,[(0,.844),(.154,.914),(1.487,.914),(1.571,.781)],18,12)
    for j in range(12):
        a=j*tau/12
        rod((.889*cos(a),.889*sin(a),.13),(.889*cos(a),.889*sin(a),1.524),.06,19,5)
    for z in (.182,.863,1.381):
        pot(0,0,z,[(0,.974),(.103,.974)],21)
    pot(0,0,1.533,[(0,1.019),(.158,1.019),(.541,.219),(.68,.142)],22)
    rod((0,-.851,.561),(0,-1.25,.561),.097,21,8)
    pot(0,-1.233,.374,[(0,.104),(.207,.104)],20,8)


def base():
    box(0,0,.133,2.731,2.742,.266,26)
    for j in range(3):
        for k in range(3):
            box((j-1)*.891,(k-1)*.891,.357,.879,.879,.204,26+(j+k)%2)


items={
    pump:("Braced pump","truss piston",(1.684,4.477,1.684),(0,.627,.459,0)),
    vane:("Striped rotor","wind sails",None,(0,-.622,3.292,0)),
    platform:("Inspection deck","steps landing",None,(2.927,-1.026,0,0)),
    gears:("Drive gears","paired pinions",(1.543,1.049,.754),(-2.939,-1.043,0,8)),
    tank:("Storage tank","cistern tap",(1.848,2.113,1.848),(3.137,1.465,0,0)),
    base:("Stone foundation","masonry pad",(2.721,.459,2.729),(0,.627,0,0)),
}
proxies={"platform":[proxy(0,.405,0,2.097,.81,1.109)]+
         [proxy(0,.343-j*.105,.628+j*.228,.96,.686-j*.21,.22) for j in range(3)]}
route=[(-3.393,2.729),(3.913,2.729)]
