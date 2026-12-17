"""Miststep. Mineral springs below ground."""
title="Miststep   /   Travertine hall"
from source.mesh import pot,rod,box,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("20263b 36364b 565265 806462 b88460 d99e61 e9bf8d f9deb5 f7f3d6 103e58 156771 29a298 5cd2c4 9aebd3 ec7545".split())
category="structure"
theme=["cave","fantasy"]
floor=.327


def spring(x,y,r,h):
    pot(x,y,0,[(0,r*.844),(h*.418,r*.96),(h*.732,r*.917),(h*.81,r)],20,11)
    pot(x,y,h*.776,[(0,r*.986),(.124*h,r*1.03),(.217*h,r*.948),(.214*h,r*.831),(.058*h,r*.79)],23,11)
    pot(x,y,h*.823,[(0,r*.839),(.115*h,r*.839)],27,11)
    for j in range(3):
        u=x+r*.38*cos(j*2.1)
        v=y+r*.41*sin(j*2.1)
        pot(u,v,h*.926,[(0,r*.111),(.027*h,r*.143)],28,8)
        pot(u,v,h*.936,[(0,r*.093),(.024*h,r*.083)],27,7)


def pools():
    spring(.217,.559,1.142,1.286)
    spring(-.684,-.342,.866,.794)
    spring(.568,-.791,.912,.611)
    for s in [-1,1]:
        for j in range(4):
            x=.216+s*(.417+.079*j)
            y=-.119-.326*j
            rod((x,y,.03),(x+.076,y,.342+j*.046),.128,21+j%3,6)


def chimney():
    pot(0,0,0,[(0,.804),(.341,.693),(.711,.456),(.997,.544),(1.178,.313),(1.637,.373),(1.881,.251)],19,9)
    pot(0,0,1.794,[(0,.258),(.239,.316),(.297,.188),(.181,.152)],22,9)
    pot(0,0,1.941,[(0,.141),(.097,.166)],16,9)
    for j in range(4):
        a=j*1.514
        x=.674*cos(a)
        y=.674*sin(a)
        z=1.213+j*.242
        rod((0,0,.627),(x,y,z-.267),.218,20+j%2,7)
        pot(x,y,z-.389,[(0,.197),(.337,.193),(.406,.267)],22,7)
        pot(x,y,z,[(0,.182),(.046,.167)],16,7)
    for j in range(3):
        pot(0,0,.943+j*.224,[(0,.552-j*.091),(.071,.534-j*.086)],21+j,9)


def crossing():
    for i in range(6):
        y=.5*(i-2.5)
        box(0,y,.119,1.644,.492,.238,18)
        box(0,y,floor-.065,1.817,.498,.13,21+i%3)
        for s in [-1,1]:
            box(s*.838,y,.379,.152,.469,.159,20)
    for s in [-1,1]:
        for i in range(3):
            y=1.27*(i-1)
            pot(.857*s,y,.386,[(0,.123),(.368,.091),(.467,.147)],19,6)
            pot(.857*s,y,.838,[(0,.144),(.137,.092)],29,6)

def curtain():
    for j in range(8):
        x=(j-3.5)*.367
        z=2.718+.269*sin(j*1.779)
        y=.279*cos(j*.927)
        r=.423+.076*sin(j*2.666)
        pot(x,y,0,[(0,r),(.687,r*.631),(z*.733,r*.683),(z,r),(z+.291,r*.501)],18+j%3,6)
        for i in range(2):
            pot(x+.083*i,y-r*.533,z-.618+i*.239,[(0,.119),(.588,.089),(.781,.043)],21+i+j%2,5)
        pot(x,y-r*.751,.23+j%4*.219,[(0,.041),(.721,.118),(1.061,.179),(1.32,.113)],22+j%2,5)


def pearls():
    pot(0,0,0,[(0,.848),(.166,.889),(.349,.726),(.318,.594),(.231,.473)],21,12)
    pot(0,0,.219,[(0,.583),(.043,.584)],26,12)
    for j in range(10):
        a=j*2.4
        r=.093+j*.043
        pot(r*cos(a),r*sin(a),.241,[(0,.086),(.114,.151),(.206,.088)],23+j%2,7)


def lip():
    for j in range(7):
        x=(j-3)*.403
        y=.084*cos(j*1.532)
        pot(x,y,0,[(0,.378),(.221,.327),(.633,.281),(.919,.336)],20+j%3,6)
        pot(x,y,.871+.026*(j%3),[(0,.36),(.159,.391)],23,7)
    for j in range(3):
        x=(j-1)*.548
        y=.084*cos((j+2)*1.532)
        rod((x,y-.268,.994),(x,-.533,.087),.159,27+j%2,6)
        pot(x,-.562,0,[(0,.298),(.108,.268)],28,7)


items={
    pools:("Warm terraces","travertine pools",(2.391,.744,2.27),(-2.645,-.841,0,0)),
    chimney:("Branching vent","steam chimney",(1.152,1.65,1.172),(2.11,.441,0,-6)),
    crossing:("Mineral causeway","pool passage",None,[(0,-1.5,0,0),(0,1.5,0,0)]),
    curtain:("Silica folds","stone drape",(3.092,2.512,.708),(-2.831,1.841,0,10)),
    pearls:("Cave pearls","shallow nest",(1.351,.341,1.357),(2.337,-1.628,0,0)),
    lip:("Cascade rim","water spill",(2.977,.887,.541),(2.811,2.386,0,-6)),
}
proxies={"crossing":[proxy(0,floor/2,0,1.818,floor,3)]+[proxy(.838*s,.408,0,.146,.141,3) for s in [-1,1]]}
route_height=floor+.914
route=[(0,2.864),(0,-2.873)]
