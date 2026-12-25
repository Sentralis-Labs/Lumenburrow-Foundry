"""Cozy Jam Kitchen. Mint enamel and soft copper cookware."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("482835 794139 a45a43 c17d4c e3ac6b ffdb93 fff1cc a33554 da545e f88962 ffb976 ffcccc 2b6156 52955e 9abc58 75ccb0".split())
theme=["cozy","peach","orchard"]


def plum(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*2*pi/n),y+d*r*sin(i*2*pi/n),z+h*t) for i in range(n)] for r,t in [(.39,0),(1,.49),(.76,.88),(.29,1)]],c)


def leaves(x,y,z,r):
    for s in (-1,1):
        rod((x,y,z),(x+.781*r*s,y,z+.538*r),.302*r,29 if s<0 else 30,6)


title="Cozy Jam Kitchen"
category="furniture"
categories={"cupboard":"structure"}


def jar(x,y,z,r,c):
    pot(x,y,z,[(0,.815*r),(.28*r,r),(1.31*r,r),(1.64*r,.796*r)],c,8)
    pot(x,y,z+1.573*r,[(0,.951*r),(.355*r,.892*r)],22,8)
    box(x,y-.944*r,z+.864*r,1.051*r,.139*r,.522*r,21)


def kettle():
    pot(0,0,0,[(0,.511),(.117,.572),(.322,.434)],28,10)
    pot(0,0,.292,[(0,.428),(.189,.683),(.504,.704),(.547,.746),(.611,.719)],19,12)
    pot(0,0,.887,[(0,.674),(.025,.681)],24,12)
    for s in (-1,1):
        rod((.641*s,0,.793),(.934*s,0,.864),.089,17,6)
    rod((-.24,0,.891),(.248,.056,1.637),.049,20,7)
    plum(.248,.056,1.587,.073,.071,.147,18)
    leaves(0,-.696,.579,.168)


def cooling():
    for s in (-1,1):
        for t in (-1,1):
            pot(s*.832,t*.321,0,[(0,.08),(.174,.102),(.827,.069)],28,6)
        box(0,.327*s,.277,1.743,.087,.11,31)
    box(0,0,.839,2.051,.893,.122,20)
    for i in range(6):
        box(-.514,(i-2.5)*.114,.916,.826,.074,.052,17)
    for x in (-.719,-.322):
        jar(x,0,.941,.154,24)


def cupboard():
    box(0,.231,.947,1.384,.094,1.893,28)
    for s in (-1,1):
        box(.673*s,0,.911,.108,.539,1.822,31)
    for i in range(4):
        box(0,0,.161+i*.551,1.432,.611,.107,20)
    for j in range(3):
        for i in (-1,0,1):
            jar(i*.388,-.018,.211+j*.551,.163,23+(i+j)%4)
    rod((-.679,0,1.828),(.679,0,1.828),.143,28,8)
    leaves(0,-.118,1.803,.204)


def sink():
    pot(0,0,0,[(0,.486),(.19,.496),(.636,.292),(.757,.653),(.931,.714)],31,12)
    pot(0,0,.917,[(0,.623),(.021,.61)],28,10)
    rod((0,.557,.805),(0,.557,1.431),.054,19,8)
    rod((0,.574,1.411),(0,.163,1.411),.06,19,8)
    rod((0,.175,1.411),(0,.175,1.293),.062,20,8)
    for i in range(3):
        plum(.328*cos(i*2*pi/3),.332*sin(i*2*pi/3),.911,.151,.147,.245,24+i,7)


def roller():
    box(0,0,.059,.614,.408,.118,18)
    for s in (-1,1):
        box(.258*s,.061,.202,.073,.191,.337,28)
    rod((-.371,.063,.311),(.351,.063,.311),.054,17,8)
    rod((-.214,.063,.311),(.214,.063,.311),.191,22,12)
    box(0,-.129,.183,.411,.033,.267,21)
    leaves(0,-.151,.131,.107)


def sample():
    pot(0,0,0,[(0,.131),(.093,.183),(.265,.165),(.316,.134)],25,12)
    pot(0,0,.297,[(0,.184),(.047,.192),(.117,.071)],22,10)
    plum(0,0,.389,.068,.065,.094,24)
    leaves(0,-.149,.128,.091)


items={
    kettle:("Copper jam kettle","stirring paddle",(1.336,.908,1.317),(-3.392,1.967,0,0)),
    cooling:("Cooling table","slatted rack",(2.046,.9,.882),(.667,1.885,0,0)),
    cupboard:("Preserve cupboard","nine jars",(1.446,1.973,.611),(-2.999,-1.769,0,0)),
    sink:("Fruit wash stand","copper tap",(1.266,.946,1.222),(2.785,-1.973,0,0)),
    roller:("Label roller","leaf stamp",None,(.918,1.885,.9,0)),
    sample:("Peach sample pot","flower knob",None,(1.453,1.885,.9,0)),
}
route=[(-5.336,0),(5.074,0)]
