"""Cartoon Sky Whales. Static swimmers with a ventral keel at the origin height."""
from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","whale","sky"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)


title="Cartoon Sky Whales"
category="animal"


def body(long,r,c,d,tail,fin,nose=.68):
    def ring(x,b,h,z):
        return [(x*long,b*r*cos(i*pi/5),r*(z+h*sin(i*pi/5)/sin(2*pi/5))) for i in range(10)]
    start=len(faces)
    loft([ring(*row) for row in [(-.451,.162,.135,tail),(-.269,.353,.393,1.066),
                                  (.041,.974,1,1),(.246,1,.952,1.025),
                                  (.427,.697,nose,1.043),(.472,.383,.323,1.036)]],c)
    for j in range(5):
        for i in range(10):
            k=start+2+10*j+i
            faces[k]=(faces[k][0],23 if i in (7,8,9) else d if i in (0,6) else c)
    for s in (-1,1):
        eye=(.289*long,s*.892*r,1.059*r)
        ball(*eye,.175*r,16,8)
        ball( .289*long+.064*r,s*1.027*r,1.117*r,.061*r,23)
        rod((.057*long,s*.667*r,.773*r),(-.093*long,s*1.621*r,fin*r),r*.226,d,6)
        rod((-.449*long,0,tail*r),(-.534*long,s*.852*r,(tail+.142)*r),.198*r,d,6)
        rod((-.419*long,0,tail*r),(-.501*long,s*.604*r,(tail+.118)*r),.188*r,c,5)
        rod((.393*long,s*.664*r,.736*r),(.466*long,s*.282*r,.798*r),.034*r,16,5)
    rod((.463*long,-.344*r,.794*r),(.463*long,.344*r,.794*r),.032*r,16,5)


def star():
    body(3.87,.875,28,27,1.677,.46)
    for i in range(3):
        x=-.398+i*.441
        for s in (-1,1):
            ball(x,s*(.549+.112*i),1.212,.165,22)
    for i in range(3):
        ball(.255+i*.188,0,1.702+i%2*.135,.179,29)


def tusk():
    body(4.281,.744,27,28,1.262,1.087,.556)
    for i in range(6):
        rod((1.925+i*.182,0,.841+i*.088),(2.124+i*.182,0,.936+i*.088),.15-i*.024,21+i%2,7)


def melon():
    body(2.684,.914,30,19,.61,1.426,.869)
    for i in range(3):
        ball(.251,.357*(i-1),1.753,.229 if i!=1 else .337,31)
    for s in (-1,1):
        ball(.392,.861*s,.728,.163,31)


def orca():
    body(4.096,.686,16,28,1.774,.432,.57)
    pot(-.179,0,1.127,[(0,.374),(.492,.196),(1.162,.044)],16,6)
    for s in (-1,1):
        ball(.671,s*.584,.876,.167,23,8)


def hump():
    body(5.136,.877,29,30,.884,.539,.595)
    for i in range(6):
        x=-.831+i*.382
        z=[1.288,1.522,1.664,1.739,1.771,1.739][i]
        ball(x,0,z,.224-i*.014,31)
    for s in (-1,1):
        rod((-.451,s*1.388,.477),(-1.32,s*2.173,.802),.165,23,7)


def crown():
    body(3.413,.783,25,26,1.398,1.235)
    pot(.349,0,1.426,[(0,.298),(.176,.359),(.338,.391)],21,8)
    for i in range(5):
        x,y=.349+.318*cos(i*.4*pi),.318*sin(i*.4*pi)
        pot(x,y,1.708,[(0,.121),(.234,.049)],22,5)
        ball(x,y,1.977,.076,30)


items={
    star:("Starlight calf","spotted whale",(2.881,1.712,1.612),(-6.24,3.379,0,0)),
    tusk:("Honey narwhal","spiral tusk",(3.318,1.467,1.426),(0,3.379,0,0)),
    melon:("Berry beluga","pink plume",(2.128,1.793,1.765),(6.24,3.379,0,0)),
    orca:("Midnight orca","dorsal fin",(3.137,1.327,1.268),(-6.24,-3.379,0,0)),
    hump:("Ribbon humpback","long flippers",(3.999,1.694,1.663),(0,-3.379,0,0)),
    crown:("Jade monarch","golden crown",(2.681,1.523,1.462),(6.24,-3.379,0,0)),
}
route=[(-9.282,0),(9.765,0)]
