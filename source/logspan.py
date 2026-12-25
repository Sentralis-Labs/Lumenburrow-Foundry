"""Logspan. Corduroy over dark peat."""
title="Logspan   /   Bog road"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("30242d 503331 6b4938 8d5938 a9724b c58b55 e3b876 3a492e 657037 9a9b4b 375e59 547977 617177 a39574".split())
theme=["rural","forest"]
category="structure"
deck=.492
radius=.124
level=deck-radius*cos(pi/8)


def base():
    box(0,0,.093,3,3,.186,16)
    for s in [-1,1]:
        rod((.86*s,-1.498,.24),(.86*s,1.498,.24),.163,17,7)


def logs(a,b,i):
    rod((*a,level),(*b,level),radius,18+i%3,8)
    for (x,y),(u,v) in [(a,b),(b,a)]:
        dx=(x-u)*.006
        dy=(y-v)*.006
        rod((x-dx,y-dy,level),(x+dx,y+dy,level),.087,22,7)


def straight():
    base()
    for i in range(12):
        y=(i-5.5)*.25
        logs((-1.219,y),(1.219,y),i)
    for s in [-1,1]:
        for j in range(5):
            pot(1.376*s,(j-2)*.57,.149,[(0,.084),(.419,.088)],17,6)


def elbow():
    base()
    for j in range(11):
        a=pi/2+j*pi/22
        b=a+pi/22
        loft([[(1.5+r*cos(t),-1.5+r*sin(t),z) for t,r in [(a,.286),(a,2.715),(b-.003,2.715),(b-.003,.286)]] for z in [.218,deck]],18+j%3)
        x=1.5+2.831*cos(a+.076)
        y=-1.5+2.831*sin(a+.076)
        pot(x,y,.127,[(0,.096),(.377,.108)],21,6)


def fork():
    base()
    for y in (-.973,.973):
        box(0,y,.226,2.426,.161,.111,17)
    for j in range(10):
        x=(j-4.5)*.25
        logs((x,-1.468),(x,1.466),j)
    for s in [-1,1]:
        for i in range(10):
            box(s*1.371,(i-4.5)*.25,deck-.086,.254,.239,.172,20+i%2)
    for s in [-1,1]:
        pot(.998*s,1.378,.129,[(0,.133),(.754,.117)],17,6)
        pot(.998*s,1.365,.796,[(0,.124),(.107,.129)],22,6)
    box(0,1.371,.684,2.222,.109,.162,21)

def patch():
    base()
    for y in (-.32,.32):
        box(0,y,.236,2.426,.134,.111,17)
    for i in range(12):
        y=(i-5.5)*.25
        if i not in [4,5,6,7]:
            logs((-1.225,y),(1.225,y),i)
    for j in range(8):
        x=(j-3.5)*.299
        box(x,0,deck-.106,.286,.992,.212,21+j%2)
        for s in [-1,1]:
            pot(x,s*.369,deck-.018,[(0,.026),(.018,.027)],28,5)


def pipe():
    box(0,0,.031,3,3,.062,16)
    for s in [-1,1]:
        box(0,.984*s,.151,3,1.032,.302,17)
        rod((-1.492,.372*s,.186),(1.492,.372*s,.186),.188,28,8)
        box(1.264*s,0,.46,.131,1.838,.241,18)
        for t in [-1,1]:
            box(1.262*s,.786*t,.599,.177,.17,.878,19)
        box(1.261*s,0,1.008,.124,1.791,.099,22)
    box(0,0,.083,3,.676,.057,26)
    for j in range(12):
        box(0,(j-5.5)*.25,deck-.109,2.413,.231,.218,19+j%2)


def rest():
    base()
    for j in range(12):
        y=(j-5.5)*.25
        logs((-1.218,y),(1.224,y),j)
    for s in [-1,1]:
        x=s*1.27
        for t in [-1,1]:
            pot(x,.579*t,.106,[(0,.142),(.764,.116)],17,6)
        box(x,0,.868,.381,1.469,.123,21)
        for j in range(4):
            pot(x+.065*(j-1.5),1.177+.113*(j%2),.165,[(0,.104),(.421+.091*j,.044)],23+j%3,4)


items={
    straight:("Corduroy run","log road",None,(-3,0,0,90)),
    elbow:("Radial turn","fan planks",None,(0,-3,0,90)),
    fork:("Spur fork","three directions",None,(0,0,0,0)),
    patch:("Board repair","replacement patch",None,(3,0,0,90)),
    pipe:("Sluice deck","bog culvert",None,(6,0,0,90)),
    rest:("Passing stand","seat verge",None,(3,-3,0,90)),
}
proxies={m.__name__:[proxy(0,deck/2,0,3,deck,3)] for m in items}
for name,h in [("rest",.364),("pipe",.544)]:
    proxies[name]+=[proxy(s*1.262,deck+h/2,0,.188,h,1.667) for s in [-1,1]]
proxies["fork"].append(proxy(0,.709,-1.367,2.206,.263,.138))
route_height=deck+.911
route=[(-4.192,0),(7.252,0)]
