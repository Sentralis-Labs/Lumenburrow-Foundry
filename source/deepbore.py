"""Deepbore. Service tunnel for Looprail."""
title="Deepbore   /   Signal block"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("172032 2c3947 475463 6e7e87 a6b3b4 d9dcd5 1e675f 38dfac f7b936 f55c36 9a3939".split())
theme=["urban","modern"]
category="structure"


def arch():
    for s in [-1,1]:
        box(0,3.414*s,.9,3,.268,1.8,18)
        box(0,3.272*s,.897,2.999,.034,.172,22)
        box(0,3.268*s,1.047,2.999,.036,.055,24)
    for j in range(16):
        a,b=j*pi/16,(j+1)*pi/16
        yz=[(r*cos(u),1.8+r*sin(u)) for r,u in [(3.28,a),(3.548,a),(3.548,b),(3.28,b)]]
        loft([[(x,y,z) for y,z in yz] for x in [-1.5,1.5]],18+j%2)
    box(0,0,4.991,2.293,.422,.186,17)
    box(0,0,4.882,1.927,.273,.063,21)


def conduit():
    box(0,0,.079,3,.706,.158,17)
    for s in [-1,1]:
        box(0,.318*s,.214,3,.07,.277,19)
    for j in range(4):
        y=(j-1.5)*.138
        rod((-1.5,y,.222),(1.5,y,.222),.068,22+j,8)
    for s in [-1,1]:
        box(.996*s,0,.371,.104,.719,.068,18)


def refuge():
    box(0,-.375,.332,2.606,2.615,.664,17)
    box(0,.59,1.421,2.997,.194,2.842,18)
    for s in [-1,1]:
        box(1.401*s,-.239,1.421,.192,1.538,2.842,19)
        box(1.403*s,-1.023,1.35,.203,.065,2.69,24)
        for j in range(6):
            box(1.403*s,-1.067,.206+j*.414,.204,.047,.199,16)
    box(0,-.211,2.859,3,1.826,.213,18)
    box(0,.421,1.331,.827,.169,1.263,25)
    box(0,.315,1.36,.697,.075,1.118,26)
    box(0,.263,1.463,.427,.069,.093,21)
    box(0,.266,1.463,.09,.07,.419,21)
    box(0,-.949,2.712,1.36,.217,.123,23)


def walk():
    box(0,0,.319,3,1.11,.638,18)
    box(0,-.431,.659,3,.167,.044,24)
    for j in range(15):
        box((j-7)*.2,.098,.651,.143,.848,.026,19)
    for j in range(3):
        box(j-1,-.492,1.116,.067,.075,1.041,19)
    for z in [1.142,1.624]:
        rod((-1.5,-.492,z),(1.5,-.492,z),.039,24,6)


def vent():
    box(0,0,.711,2.141,.219,1.422,17)
    for s in [-1,1]:
        box(s*1.035,-.123,.711,.095,.127,1.407,19)
        box(0,-.122,.711+s*.662,2.122,.122,.097,19)
    for k in range(10):
        z=.124+k*.129
        loft([[(x,y,h) for y,h in [(-.211,z),(-.097,z+.051),(-.097,z+.088),(-.211,z+.037)]] for x in [-.977,.977]],18+k%2)
    box(0,-.219,.706,.061,.068,1.304,20)


def signal():
    for s in [-1,1]:
        box(0,s*1.729,2.073,.171,.163,4.146,18)
        box(0,s*1.729,.173,.341,.281,.346,24)
        for j in range(4):
            box(0,s*1.729,.531+j*.34,.181,.18,.164,16)
    box(0,0,4.228,.269,3.617,.176,19)
    box(.053,0,4.399,.286,1.941,.463,16)
    for j in range(3):
        y=(j-1)*.53
        rod((.185,y,4.404),(.291,y,4.404),.182,18,10)
        rod((.274,y,4.404),(.317,y,4.404),.129,[26,17,23][j],10)
        box(.284,y,4.611,.393,.442,.049,17)


items={
    arch:("Tunnel ring","segmented lining",None,[(x,0,0,0) for x in [-6,-3,0]]),
    conduit:("Cable trough","power conduit",(3,.36,.691),[(x,-2.396,0,0) for x in [-6,-3,0,3]]),
    refuge:("Emergency recess","first aid",None,(3,4.278,0,0)),
    walk:("Inspection ledge","raised walkway",(3,.664,1.11),[(x,2.391,0,0) for x in [-6,-3,0,3]]),
    vent:("Extraction grille","vent slats",None,(0,3.151,.163,0)),
    signal:("Block signal","light gantry",None,(3,0,0,0)),
}
proxies={"arch":[proxy(0,1.261,s*3.386,3,2.522,.237) for s in [-1,1]],
         "signal":[proxy(0,2.072,s*1.729,.174,4.144,.163) for s in [-1,1]]+[proxy(0,4.228,0,.269,.176,3.617)],
         "refuge":[proxy(0,.332,.375,2.606,.664,2.615),proxy(0,1.42,-.59,2.998,2.84,.194)]+[proxy(s*1.401,1.42,.239,.192,2.84,1.538) for s in [-1,1]]}
route=[(-7,-2.327),(4,-2.327)]
route_height=1.574
