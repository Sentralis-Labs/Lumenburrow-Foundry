"""Dayvault. Sun tomb masonry."""
title="Dayvault   /   Sun tomb"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("412532 77412f a65536 c97a41 e6a753 f9cc7d ffeaab 183948 246372 44afac 992f38 d44c35".split())
category="structure"


def medal(x,y,z,r):
    for scale,d,c in [(1,.052,17),(.851,.089,20),(.674,.129,27),(.552,.157,21)]:
        rod((x,y,z),(x,y-d,z),scale*r,c,12)
    for j in range(12):
        a=j*pi/6
        rod((x+.812*r*cos(a),y-.083,z+.812*r*sin(a)),(x+1.226*r*cos(a),y-.083,z+1.226*r*sin(a)),.061*r,22,5)


def pylon():
    for s in [-1,1]:
        x=2.463*s
        loft([[(x+u*w,v*d,z) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]] for z,w,d in [(0,1.481,1.218),(4.819,1.182,.786)]],19)
        box(x,0,.173,3.036,2.519,.346,18)
        box(x,0,4.891,2.644,1.878,.237,17)
        box(x,0,5.092,2.824,2.064,.202,21)
        for i in range(5):
            t=x+(i-2)*.424
            rod((t,-1.211,.457),(t,-.851,4.426),.092,20)
        medal(x,-1.048,2.832,.773)
        for j in range(5):
            box(x+(j-2)*.485,-.969,4.864,.312,.132,.152,24)


def lintel():
    box(0,0,.232,3.386,1.476,.464,18)
    box(0,0,.643,3.472,1.586,.394,24)
    box(0,0,.946,3.798,1.791,.252,21)
    for s in [-1,1]:
        for j in range(5):
            x=s*(.589+.206*j)
            box(x,-.827,.521+j*.034,.164,.183,.464-j*.049,25 if j%2 else 21)
    medal(0,-.777,.544,.424)


def pillar():
    pot(0,0,0,[(0,.813),(.287,.812),(.382,.551),(.648,.458),(3.423,.436),(3.988,.749),(4.114,.748)],20,12)
    for i in range(12):
        a=i*pi/6
        rod((.434*cos(a),.434*sin(a),.52),(.417*cos(a),.417*sin(a),3.512),.092,21,6)
    for z in [.637,3.243]:
        pot(0,0,z,[(0,.527),(.189,.526)],24,12)
    box(0,0,4.158,1.624,1.624,.166,18)


def dais():
    for i in range(4):
        box(0,0,.087+i*.174,3.866-.414*i,2.899-.414*i,.174,19+i%2)
    box(0,0,.748,2.483,1.462,.104,24)
    for i in range(10):
        a=i*pi/5
        rod((.379*cos(a),.379*sin(a),.803),(.654*cos(a),.654*sin(a),.803),.038,21)
    pot(0,0,.788,[(0,.356),(.059,.361)],20,12)

def seal():
    box(0,0,1.694,1.833,.449,3.388,23)
    for i in range(5):
        box(0,-.244,.354+i*.648,1.652,.147,.597,24)
        for s in [-1,1]:
            box(.691*s,-.331,.354+i*.648,.174,.045,.156,20)
    medal(0,-.298,1.694,.596)


def slope():
    for j in range(8):
        y=(j-3.5)*.48
        h=1.241+j*.324
        box(0,y,h/2,.782,.479,h,19+j%2)
        box(0,y,h,.942,.48,.189,21)
        for s in [-1,1]:
            box(.391*s,y,h-.261,.086,.432,.161,24)


items={
    pylon:("Taper gate","sun pylon",None,(0,0,0,0)),
    lintel:("Winged disk","crossbeam",(3.364,.99,1.476),(0,0,3.417,0)),
    pillar:("Reed column","fluted support",(1.065,4.212,1.065),[(-4.97,-1.86,0,0),(4.97,-1.86,0,0)]),
    dais:("Offering steps","burial plinth",None,(0,4.224,0,0)),
    seal:("Sun lock","sealed door",(1.811,3.37,.455),(-2.863,-2.432,0,0)),
    slope:("Sloping return","passage wall",None,(3.029,3.441,0,0)),
}
proxies={"pylon":[proxy(2.463*s,2.591,0,2.979,5.182,2.469) for s in [-1,1]],
         "dais":[proxy(0,.087+i*.174,0,3.866-.414*i,.174,2.899-.414*i) for i in range(4)],
         "slope":[proxy(0,.621+j*.162,(3.5-j)*.48,.782,1.242+j*.324,.48) for j in range(8)]}
route=[(0,3.521),(0,-2.26)]
