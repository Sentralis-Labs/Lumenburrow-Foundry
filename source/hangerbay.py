"""Realism Outfitting Room Hanging Bays. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("20292f 3c4b51 647681 95a3a5 bdc8c6 e4e1d6 305365 426e81 914c34 c07b46 d8aa55 973830 418679 555c42 778154 48413b".split())
theme = ["realism","gear","outfitting"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Realism Outfitting Room Hanging Bays"


def bay():
    box(0,.277,1.05,1.2,.054,2.1,18)
    for j in sides:
        x = j*.573
        box(x,-.108,1.046,.051,.719,2.092,17)
        box(x,-.471,1.056,.05,.023,2.079,19)
        for z in (.139,1.961):
            rod((x,-.478,z),(x,-.495,z),.014,16,6)
    box(0,-.086,.067,1.134,.677,.134,16)
    box(0,-.101,2.042,1.134,.692,.074,20)
    box(0,-.453,2.04,.276,.032,.071,22)
    box(0,-.472,2.04,.192,.009,.037,21)


def bar(z):
    rod((-.567,-.104,z),(.567,-.104,z),.022,19,10)
    for j in sides:
        rod((j*.506,-.104,z),(j*.55,-.104,z),.042,16,10)


def hook(x,z):
    a = (x,-.062,z-.115)
    for i in range(8):
        t = i*.604
        b = (x,-.104+.03*cos(t),z+.028*sin(t))
        rod(a,b,.009,18,5)
        a = b
    for j in sides:
        rod((x,-.062,z-.095),(x,j*.225-.098,z-.197),.023,25,7)
    rod((x,-.323,z-.197),(x,.127,z-.197),.011,18,6)


def openbay():
    bay()
    bar(1.836)
    for x in (-.306,-.134,.287):
        hook(x,1.836)
    box(0,-.084,.374,1.136,.66,.049,20)
    box(0,-.39,.409,1.08,.026,.043,19)


def coats():
    bay()
    bar(1.895)
    for i in range(4):
        x = (i-1.5)*.248
        hook(x,1.895)
        rings([(x,-.132,.631,.094,.267),(x,-.089,1.16,.085,.198),
               (x,-.097,1.673,.115,.29),(x,-.065,1.808,.056,.111)],29 if i<2 else 22,8)
        box(x,-.362,.783,.096,.059,.051,26)


def poles():
    bay()
    for z in (.166,1.584):
        box(0,-.07,z,1.127,.536,.061,22)
        for i in range(5):
            pot((i-2)*.199,-.114,z+.029,[(0,.076),(.056,.076)],16,9)
    for x in (-.398,-.199,.199):
        rod((x,-.114,.201),(x,-.114,1.905),.024,19,8)
        pot(x,-.114,1.724,[(0,.037),(.166,.04),(.19,.056)],25,8)


def divide():
    bay()
    bar(1.704)
    box(0,-.078,.944,.039,.663,1.632,20)
    for i in range(4):
        box(-.268,-.077,.416+.319*i,.563,.641,.044,19)
    hook(.279,1.704)
    box(0,-.081,1.81,1.124,.684,.053,17)


def valet():
    pot(0,0,0,[(0,.316),(.067,.316),(.102,.184)],17,12)
    pot(0,0,.096,[(0,.065),(.473,.065),(.493,.035),(1.374,.035)],19,10)
    for j in sides:
        rod((0,0,1.445),(j*.308,0,1.321),.055,25,8)
    rod((0,0,1.142),(0,-.204,1.142),.026,18,8)
    rod((-.259,-.204,1.142),(.259,-.204,1.142),.023,16,8)


def hanger():
    hook(0,.22)
    box(0,-.097,.011,.032,.243,.022,18)


def waist():
    box(0,0,.034,.689,.437,.068,17)
    for x in (-.233,.233):
        pot(x,0,.059,[(0,.039),(.94,.039)],18,8)
    for i in range(4):
        y = (i-1.5)*.102
        rod((-.284,y,1.001),(.284,y,1.001),.024,25,8)
    for x in (-.231,.231):
        box(x,0,.966,.069,.437,.066,17)


def drip():
    box(0,0,.025,1.018,.627,.05,17)
    for j in sides:
        box(0,j*.296,.082,1.018,.035,.097,18)
        box(j*.492,0,.082,.036,.582,.097,18)
    for i in range(14):
        box((i-6.5)*.066,0,.077,.031,.548,.069,19)


items = {
    openbay: ("Open hanger shelf","rail",(1.2,2.1,.84),(-1.8,1.28,0,0)),
    coats: ("Field coat bay","jacket",(1.2,2.1,.84),(-0.6,1.28,0,0)),
    poles: ("Pole suspension bay","pole",(1.2,2.1,.84),(0.6,1.28,0,0)),
    divide: ("Split coat and linen bay","shelf",(1.2,2.1,.84),(1.8,1.28,0,0)),
    valet: ("Portable jacket valet","stand",(.59,1.43,.58),(-1.8,-1.28,0,0)),
    hanger: ("Wooden coat hanger","hook",(.05,.27,.55),(-0.6,-1.28,0,0)),
    waist: ("Waistband display","belt",(.66,1.01,.41),(0.6,-1.28,0,0)),
    drip: ("Drip catch grate","drain",(1.02,.13,.62),(1.8,-1.28,0,0)),
}
route = [(-2.112,0),(2.112,0)]
