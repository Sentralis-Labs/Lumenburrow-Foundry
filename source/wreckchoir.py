from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","sunken","cathedral"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)


def lancet(x,y,z,r,h,c,d=.079):
    for s in (-1,1):
        for j in range(6):
            t,u=j*pi/18,(j+1)*pi/18
            def edge(a,k):
                return (x+s*(r*(2*cos(a)-1)+k*(1-a*3/pi)),z+h*sin(a)/sin(pi/3)+k*sin(a))
            points=[edge(t,0),edge(u,0),edge(u,.198*r),edge(t,.198*r)]
            loft([[(a,b,g) for a,g in points[::s]] for b in (y-d,y+d)],c+j%2)

title="Gothic Submerged Cathedral Relics"
category="structure"


def coral(x,y,z,s):
    rod((x,y,z),(x+.124*s,y,z+.485),.049,27,6)
    for q in (-1,1):
        rod((x+.056*s,y,z+.19),(x+.219*q,y,z+.359),.038,28,6)
        rod((x+.219*q,y,z+.348),(x+.254*q,y,z+.501),.026,29,6)


def organ():
    box(0,0,.251,1.778,.824,.502,18)
    for i in range(9):
        x=(i-4)*.18
        h=.89+abs(i-3)*.23
        pot(x,.141,.48,[(0,.067),(h-.081,.077),(h,.085)],31 if i%2 else 20,8)
        pot(x,.141,.46+h,[(0,.052),(.027,.052)],16,8)
    for j in range(15):
        box((j-7)*.089,-.272,.542,.078,.303,.097,22 if j%3 else 17)
    coral(.68,-.263,.445,1)


def font():
    pot(0,0,0,[(0,.485),(.141,.487),(.252,.276),(.893,.223),(1.186,.668),(1.347,.665)],19,8)
    pot(0,0,1.333,[(0,.563),(.037,.563)],31,8)
    for j in range(6):
        a=j*pi/3
        pot(.575*cos(a),.575*sin(a),1.24,[(0,.089),(.212,.065),(.301,.011)],29,6)
    coral(-.312,-.24,1.334,-1)
    coral(.193,.131,1.337,1)


def reliquary():
    box(0,0,.096,1.649,.821,.192,20)
    box(0,0,.496,1.383,.67,.628,18)
    for j in range(4):
        x=(j-1.5)*.319
        box(x,-.33,.419,.198,.089,.431,31)
        lancet(x,-.382,.518,.119,.214,21,.037)
    for j in range(5):
        box(0,0,.853+.071*j,1.542,.804-j*.146,.076,19+j%2)
    coral(-.48,0,1.092,-1)
    coral(.594,-.29,.768,1)


def pulpit():
    pot(0,0,0,[(0,.413),(.122,.396),(.217,.252),(.76,.163),(.994,.621),(1.132,.648)],18,8)
    for i in range(7):
        a=i*pi/4
        x,y=.519*cos(a),.519*sin(a)
        pot(x,y,1.08,[(0,.075),(.42,.041),(.564,.013)],21,6)
        rod((x,y,1.459),(.519*cos(a+.7854),.519*sin(a+.7854),1.459),.043,30,6)
    coral(.181,-.315,1.071,1)


def window():
    box(0,0,.203,1.782,.599,.406,18)
    for s in (-1,1):
        pinnacle(.724*s,0,.376,.161,1.752)
    box(0,0,1.381,1.497,.145,.079,20)
    lancet(0,0,1.369,.67,1.077,20,.147)
    for j in range(3):
        x=(j-1)*.39
        box(x,0,.911,.068,.127,1.078,21)
        lancet(x,0,1.374,.182,.313,31,.067)
    coral(-.347,-.168,.332,-1)
    coral(.161,-.126,.386,1)


def bell():
    pot(0,0,0,[(0,.74),(.175,.74),(.279,.574),(.837,.411),(1.026,.284),(1.103,.117)],30,12)
    for z,r in [(.157,.747),(.302,.58),(.817,.438)]:
        pot(0,0,z,[(0,r),(.037,r)],29,12)
    for s in (-1,1):box(s*.103,0,1.187,.061,.069,.282,18)
    box(0,0,1.317,.241,.075,.056,18)
    coral(.159,-.336,.726,1)
    coral(-.397,-.317,.327,-1)


items={
    organ:("Flooded pipe organ","organ",(1.773,1.724,.81),(-2.604,1.893,0,0)),
    font:("Reef baptismal font","basin",(1.152,1.431,1.132),(0,1.893,0,0)),
    reliquary:("Coral reliquary","chest",(1.522,1.137,.791),(2.604,1.893,0,0)),
    pulpit:("Drowned pulpit","pulpit",(1.104,1.564,1.1),(-2.604,-1.893,0,0)),
    window:("Broken lancet screen","tracery",(1.764,2.133,.477),(0,-1.893,0,0)),
    bell:("Verdigris choir bell","bell",(1.392,1.141,1.38),(2.604,-1.893,0,0)),
}
route=[(-4.168,0),(4.168,0)]
