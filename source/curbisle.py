"""Transit Island Ends and Curb Extensions. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("1c242a 2c343b 414e55 616e76 87959d b3bcc1 d7d7cc fff4dd 075654 057f7b 16b1ac 51d8cc b57622 edaa20 ffd356 ffe8a0".split())
theme = ["urban","transit","platform"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Transit Island Ends and Curb Extensions"


def corner(s):
    poly = [(-1.5,-.79),(-.87,-1.5),(1.5,-1.5),(1.5,1.5),(-.87,1.5),(-1.5,.79)]
    loft([[(x*s,y*s,z) for x,y in poly] for z in (0,.18)],20)
    for t in sides:
        box(.295*s,t*1.499,.096,2.356,.028,.086,29)


def nose():
    corner(1)
    for y in sides:
        rod((-1.439,.802*y,.087),(-.871,1.449*y,.087),.067,18)
    for i in range(5):
        box(-1.49,i*.283-.566,.091,.02,.123,.132,16)


def bulb():
    box(0,0,.058,3,3,.116,18)
    for i in range(6):
        box((i-2.5)*.5,0,.145,.495,3,.07,21 if i%3 else 20)
    for s in sides:
        box(0,s*1.499,.057,3,.018,.082,24)


def endcap():
    corner(-1)
    for s in sides:
        for i in range(7):
            x = i*.089+.877
            box(x,s*(1.481-i*.101),.089,.069,.129,.133,16)
    box(1.48,0,.082,.04,1.291,.131,17)
    for i in range(8):
        box(1.502,(i-3.5)*.159,.078,.014,.078,.084,29)


def keel():
    box(0,0,.084,.833,.353,.168,17)
    loft([[(-w,-.093,z),(w,-.093,z),(w,.093,z),(-w,.093,z)]
          for z,w in ((.158,.329),(.822,.171),(1.071,.104))],25)
    for i in range(3):
        box(0,-.095,.342+i*.208,.466-i*.083,.016,.085,30)


def deflector():
    for s in sides:
        box(s*.863,0,.055,.292,.362,.11,18)
        rod((s*.863,0,.086),(s*1.111,0,.726),.071,20)
    box(0,0,.724,2.336,.114,.131,17)
    for i in range(8):
        box((i-3.5)*.289,-.058,.727,.171,.019,.086,26)


def bumper():
    for s in sides:
        box(s*.424,0,.106,.28,.434,.212,19)
    rod((-.686,0,.212),(.686,0,.212),.172,16,10)
    for i in range(3):
        rod((i*.31-.355,0,.212),(i*.31-.265,0,.212),.181,30,10)


def planter():
    rings([(0,0,0,.579,.194),(0,0,.478,.698,.284)],18,8)
    rings([(0,0,.447,.721,.295),(0,0,.538,.721,.295)],25,8)
    rings([(0,0,.534,.657,.23),(0,0,.564,.657,.23)],16,8)
    for i in range(9):
        x = (i-4)*.124
        rings([(x,0,.539,.068,.059),(x,.039,.733,.115,.069),
               (x*1.249,.071,.922+.067*(i%3),.019,.015)],14 if i%2 else 13,5)


def wand():
    pot(0,0,0,[(0,.175),(.082,.175),(.136,.056),(1.323,.048)],25,8)
    for i in range(3):
        pot(0,0,.729+.211*i,[(0,.061),(.101,.061)],22,8)
    pot(0,0,1.311,[(0,.078),(.135,.078),(.169,.039)],29,8)

items = {
    nose: ("Chamfered refuge nose","curb",None,(-3,0,0,0)),
    bulb: ("Boarding bulb","extension",(3,.18,3),(0,0,0,0)),
    endcap: ("Grated island tail","drain",None,(3,0,0,0)),
    keel: ("Chevron keel","island marker",(.833,1.071,.353),(-3,1.117,0.18,0)),
    deflector: ("Impact rail","curb guard",(2.336,.793,.362),(0,1.141,0.18,0)),
    bumper: ("Banded rubber bolster","wheel stop",(1.372,.388,.434),(3,1.046,0.18,0)),
    planter: ("Island grass trough","planter",(1.357,.932,.544),(-3,-1.058,0.18,0)),
    wand: ("Flexible delineator","marker",(.231,1.47,.231),(3,-1.099,0.18,0)),
}
proxies = {slug:[proxy(-.315*s,.09,0,2.37,.18,3)]+
             [proxy(s*(.975+i*.21),.09,0,.21,.18,2.76-i*.473) for i in range(3)]
           for slug,s in (("nose",-1),("endcap",1))}
route = [(-4.128,0),(4.128,0)]
route_height = 1.090
