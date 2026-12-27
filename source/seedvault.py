"""Arcane Seed Library Storage. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["enchanted","seeds","botanical"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("2d1932 502647 824660 ab7048 e7a24c f7df96 13463e 2c8667 f9bb3c 6f4937 91ce89 ab5038".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def pod(x,y,z,r,c=P):
    pot(x,y,z,[(0,.31*r),(.76*r,r),(1.51*r,.82*r),(2.34*r,.127*r)],c,7)


def leaf(x,y,z,s,r):
    loft([[(x+s*u+v,y+t,h+z) for v,t in [(-d,0),(0,-d),(d,0),(0,d)]]
          for h,u,d in [(0,0,.019),(.42*r,.55*r,.195*r),(.95*r,.863*r,.01)]],F if s<0 else B)


def knot(x,y,z,r):
    bend([(x,y,z),(x+r,y,z+r*.778),(x,y,z+1.456*r),
              (x-r,y,z+.778*r),(x,y,z)],.023,T)

title = "Arcane Seed Library Storage"

def crown():
    pot(0,0,0,[(0,.423),(.138,.467)],O,8)
    pot(0,0,.131,[(0,.11),(1.892,.083)],T,8)
    for j in range(3):
        r=.674-j*.138
        z=.436+j*.521
        pot(0,0,z,[(0,r*.34),(.092,r),(.157,r*.98)],D,10)
        for i in range(6):
            t=i*pi/3
            pod(r*.709*cos(t),r*.709*sin(t),z+.146,.132-j*.018)
    pod(0,0,1.998,.144,B)


def vine():
    pot(0,0,0,[(0,.436),(.223,.284)],I,8)
    for s in sides:
        points=[(.233*s*cos(i*pi/3),.233*s*sin(i*pi/3),.193+i*.171) for i in range(11)]
        bend(points,.062,O)
        for x,y,z in points[2::3]:
            pod(x,y,z-.03,.118)
            leaf(x,y,z,s,.31)
    knot(0,-.277,.159,.102)


def niches():
    box(0,0,.123,1.323,.686,.246,D)
    box(0,.177,.862,1.045,.136,1.362,O)
    for j in range(3):
        for i in range(3):
            x,z=(i-1)*.341,.291+j*.412
            knot(x,.072,z,.169)
            rod((x,.181,z),(x,-.139,z),.062,T)
            pod(x,-.128,z+.016,.11,B if i==j else P)
    for s in sides:
        leaf(s*.234,.146,1.427,s,.391)


def wheel():
    box(0,0,.117,1.206,.658,.234,D)
    box(0,.202,.741,.177,.179,1.194,H)
    rod((0,.299,1.161),(0,-.116,1.161),.123,T,10)
    pts=[(.681*cos(i*pi/5),0,1.161+.681*sin(i*pi/5)) for i in range(11)]
    bend(pts,.062,O)
    for i,(x,y,z) in enumerate(pts[:-1]):
        rod((0,0,1.161),(x,0,z),.034,T)
        pod(x,-.056,z-.055,.104,F if i==1 else G)
    stud(0,-.108,1.161,.138)


def tree():
    pot(0,0,0,[(0,.522),(.176,.421)],S,8)
    pot(0,0,.146,[(0,.159),(1.873,.069)],O,8)
    for i in range(5):
        s=1 if i%2 else -1
        x=s*(.861-i*.089)
        z=1.037+i*.236
        bend([(0,0,z-.194),(x*.62,0,z),(x,0,z-.041)],.062,H)
        rod((x,0,z),(x,0,z-.289),.021,T)
        pod(x,0,z-.486,.121)
        leaf(x*.663,0,z-.051,s,.288)


def chest():
    box(0,0,.281,1.154,.783,.562,O)
    box(0,0,.562,1.209,.832,.078,T)
    box(0,.349,.743,1.133,.143,.775,D)
    for i in range(5):
        x=(i-2)*.205
        leaf(x,.323,1.079,-1 if x<0 else 1,.176)
        for j in (-1,0,1):
            pod(x,.19*j,.593,.087,P if j else G)
    knot(0,-.393,.159,.167)
    stud(0,-.386,.277,.062)


def basket():
    pot(0,0,0,[(0,.368),(.551,.54)],F,10)
    for i in range(10):
        a=i*pi/5
        rod((.342*cos(a),.342*sin(a),.037),(.554*cos(a),.554*sin(a),.659),.051,I)
        pod(.381*cos(a),.381*sin(a),.511,.104)
    pot(0,0,.541,[(0,.562),(.057,.562)],O,10)
    pod(0,0,.592,.219,P)
    bend([(.53*cos(i*pi/10),0,.58+.69*sin(i*pi/10)) for i in range(11)],.046,T)


def heart():
    pot(0,0,0,[(0,.454),(.194,.476)],D,8)
    pot(0,0,.189,[(0,.227),(.72,.132)],O,8)
    pot(0,0,.836,[(0,.211),(.173,.406)],T,8)
    pod(0,0,.971,.362,G)
    for s in sides:
        bend([(.293*s,0,.946),(.491*s,0,1.316),(.411*s,0,1.651),(0,0,1.971)],.064,H)
        leaf(.203*s,0,.879,s,.461)
    knot(0,0,1.943,.116)


items = {
    crown: ("Tiered charm crown","seed",(1.01,1.681,1.01),(-4.5,1.967,0,0)),
    vine: ("Twining seed vault","vine",(.693,1.846,.631),(-1.5,1.967,0,0)),
    niches: ("Prism seed niches","vault",(1.157,1.443,.558),(1.5,1.967,0,0)),
    wheel: ("Moon seed wheel","round",(1.122,1.62,.493),(4.5,1.967,0,0)),
    tree: ("Pendant library tree","branch",(.89,1.771,.617),(-4.5,-1.967,0,0)),
    chest: ("Petal archive chest","box",(1.151,1.055,.758),(-1.5,-1.967,0,0)),
    basket: ("Woven root basket","amber",(.998,.894,.996),(1.5,-1.967,0,0)),
    heart: ("Guarded heart pod","relic",(.796,1.703,.754),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
