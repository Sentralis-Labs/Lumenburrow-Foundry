"""Cozy Waterside Tea Furniture. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["cozy","tea","canal"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("452932 704437 9e6945 c68e53 eaaa6d fff0d2 376258 709b6e f4c465 695664 b9d6a2 e68777".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def pillow(x,y,z,w,d,h,c):
    a,b=w*.5,d*.5
    r=min(a,b)*.36
    loft([[(x+u*k,y+v*k,z+t*h)
           for u,v in [(-a,-b+r),(-a+r,-b),(a-r,-b),(a,-b+r),
                       (a,b-r),(a-r,b),(-a+r,b),(-a,b-r)]]
          for k,t in [(.86,0),(1,.27),(.989,.71),(.84,1)]],c)


def bulb(x,y,z,r,c):
    pot(x,y,z,[(0,r*.49),(.86*r,r),(1.61*r,.816*r),(1.94*r,.367*r)],c,8)


def cup(x,y,z,r,c):
    pot(x,y,z,[(0,.541*r),(1.35*r,r)],c,8)
    pot(x,y,z+1.308*r,[(0,.815*r),(.049*r,.824*r)],O,8)
    bend([(x+.633*r,y,z+.31*r),(x+1.34*r,y,z+.762*r),(x+.834*r,y,z+1.08*r)],.16*r,c)

title = "Cozy Waterside Tea Furniture"

def lotus():
    pot(0,0,0,[(0,.307),(.077,.34),(.144,.233)],H,10)
    bulb(0,0,.118,.197,F)
    pot(0,0,.359,[(0,.096),(.306,.157)],H,8)
    pot(0,0,.628,[(0,.488),(.102,.544)],T,12)
    for i in range(7):
        a=2*pi*i/7
        pillow(.411*cos(a),.411*sin(a),.712,.458,.422,.094+.0027*i,B if i%2 else F)
    pot(0,0,.727,[(0,.35),(.103,.352)],W,12)
    cup(0,0,.821,.115,C)


def petal():
    pot(0,0,0,[(0,.294),(.168,.271),(.361,.159)],H,8)
    pillow(0,0,.319,.676,.603,.169,F)
    for i in range(-2,3):
        x=i*.123
        y=.271-.027*i*i
        bend([(x,y,.364),(x*1.16,y,.61),(x*1.279,y,.931-.039*i*i)],.056,T)
        bulb(x*1.272,y,.748-.031*i*i,.103,C if i%2 else W)
    pillow(0,-.021,.471,.548,.494,.104,W)


def caddy():
    pillow(0,0,0,.941,.676,.234,H)
    pillow(0,0,.176,.873,.627,.683,F)
    pillow(0,0,.821,1.016,.705,.139,T)
    for i,c in enumerate((W,C,B)):
        x=(i-1)*.292
        pot(x,0,.954,[(0,.121),(.219,.146),(.283,.113)],c,10)
        pot(x,0,1.223,[(0,.128),(.048,.144)],O,10)
        bulb(x,0,1.258,.041,G)
    for s in sides:
        stud(.119*s,-.286,.57,.043)


def tea():
    for x in sides:
        for y in sides:
            pot(x*.23,y*.216,0,[(0,.066),(.617,.052)],H,8)
    pillow(0,0,.581,.716,.603,.171,S)
    bulb(0,0,.726,.254,W)
    pot(0,0,1.165,[(0,.147),(.058,.153)],F,8)
    bulb(0,0,1.21,.045,C)
    bend([(-.161,0,.803),(-.313,0,.921),(-.451,0,1.141)],.068,F)
    bend([(.146,0,.858),(.407,0,.901),(.411,0,1.09),(.155,0,1.114)],.037,H)


def cakes():
    pot(0,0,0,[(0,.329),(.068,.368),(.194,.163)],F,10)
    pot(0,0,.151,[(0,.062),(1.323,.049)],T,8)
    for i in range(3):
        z=.647+.317*i
        r=.443-i*.071
        pot(0,0,z,[(0,r*.893),(.063,r)],W,10)
        for j in range(5):
            a=j*2*pi/5
            bulb(r*.656*cos(a),r*.656*sin(a),z+.056,.084,C if j%2 else P)
    bulb(0,0,1.438,.091,G)


def pads():
    pillow(0,0,0,1.242,.661,.127,O)
    for s in sides:
        pillow(.291*s,0,.107,.591,.617,.169,F if s<0 else C)
        pillow(.291*s,0,.268,.552,.612,.157,B if s<0 else W)
        bulb(.297*s,-.286,.232,.059,G)
    bend([(-.14,.198,.093),(0,.243,.575),(.14,.198,.093)],.03,H)


def mugs():
    pot(0,0,0,[(0,.282),(.19,.226)],S,8)
    rod((0,0,.147),(0,0,1.496),.049,H,8)
    for i in range(4):
        x=.251*(1 if i%2 else -1)
        z=.541+.209*i
        rod((0,0,z),(x,0,z+.076),.037,T,8)
        cup(x,0,z+.071,.111,W if i%2 else C)
    bulb(0,0,1.447,.093,B)


def tray():
    for y in sides:
        for x in sides:
            rod((.344*x,.164*y,.061),(-.349*x,.164*y,.472),.039,H)
            pot(.338*x,.164*y,0,[(0,.051),(.072,.059)],F,8)
        stud(0,.164*y+.023,.264,.039)
    pillow(0,0,.439,.977,.583,.099,T)
    for s in sides:
        cup(s*.21,0,.529,.131,W)
        bend([(.436*s,-.134,.508),(.434*s,0,.661),(.436*s,.135,.508)],.026,S)


items = {
    lotus: ("Lily pad tea table","tea",(.929,.792,.876),(-4.5,1.967,0,0)),
    petal: ("Petal tea perch","seat",(.593,.723,.508),(-1.5,1.967,0,0)),
    caddy: ("Three tea caddies","storage",(.887,1.202,.611),(1.5,1.967,0,0)),
    tea: ("Round teapot stand","pour",(.68,1.147,.529),(4.5,1.967,0,0)),
    cakes: ("Tiered tea cakes","sweets",(.682,1.386,.611),(-4.5,-1.967,0,0)),
    pads: ("Twin cushion settle","seat",(1.201,.409,.624),(-1.5,-1.967,0,0)),
    mugs: ("Branching cup tree","cups",(.541,1.332,.483),(1.5,-1.967,0,0)),
    tray: ("Folding tea tray","service",(.871,.616,.509),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
