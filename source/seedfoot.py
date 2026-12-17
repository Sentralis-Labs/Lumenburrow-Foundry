"""Seedfoot. Six static orchard animals with individual silhouettes."""
from math import cos,sin,tau
from source.mesh import rod,loft,pot,box,palette
palette.extend("242036 493133 79513d 946441 c48351 e8ad65 fac775 f5d795 f8e7b9 6b7841 8ca942 c6d85b 2f6360 459f71 b06752 dc9679".split())
category="animal"
theme=["nature","garden"]
title="Seedfoot   /   Orchard wildlife"
sides=(-1,1)


def oval(x,y,z,w,d,h,c,n=7):
    loft([[(x+w*r*cos(tau*i/n),y+d*r*sin(tau*i/n),z+h*t)
           for i in range(n)] for t,r in [(-1,.37),(-.4,.92),(.29,1),(.88,.61),(1,.29)]],c)


def eyes(x,y,z,r):
    for s in sides:
        oval(x*s,y,z,r,.77*r,r,16,5)


def snail():
    oval(0,0,.019,.042,.112,.019,21,8)
    oval(0,.024,.079,.044,.067,.072,18,10)
    oval(0,-.081,.039,.034,.044,.029,22)
    for s in sides:
        rod((s*.016,-.082,.053),(s*.044,-.126,.113),.004,21,5)
        def p(i):
            a=i*tau/10
            r=.005+i*.0027
            return (s*(.044-.00086*i),.024+r*cos(a),.079+r*sin(a))
        for j in range(19):
            rod(p(j),p(j+1),.006,22,4)
    eyes(.044,-.126,.113,.009)


def frog():
    oval(0,0,.049,.049,.069,.036,29)
    oval(0,-.049,.061,.063,.042,.037,26)
    oval(0,-.062,.048,.054,.041,.021,24)
    for s in sides:
        oval(.039*s,-.057,.088,.021,.021,.023,26,6)
        oval(.055*s,.039,.043,.032,.064,.032,29)
        rod((s*.069,.078,.037),(s*.093,.014,.009),.012,26)
        rod((s*.04,-.019,.053),(s*.063,-.064,.012),.011,29)
        for j in range(3):
            for x,y in ((.063,-.071),(.093,.011)):
                box(s*(x+(j-1)*.012),y,.006,.011,.036-j*.003,.012,22)
    eyes(.041,-.074,.093,.013)


def tortoise():
    oval(0,.012,.108,.144,.181,.093,17,10)
    pot(0,.012,.176,[(0,.083),(.037,.059)],19,7)
    for j in range(7):
        a=j*tau/7
        pot(.097*cos(a),.012+.113*sin(a),.118,[(0,.049),(.048,.038)],18+j%2,6)
    oval(0,-.172,.094,.061,.081,.056,25)
    eyes(.049,-.211,.112,.011)
    for s in sides:
        for t in sides:
            x,y=.109*s,.118*t
            oval(x,y,.042,.039,.051,.042,25,6)
            for j in range(3):
                box(x+.019*(j-1),y-.044,.012,.013,.031,.019,23)


def mouse():
    oval(0,0,.069,.044,.041,.069,19)
    oval(0,-.034,.129,.039,.044,.034,20)
    oval(0,-.072,.119,.021,.026,.019,23,6)
    oval(0,-.096,.119,.008,.007,.006,16,5)
    eyes(.026,-.062,.139,.008)
    for s in sides:
        oval(.036*s,-.018,.159,.024,.014,.028,19,6)
        oval(.036*s,-.029,.159,.015,.006,.018,31,6)
        oval(.031*s,-.023,.012,.019,.039,.012,31,5)
        rod((s*.036,0,.084),(s*.017,-.064,.077),.011,19,5)
    oval(0,-.071,.078,.016,.018,.031,22,6)
    pot(0,-.071,.092,[(0,.021),(.012,.018)],18,6)
    tail=[(0,.031,.066),(.016,.091,.036),(.061,.118,.016),(.134,.092,.009),(.148,.021,.008)]
    for a,b in zip(tail,tail[1:]):
        rod(a,b,.006,30,5)


def lizard():
    oval(0,0,.043,.037,.118,.031,25,8)
    oval(0,-.123,.05,.044,.052,.032,26)
    eyes(.034,-.148,.064,.009)
    for j in range(6):
        oval(0,-.064+.028*j,.072,.011,.019,.006,27,5)
    for s in sides:
        for t in sides:
            x,y=s*.097,t*.085
            rod((0,y,.044),(x*.81,y+.038,.029),.012,26,5)
            rod((x*.81,y+.038,.029),(x,y,.008),.008,25,5)
            box(x,y-.009,.006,.021,.029,.012,27)
    loft([[(x+r*cos(i*tau/7),y,z-r*sin(i*tau/7)) for i in range(7)]
          for x,y,z,r in [(0,.061,.043,.03),(.027,.159,.029,.026),(.101,.246,.022,.014),(.08,.361,.013,.005)]],25)


def toad():
    oval(0,.01,.053,.089,.103,.053,18,8)
    oval(0,-.073,.071,.086,.063,.048,19)
    for s in sides:
        oval(.052*s,-.096,.101,.022,.022,.025,22,6)
        oval(.069*s,.043,.035,.046,.069,.035,19,6)
        oval(.086*s,-.058,.023,.027,.046,.023,20,6)
        for j in range(5):
            oval(s*.041,-.032+j*.023,.096,.012,.013,.009,25,5)
    eyes(.053,-.112,.109,.012)


items={
    snail:("Orchard snail","shell spiral",None,(-.421,-.239,0,-14)),
    frog:("Tree frog","green webbing",None,(.437,-.224,0,-19)),
    tortoise:("Garden tortoise","scutes shell",None,(-.562,.362,0,1)),
    mouse:("Acorn mouse","field mouse",None,(.416,.161,0,-16)),
    lizard:("Sand lizard","stripe tail",None,(.711,.039,0,19)),
    toad:("Common toad","brown warts",None,(-.694,-.174,0,34)),
}
route=[(0,.553),(0,-.746)]
