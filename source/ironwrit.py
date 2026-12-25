"""Castle Prison Gallery. Three metre bays and a central passage."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("1b1a2b 2e3043 454859 625e69 7a777b 999393 afaa9a 553031 864639 b56b41 db9950 e7c584 415568 6c93a1 cc5433 ffd455".split())
theme=["medieval","castle","dungeon"]
title="Castle Prison Gallery"
category="structure"


def jambs():
    for s in (-1,1):
        for j in range(6):
            box(s*1.286,0,.231+j*.462,.428,.482,.462,18+(j+int(s))%3)
        box(s*1.277,0,.164,.446,.571,.328,17)
    box(0,0,2.664,2.262,.483,.311,19)


def bars():
    jambs()
    box(0,0,.122,2.216,.354,.244,18)
    for x in range(-4,5):
        rod((.229*x,0,.172),(.229*x,0,2.548),.042,16,6)
    for z in (.405,1.51,2.289):
        box(0,-.048,z,2.171,.065,.091,17)
    box(.687,-.106,1.487,.243,.116,.272,28)
    box(.687,-.17,1.526,.062,.021,.076,16)
    box(.687,-.172,1.456,.029,.021,.089,16)


def arch():
    jambs()
    for s in (-1,1):
        box(s*.983,0,1.051,.219,.402,2.102,21)
        box(s*.983,0,2.021,.322,.517,.154,22)
        for i in range(4):
            def p(j,r):
                a=pi*j/8
                return s*r*cos(a),2.088+r*sin(a)*.556
            loft([[(x,y,z) for x,z in (p(i,.822),p(i,1.116),p(i+1,1.116),p(i+1,.822))]
                  for y in (.283*s,-.283*s)],19+i%3)
    box(0,-.025,2.571,.259,.621,.333,22)


def window():
    jambs()
    box(0,0,.937,2.149,.361,1.874,19)
    box(0,-.032,1.832,2.206,.501,.142,21)
    for s in (-1,1):
        box(s*.874,0,2.204,.421,.361,.673,20)
    for i in range(-2,3):
        box(i*.248,0,2.194,.071,.083,.709,16)
    for j in range(4):
        for i in range(3):
            box((i-1)*.704,-.183,.217+j*.438,.692,.053,.426,18+(i+j)%3)


def chain():
    jambs()
    box(0,0,1.303,2.177,.369,2.606,18)
    for j in range(5):
        for k in range(3):
            box((k-1)*.711,-.184,.246+j*.495,.698,.082,.472,18+(j+k)%3)
    for s in (-1,1):
        box(.704*s,-.273,1.842,.232,.131,.248,17)
    def p(i):
        return (.704*i/7,-.343,1.264+.578*(i/7)**2)
    for i in range(-7,7):
        rod(p(i),p(i+1),.048,16+i%2)
    for i in range(-6,7,2):
        box(*p(i),.072,.139,.119,28)


def drain():
    box(0,0,.04,3,3,.08,17)
    for s in (-1,1):
        for j in range(4):
            for i in range(3):
                box(s*(.393+.44*i),(j-1.5)*.75,.096,.436,.741,.058,18+(i+j)%3)
    for i in range(15):
        box(0,(i-7)/5,.099,.372,.06,.052,16)


def partition():
    box(0,0,.161,3,.504,.322,18)
    for i in (-1,0,1):
        box(1.405*i,0,1.396,.19,.27,2.244,23)
    for s in (-1,1):
        for i in range(5):
            box(s*(.215+.243*i),0,.767,.239,.104,.931,24+i%2)
            box(s*(.215+.243*i),0,1.851,.058,.083,1.289,16)
        rod((1.323*s,-.073,.368),(.102*s,-.073,1.199),.074,23)
    for z in (.389,1.247,2.468):
        box(0,0,z,2.904,.197,.138,23)


items={
    bars:("Locked grille","iron lock",(3,2.82,.555),(-3,-3.25,.125,0)),
    arch:("Passage arch","stone voussoirs",None,(0,-3.25,.125,0)),
    window:("High window","five bars",(3,2.82,.555),(3,3.25,.125,0)),
    chain:("Chain wall","iron swags",(3,2.82,.587),(-3,3.25,.125,0)),
    drain:("Drain floor","grated channel",(3,.125,3),[(x,y,0,0) for x in (-3,0,3) for y in (-1.5,1.5)]),
    partition:("Guard partition","oak pales",(3,2.537,.504),(3,-3.25,.125,0)),
}
proxies={"arch":[proxy(s*1.172,1.028,0,.656,2.056,.532) for s in (-1,1)]+[proxy(0,2.421,0,1.712,.731,.605)]}
route_height=1.053
route=[(0,4.893),(0,-2.502)]
