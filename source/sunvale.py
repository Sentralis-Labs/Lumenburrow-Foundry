"""Sunvale. Trained fruit trees, grape rows and harvest equipment."""
from source.mesh import box, pot, rod, palette
from math import cos, sin, pi

palette.extend("3d673f 6d973c a8b943 674475 943d60".split())
title = "Sunvale   /   Orchard row"
category = "agriculture"
sides = (-1,1)


def apple():
    pot(0,0,0,[(0,.29),(.15,.19),(1.31,.11)],1,7)
    for i in sides:
        rod((0,0,.71),(i*.79,0,1.45),.124,1,5)
        pot(i*.70,0,1.16,[(0,.46),(.40,.75),(.92,.60),(1.15,.23)],17,6)
        for j in range(2):
            pot(i*(.45+.41*j),-.652,1.443+.156*(j%2),[(0,.055),(.112,.149),(.239,.076)],10,5)
    pot(0,.05,1.59,[(0,.51),(.59,.81),(1.03,.47)],18,6)


def trellis():
    for i in sides:
        box(i*.94,0,.82,.115,.12,1.64,1)
        box(i*.94,0,1.63,.151,.16,.08,3)
    for h in (.53,1.04,1.46):
        box(0,0,h,1.9,.06,.065,2)
    for j in range(5):
        x = (j-2)*.365
        h = .93+.32*(j%2)
        rod((x-.15,0,.53),(x,0,1.49),.036,1)
        pot(x,0,h+.12,[(0,.16),(.18,.263),(.33,.18)],16+j%3,5)
        for dx,z in [(-.063,.03),(.061,.03),(0,-.115)]:
            pot(x+dx,-.145,h+z,[(0,.061),(.124,.106)],19,4)


def bush():
    for j in range(3):
        a = j*2*pi/3
        x,y=.31*cos(a),.31*sin(a)
        pot(x,y,0,[(0,.15),(.21,.41),(.58,.33),(.74+.075*j,.14)],16+j,6)
        for k in range(4):
            b = a+k*1.42
            pot(x+.345*cos(b),y+.345*sin(b),.34+.115*(k%2),[(0,.048),(.106,.068)],20,4)


def ladder():
    for i in sides:
        rod((i*.41,0,.02),(i*.24,0,2.30),.072,1)
        box(i*.41,0,.067,.137,.15,.134,6)
    for j in range(8):
        box(0,0,.21+j*.277,.82-.043*j,.119,.065,3)
    rod((0,0,2.21),(0,.87,.033),.074,2)
    box(0,.874,.046,.21,.17,.092,6)
    box(0,0,2.21,.60,.163,.11,6)


def press():
    box(0,0,.118,1.22,.83,.236,1)
    for i in sides:
        box(i*.51,0,.944,.16,.19,1.52,2)
        box(i*.51,0,1.55,.18,.203,.17,6)
    box(0,0,1.60,1.34,.235,.155,1)
    pot(0,0,.23,[(0,.37),(.57,.392)],3,12)
    for z in (.30,.663):
        pot(0,0,z,[(0,.401),(.081,.401)],6,12)
    pot(0,0,.795,[(0,.346),(.092,.346)],2,10)
    pot(0,0,.87,[(0,.069),(1.09,.069)],5,8)
    for j in range(6):
        pot(0,0,1+j*.08,[(0,.093),(.029,.093)],6,6)
    rod((-.46,0,1.91),(.46,0,1.91),.052,2,6)
    box(0,-.465,.2,.114,.28,.073,3)


def pannier():
    pot(0,0,0,[(0,.244),(.43,.38)],2,10)
    for j in range(4):
        pot(0,0,.034+j*.112,[(0,.276+.036*j),(.04,.276+.036*j)],3,10)
    pot(0,0,.43,[(0,.315),(.009,.315)],0,10)
    for j in range(8):
        a,b = j*pi/8-.034,(j+1)*pi/8+.034
        rod((.36*cos(a),0,.401+.35*sin(a)),(.36*cos(b),0,.401+.35*sin(b)),.036,1)
    for j in range(5):
        a = j*2*pi/5
        pot(.194*cos(a),.194*sin(a),.402,[(0,.08),(.10,.125),(.193,.066)],9 if j%2 else 13,5)


items = {
    apple: ("Trained apple tree","orchard fruit",(.35,1.41,.35),(-2.25,1.11,0,0)),
    trellis: ("Grapevine trellis","vineyard grapes", (2,.94,.27),(.39,1.74,0,0)),
    bush: ("Bramble patch","berries shrub", (1.14,.63,1.09),(-2.25,-1.11,0,0)),
    ladder: ("Harvest tripod","ladder picking",(.78,1.40,.31),(-.39,-.84,0,0)),
    press: ("Cider press","fruit juice",(1.18,1.69,.82),(2.53,1.08,0,0)),
    pannier: ("Orchard pannier","basket fruit",(.73,.45,.73),(1.74,-1.22,0,0)),
}
route = [(.89,2),(.89,-.94)]
