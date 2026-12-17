"""Flaxfen. Blue flax and retting equipment."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Flaxfen   /   Linen harvest"
palette.extend("553739 84523c a86e40 ce9651 e8be6e ffe2a5 657640 94ac53 4857ad 808eeb bbcefc 418388".split())


categories={"bloom":"vegetation","ripe":"vegetation"}


def bloom():
    for j in range(3):
        a=j*2.094
        x,y=.218*cos(a),.218*sin(a)
        h=.716+.117*j
        pot(x,y,0,[(0,.022),(h,.012)],22,4)
        for k in range(5):
            b=k*1.2566
            pot(x+.049*cos(b),y+.049*sin(b),h-.017+.002*k,[(0,.044),(.029,.049)],25+j%2,4)
        pot(x,y,h-.021,[(0,.033),(.042,.031)],21,4)
        rod((x,y,.313),(x*1.442,y*1.442,.563),.034,23,3)


def ripe():
    for j in range(4):
        x=.117*(j-1.5)
        y=.086*(-1)**j
        h=.68+.14*cos(j*1.6)
        pot(x,y,0,[(0,.024),(h,.013)],19,3)
        for s in (-1,1):
            rod((x,y,h-.174),(x+.056*s,y+.061*s,h),.014,20,3)
            pot(x+.056*s,y+.061*s,h-.009,[(0,.02),(.064,.056),(.116,.008)],18+j%3,4)


def comb():
    for s in [-1,1]:
        box(.451*s,0,.333,.142,.523,.666,17)
    box(0,0,.646,1.277,.574,.161,18)
    for j in range(16):
        pot((j-7.5)*.066,0,.722,[(0,.024),(.168,.016),(.294,.004)],16,5)
    box(0,.151,.767,1.238,.113,.114,17)


def pit():
    box(0,0,.14,2.643,1.821,.28,16)
    for s in [-1,1]:
        box(s*1.263,0,.362,.144,1.844,.341,17)
        box(0,s*.844,.362,2.392,.156,.341,17)
    box(0,0,.371,2.415,1.544,.182,27)
    for j in range(4):
        y=(j-1.5)*.351
        for i in range(6):
            rod((-.966+.054*cos(i),y+.045*(i-3),.46),(.977+.033*sin(i),y+.045*(i-3),.46),.032,19+i%2,5)
    for s in [-1,1]:
        box(s*.507,0,.541,.16,1.644,.12,17)
        box(s*.507,0,.682,.33,.387,.166,16)


def stook():
    for j in range(7):
        a=j*2*pi/7
        x,y=.431*cos(a),.431*sin(a)
        loft([[(x*k+r*cos(i*pi/4),y*k+r*sin(i*pi/4),h) for i in range(8)]
              for h,k,r in [(0,1,.153),(.884,.323,.078),(1.376,.661,.12)]],19+j%3)
        for i in [-1,0,1]:
            pot(x*.63+i*.069,y*.63,1.352,[(0,.048),(.12,.057),(.238-.052*abs(i),.026)],18+j%2,5)
    pot(0,0,.808,[(0,.263),(.081,.236),(.167,.26)],17,10)


def sled():
    for s in [-1,1]:
        y=s*.493
        box(0,y,.086,1.773,.128,.172,17)
        rod((-.858,y,.081),(-1.228,y,.351),.083,17,6)
        for x in [-.762,.754]:
            rod((x,y,.156),(x*1.24,y,.91),.048,18,6)
    for j in range(8):
        box((j-3.5)*.219,0,.231,.201,1.18,.129,18+j%2)
    rod((-1.213,-.49,.338),(-1.213,.49,.338),.067,17,6)
    for j in range(3):
        y=(j-1)*.347
        rod((-.759,y,.466),(.743,y,.466),.177,20+j%2,10)
        for s in (-1,1):
            rod((.414*s,y,.466),(.322*s,y,.466),.194,17,10)


items={
    bloom:("Blue flax","flowering stems",None,[(-1.214+i*.553,-1.861+j*.488,0,0) for i in [-3,-2,-1,0] for j in [0,1]]),
    ripe:("Seed flax","ripe bolls",None,[(-1.203+i*.55,-.836,0,0) for i in [-3,-2,-1,0]]),
    comb:("Ripple comb","seed stripping",(1.16,.825,.528),(1.446,.129,0,0)),
    pit:("Retting pit","soak weights",(2.623,.529,1.808),(-2.039,1.154,0,0)),
    stook:("Drying stook","sheaf stand",(.768,1.362,.824),(1.74,1.771,0,0)),
    sled:("Bundle sled","haul runners",(1.845,.736,1.117),(2.016,-1.442,0,0)),
}
route=[(0,2.341),(0,-2.57)]
