from source.collision import box as proxy
"""Roundsett. Two metre town pavers."""
from math import cos,sin,tau
from source.mesh import pot,box,loft,palette
category="structure"
theme=["medieval","town"]
title="Roundsett   /   Street corners"
palette.extend("3f3a49 58505b 796567 877876 9d8980 baa28a d2b99b 966148 b5784a daa150 457074 67a19a".split())


def stones():
    box(0,0,.075,2,2,.15,17)
    for j in range(6):
        for k in range(6):
            box((j-2.5)/3,(k-2.5)/3,.163,.328,.328,.074,18+(j*3+k*k)%4)


def bend(i,r,s,z,h,c):
    loft([[(-1+d*cos(a),-1+d*sin(a),v) for d,v in [(r,z),(r,z+h),(s,z+h),(s,z)]]
          for a in (i*tau/32,(i+1)*tau/32)],c)


def corner():
    stones()
    for i in range(8):
        bend(i,.915,1.224,.199,.131,21+i%2)
        bend(i,.102,.914,.198,.108,18+i%2)
    box(-.949,-.949,.249,.1,.1,.106,18)


def channel():
    stones()
    for i in range(8):
        bend(i,1.001,1.442,.196,.027,26)
        for r in (.875,1.427):
            bend(i,r,r+.132,.187,.107,19+i%2)
        if i%2==0:
            bend(i,1.116,1.158,.221,.009,27)


def rose():
    stones()
    pot(0,0,.193,[(0,.924),(.032,.924)],17,16)
    for j in range(12):
        a=tau*j/12
        loft([[(r*cos(a+t),r*sin(a+t),z) for r,t in
               [(.166,0),(.457,-.231),(.829,0),(.457,.231)]]
              for z in (.218,.243)],24+j%2)
    pot(0,0,.223,[(0,.203),(.029,.203)],22,12)


def cap():
    stones()
    pot(0,0,.19,[(0,.667),(.043,.629)],16,12)
    for j in range(9):
        x=(j-4)*.127
        box(x,0,.246,.071,2*(.337-x*x)**.5,.036,17)
    for j in range(6):
        pot(.587*cos(j*tau/6),.587*sin(j*tau/6),.227,[(0,.032),(.047,.032)],21,6)


def wall():
    stones()
    for i in range(8):
        for j in range(3):
            bend(i,1.373,1.711,.193+.202*j,.202,17+(i+j)%3)
        bend(i,1.331,1.76,.786,.114,21)


def walk():
    stones()
    for j in range(7):
        box(0,(j-3)*.258,.251,1.966,.252,.11,21+j%2)
    for s in (-1,1):
        box(s*.884,0,.31,.121,1.808,.019,25)


items={
    corner:("Paved corner","raised curb",(2,.2,2),(-2,1,0,0)),
    channel:("Gutter bend","rainwater arc",(2,.2,2),(-2,-1,0,-90)),
    rose:("Courtyard rose","sun inlay",(2,.24,2),(0,1,0,0)),
    cap:("Drain cap","metal grille",(2,.251,2),(2,1,0,0)),
    wall:("Retaining arc","low wall",None,(2,-1,0,180)),
    walk:("Street crossing","raised path",(2,.306,2),(0,-1,0,0)),
}
proxies={"wall":[proxy(0,.1,0,2,.2,2)]+
         [proxy(-1+1.534*cos((i+.5)*tau/32),.548,1-1.534*sin((i+.5)*tau/32),.344,.697,.344) for i in range(8)]}
route=[(0,1.552),(0,-1.624)]
route_height=1.221
