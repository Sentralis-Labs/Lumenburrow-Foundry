"""Small farm cleaning equipment with open working faces."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["grain","farm","feed"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("35292a 5a4948 837365 a38b70 dbb358 f5dda4 2f4857 547b8d f5bc53 48505a 8b9b99 a73c33".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)

title = "Grain Cleaning and Grading"


def grille():
    for s in sides:
        box(s*.862,0,.317,.164,1.349,.634,H)
        box(0,.588*s,.663,2.051,.126,.17,F)
    box(0,0,.104,1.823,1.14,.208,O)
    for j in range(13):
        box((j-6)*.135,0,.708,.051,1.221,.066,I)
    for j in range(8):
        rod((-.642+.143*j,-.343,.732),(-.477+.132*j,.253,.742),.031,P)
    box(0,.621,.998,2.023,.106,.618,H)
    for s in sides:
        stud(.854*s,-.643,.674,.058)


def rotor():
    # Wire drum with longitudinal bars and three perforation bands.
    for s in sides:
        box(.832*s,0,.088,.244,1.291,.176,O)
        for t in sides:
            rod((s*.832,t*.516,.136),(s*.832,0,1.205),.093,F)
    rod((-1.037,0,1.116),(1.077,0,1.116),.087,I,8)
    for x in (-.682,0,.682):
        rod((x-.041,0,1.116),(x+.041,0,1.116),.56,C,12)
    for i in range(18):
        a=i*pi/9
        y,z=.527*cos(a),1.116+.527*sin(a)
        rod((-.711,y,z),(.713,y,z),.038,B)
    box(0,0,.218,1.582,.904,.276,T)
    box(0,0,.351,1.472,.779,.046,P)
    rod((1.03,0,1.126),(1.03,.182,1.481),.041,C)
    rod((1.02,.182,1.481),(1.285,.182,1.481),.062,H)


def spiral():
    pot(0,0,0,[(0,.655),(.146,.612)],H,10)
    pot(0,0,.117,[(0,.113),(1.914,.113)],I,8)
    def at(i,r):
        a=pi*i/5
        return (r*cos(a),r*sin(a),.261+i*.063)
    for i in range(25):
        rod(at(i,.413),at(i+1,.413),.116,F if i%2 else S,5)
        rod(at(i,.524),at(i+1,.524),.036,C)
        if i%5==0:
            rod(at(i,0),at(i,.411),.059,I)
    pot(0,0,1.81,[(0,.131),(.426,.579)],T,10)
    pot(0,0,2.194,[(0,.552),(.077,.578)],C,10)
    rod(at(25,.413),(0,0,1.926),.09,S)


def stone():
    # Inclined slots carry light grain away from trapped stones.
    box(0,0,.146,1.663,1.452,.292,O)
    for i in range(9):
        x=(i-4)*.174
        rod((x,-.671,.34),(x,.67,1.142),.093,F if i%2 else T,4)
        if i%2:
            pot(x,-.371,.554,[(0,.073),(.106,.102),(.189,.06)],B,6)
    for s in sides:
        box(.758*s,.576,.628,.141,.209,1.142,I)
        rod((.761*s,-.612,.29),(.761*s,.582,1.252),.085,H)
    box(0,.603,1.174,1.823,.234,.243,C)
    box(0,-.653,.374,1.717,.103,.297,S)


def scour():
    # Open front reveals rotary scouring brush and fixed combs.
    pot(0,0,0,[(0,.513),(.231,.509)],O,10)
    pot(0,0,.203,[(0,.413),(.444,.421)],F,10)
    pot(0,0,.584,[(0,.143),(1.246,.126)],H,8)
    for i in range(8):
        z=.697+.121*i
        pot(0,0,z,[(0,.396),(.091,.398)],P if i%2 else T,10)
    for s in sides:
        box(.426*s,.084,1.094,.137,.261,1.195,I)
    pot(0,0,1.631,[(0,.554),(.149,.544)],C,10)
    rod((0,0,1.787),(.447,0,1.787),.059,I)
    pot(.42,0,1.772,[(0,.074),(.284,.062)],H,6)


def magnet():
    box(0,0,.089,1.254,.896,.178,H)
    box(0,.261,.736,1.006,.244,1.199,F)
    for s in sides:
        rod((.449*s,-.284,.143),(.449*s,.269,.819),.063,O)
        box(.272*s,.019,1.116,.172,.191,.743,C)
        box(.272*s,.018,.721,.179,.201,.186,I)
    box(0,.023,1.503,.712,.213,.21,C)
    box(0,-.158,.301,.93,.472,.244,S)
    box(0,-.146,.429,.843,.431,.071,P)
    for i in range(5):
        rod((-.214,-.038,.639),(-.37+i*.031,-.141,.52),.019,D)


def samples():
    pot(0,0,0,[(0,.429),(.171,.442)],O,8)
    box(0,0,.586,.193,.197,.88,F)
    box(0,0,1.016,1.493,.944,.137,H)
    for i in range(4):
        for s in sides:
            x,y=(i-1.5)*.334,.22*s
            pot(x,y,1.061,[(0,.111),(.159,.161)],F,8)
            pot(x,y,1.209,[(0,.133),(.064+.014*i,.036)],(W,P,T,C)[i],7)
        box((i-1.5)*.334,-.47,1.021,.173,.064,.078,W)
    box(0,.399,1.327,1.512,.127,.562,S)
    for i in range(4):
        for j in range(i+1):
            box((i-1.5)*.334+j*.039-.019*i,.331,1.466,.022,.037,.123,W)


def drawers():
    box(0,.034,.736,1.309,.627,1.472,O)
    for i in range(4):
        z=.237+i*.324
        y=-.567+.083*i
        box(0,y+.251,z,1.148,.561,.207,F if i%2 else S)
        box(0,y+.246,z+.097,1.051,.491,.076,(W,P,T,C)[i])
        box(0,y-.041,z,.367,.114,.078,G)
    box(0,.044,1.494,1.413,.772,.13,H)
    for s in sides:
        box(.441*s,.038,1.684,.166,.384,.317,T)
    rod((-.558,0,1.827),(.558,0,1.827),.062,C)


items = {
    grille: ("Straw catch grille","scalping",(1.973,.965,1.309),(-4.5,1.967,0,0)),
    rotor: ("Rotary kernel screen","sieve",(1.792,1.579,1.21),(-1.5,1.967,0,0)),
    spiral: ("Spiral seed separator","round seed",(1.117,2.167,1.117),(1.5,1.967,0,0)),
    stone: ("Sloping stone bed","gravity",(1.718,1.071,1.446),(4.5,1.967,0,0)),
    scour: ("Grain scouring brush","comb",(.956,1.871,.956),(-4.5,-1.967,0,0)),
    magnet: ("Iron debris trap","magnet",(1.137,1.493,.724),(-1.5,-1.967,0,0)),
    samples: ("Grade sample stand","comparison",(1.237,1.36,.862),(1.5,-1.967,0,0)),
    drawers: ("Grading drawers","sorting",(1.312,1.526,1.054),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
