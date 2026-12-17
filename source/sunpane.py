"""Sunpane. Conservatory for the citrus harvest."""
title="Sunpane   /   Estate orangery"
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("25303c 245059 2d746f 6baa97 85bdc2 c6e5cb ffedc8 e9bd7c c67e4b 9b4936 643d37 4c793c".split())
category="structure"
theme=["rural","garden"]


def window():
    box(0,0,.482,3,.341,.964,24)
    for j in range(3):
        for k in range(4):
            box((k-1.5)*.726,-.168,.155+j*.307,.699,.042,.275,25)
    box(0,0,.973,3,.433,.157,22)
    for s in [-1,1]:
        box(s*1.399,0,2.479,.191,.286,2.92,22)
        for z in [1.194,3.747]:
            box(s*1.399,0,z,.199,.338,.204,23)
    for j in range(5):
        box((j-2)*.627,0,2.489,.063,.164,2.919,17)
    for j in range(4):
        for k in range(3):
            x,y=(j-1.5)*.627,1.535+.933*k
            box(x,0,y,.571,.082,.88,20+(j+k)%2)
            rod((x-.224,-.052,y+.105),(x+.039,-.052,y+.383),.022,22)
    for z in [1.065,2,2.933,3.865]:
        box(0,0,z,2.618,.186,.067,17)
    box(0,0,3.929,3,.39,.142,18)


def roof():
    for s in [-1,1]:
        for j in range(5):
            x=(j-2)*.71
            rod((x,s*3.064,.074),(x,s*.345,1.507),.082,17)
        for j in range(4):
            a=(j-2)*.71
            for k in range(3):
                t=.342+.907*k
                z=1.513-.478*k
                profile=[(s*t,z),(s*(t+.907),z-.478),(s*(t+.907),z-.41),(s*t,z+.068)]
                loft([[(x,y,h) for y,h in profile[::s]] for x in [a,a+.71]],20+(k+j)%2)
        for k in range(4):
            box(0,s*(.342+k*.907),1.539-k*.478,3,.081,.112,18)
        box(0,s*3.093,.073,3,.172,.146,17)


def pediment():
    for s in [-1,1]:
        rod((0,s*3.079,4.016),(0,0,5.63),.117,17)
        box(0,s*2.95,2,.29,.192,4,22)
        for j in range(5):
            box(0,s*(.276+j*.557),4.755-.145*j,.104,.541,1.512-.29*j,20)
    box(0,0,3.964,.326,6.046,.192,18)


def shutter():
    pediment()
    box(0,0,1.961,.218,5.891,3.922,22)
    for y in [-1.488,0,1.488]:
        box(.124,y,2.081,.102,1.263,2.451,17)
        for j in range(11):
            box(.193,y,1.028+.209*j,.126,1.129,.147,18+j%2)


def entry():
    pediment()
    for s in [-1,1]:
        box(0,s*1.994,1.96,.209,1.861,3.92,22)
        box(.119,s*1.994,2.017,.101,1.266,2.416,17)
        for j in range(3):
            box(.18,s*1.994,1.27+j*.747,.046,1.105,.663,20)
        box(0,s*1.036,1.194,.414,.191,2.388,24)
    for j in range(12):
        a,b=j*pi/12,(j+1)*pi/12
        yz=[(r*cos(t),2.384+r*sin(t)) for r,t in [(.941,a),(1.148,a),(1.148,b),(.941,b)]]
        loft([[(x,y,z) for y,z in yz] for x in [-.196,.196]],24+j%2)
    box(0,0,3.709,.241,2.196,.423,22)


def ridge():
    for s in [-1,1]:
        for j in range(5):
            box((j-2)*.704,.341*s,.283,.074,.078,.566,17)
        box(0,s*.341,.069,3,.132,.138,17)
        for j in range(3):
            box(0,s*.348,.18+j*.136,3,.134,.079,18)
    box(0,0,.593,3,1.063,.144,17)
    for j in range(6):
        pot((j-2.5)*.5,0,.663,[(0,.115),(.124,.089),(.279,.018)],23,6)


def bed():
    box(0,0,.319,2.718,.872,.614,26)
    for s in [-1,1]:
        box(0,.472*s,.348,2.927,.124,.696,24)
        box(1.38*s,0,.348,.122,.901,.696,24)
        for j in range(9):
            box((j-4)*.314,.541*s,.344,.281,.053,.413,17+j%2)
        box(0,.484*s,.709,2.978,.183,.132,22)
        box(1.398*s,0,.708,.181,.804,.133,22)


items={
    window:("Citrus window","glazing bay",(3,4,.33),[(x,s*3,0,0 if s<0 else 180) for x in [-3,0,3] for s in [-1,1]]),
    roof:("Glass slope","skylight panels",None,[(x,0,4,0) for x in [-3,0,3]]),
    shutter:("Shutter wall","louver end",(.29,4,5.931),(-4.5,0,0,180)),
    entry:("Arch entrance","terracotta portal",None,(4.5,0,0,0)),
    ridge:("Vent crown","roof louver",None,[(x,0,5.48,0) for x in [-3,0,3]]),
    bed:("Tiled bed","planter trough",(2.954,.762,1.103),[(x,s*2.146,0,0) for x in [-2.714,1.137] for s in [-1,1]])
}
proxies={"entry":[proxy(0,1.96,s*1.969,.341,3.92,2.055) for s in [-1,1]]+[proxy(0,3.673,0,.29,1.102,1.87)]}
route=[(5.75,0),(-3.988,0)]
