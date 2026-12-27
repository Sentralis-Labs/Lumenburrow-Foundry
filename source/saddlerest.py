"""Painted Caravan Tack Alcoves. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
categories = {k:"furniture" for k in ("irons","feed","repair","panniers")}
theme = ["painted","inn","caravan"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("3c2435 743e36 b65937 dd8343 f6b85b ffebc6 152c5e 3056a1 f9c143 634445 589395 c3292f".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,6)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def border(x,y,z,w,n):
    box(x,y,z,w,.048,.157,S)
    for i in range(n):
        a=x+((i+.5)/n-.5)*w
        rod((a,y-.017,z),(a,y-.054,z),.084,P if i%2 else W,4)
        box(a,y-.059,z,.041,.031,.047,C)


def stripe(x,y,z,r,h):
    pot(x,y,z,[(0,r),(h,.984*r)],H,6)
    for t,c in [(.13,S),(.29,C),(.86,S),(.93,P)]:
        pot(x,y,z+h*t,[(0,r*1.106),(.041*h,r*1.103)],c,6)

title = "Painted Caravan Tack Alcoves"

def niche(w,h):
    box(0,0,.11,w,.83,.22,O)
    box(0,.36,h/2,w,.14,h,H)
    for i in sides:
        stripe(i*(w/2-.123),-.259,.18,.12,h-.24)
    box(0,0,h-.07,w+.102,.91,.155,T)
    border(0,-.46,h-.07,w+.09,9)


def saddle():
    niche(1.34,2.13)
    box(0,0,.68,.36,.39,.98,I)
    for i in sides:
        rod((0,-.367+i*.008,1.39),(.42*i,-.367+i*.008,.955),.204,S,4)
        rod((0,-.315+i*.008,1.39),(.42*i,-.315+i*.008,.955),.28,C,4)
    rod((0,-.5,1.5),(0,.24,1.5),.19,O,6)
    pot(0,-.405,1.54,[(0,.096),(.24,.059)],I,7)
    pot(0,-.405,1.764,[(0,.098),(.059,.09)],P,6)


def blankets():
    niche(1.73,1.67)
    for j,n in enumerate([4,3,2,1]):
        for i in range(n):
            x=(i-(n-1)/2)*.306
            z=.37+.257*j
            rod((x,-.447,z),(x,.23,z),.165,[S,C,P,B][(i+j)%4],8)
            rod((x,-.475,z),(x,-.441,z),.083,W,6)
            stud(x,-.467,z)


def panniers():
    box(0,0,.099,1.49,.693,.198,I)
    stripe(0,0,.125,.134,1.24)
    box(0,0,1.24,1.45,.12,.142,T)
    for x in (-.48,.48):
        for i in sides:
            rod((x+i*.18,0,.83),(x,0,1.29),.049,D)
        box(x,0,.565,.531,.558,.628,O)
        box(x,0,.836,.563,.592,.162,C)
        border(x,-.302,.823,.549,3)
        for i in sides:
            box(x+i*.177,-.28,.504,.055,.04,.472,T)


def bridles():
    box(0,0,.069,1.581,.492,.138,I)
    box(0,.1,.941,1.461,.13,1.728,H)
    border(0,.025,1.666,1.475,6)
    for i in range(3):
        x=(i-1)*.46
        rod((x,.063,1.45),(x,-.159,1.45),.077,P,6)
        bend([(x,-.101,1.497),(x-.16,-.101,1.22),(x-.135,-.101,.469),(x,-.101,.348),(x+.135,-.101,.469),(x+.16,-.101,1.22),(x,-.101,1.497)],.034,D,5)
        box(x,-.126,.756,.348,.04,.089,C)
        stud(x,-.132,.756,.058)


def irons():
    pot(0,0,0,[(0,.37),(.13,.29)],I,6)
    stripe(0,0,.079,.113,1.141)
    box(0,0,1.067,1.173,.154,.163,O)
    for i in sides:
        x=i*.401
        stud(x,-.069,1.067,.088)
        box(x,0,.832,.092,.111,.445,C)
        bend([(x-.21,0,.281),(x-.154,0,.478),(x,0,.68),(x+.154,0,.478),(x+.21,0,.281)],.047,P)
        box(x,0,.28,.51,.18,.076,I)


def feed():
    box(0,0,.079,1.31,.735,.158,O)
    border(0,-.369,.079,1.288,4)
    for x,h,c in [(-.311,.524,B),(.311,.73,C)]:
        pot(x,0,.154,[(0,.179),(h*.42,.304),(h,.24)],c,8)
        pot(x,0,h+.118,[(0,.263),(.083,.27)],P,8)
        pot(x,0,h+.191,[(0,.21),(.021,.202)],D,8)
        for i in range(4):
            a=2*pi*i/4
            pot(x+.114*cos(a),.114*sin(a),h+.21,[(0,.066),(.054,.028)],T,5)


def mount():
    for j in range(3):
        x=(j-1)*.367
        h=.238*(j+1)
        box(x,0,h/2,.367,.732,h,O)
        box(x,0,h,.364,.78,.06,T)
        border(x,-.373,h-.102,.364,2)
    for i in sides:
        stripe(.648,i*.24,0,.117,1.32)
    rod((.648,-.341,1.308),(.648,.341,1.308),.085,P,6)


def repair():
    box(0,0,.232,.95,.58,.464,H)
    for x in (-.367,.367):
        box(x,0,.255,.083,.612,.481,O)
    border(0,-.314,.297,.942,4)
    box(0,.251,.76,.961,.09,.711,B)
    for x,c in [(-.31,C),(-.053,P),(.212,S)]:
        pot(x,-.065,.46,[(0,.107),(.204,.108)],c,6)
        pot(x,-.065,.657,[(0,.127),(.038,.128)],W,6)
        pot(x,-.065,.683,[(0,.047),(.081,.049)],I,7)
    for x in (-.316,0,.316):
        box(x,.174,.905,.054,.081,.32,D)
        stud(x,.138,.918,.081)


items = {
    saddle: ("Saddle horn alcove","alcove saddle",(1.44,2.14,1.02),(-4.5,1.967,0,0)),
    blankets: ("Rolled pad niche","pad roll",(1.83,1.68,1),(-1.5,1.967,0,0)),
    panniers: ("Suspended caravan panniers","pannier bags",(1.49,1.36,.7),(1.5,1.967,0,0)),
    bridles: ("Bridle recess","bridle bit",(1.58,1.81,.5),(4.5,1.967,0,0)),
    irons: ("Stirrup iron stand","stirrups",(1.27,1.22,.74),(-4.5,-1.967,0,0)),
    feed: ("Travel ration pots","fodder",(1.31,.97,.75),(-1.5,-1.967,0,0)),
    mount: ("Mounting steps and handrail","mounting steps",(1.5,1.4,.78),(1.5,-1.967,0,0)),
    repair: ("Thread and buckle coffer","repair thread",(.96,1.12,.68),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
