"""Cacao Orchard. Broad crowns shelter lower trunk fruit and nursery stock."""
from source.mesh import box, palette, pot, rod, loft
from source.collision import box as proxy
from math import cos, sin, pi
palette.extend("482639 734034 a96143 d68a4c f2bb64 ffe9b4 255550 277462 4a9954 9eb844 773141 b53541 f17832 fbc23a 529c9a 91d1b8".split())
theme=["cozy","orchard","tropical"]


def pod(x,y,z,c,r=.115):
    pot(x,y,z,[(0,.16*r),(.19,r),(.317,r*.82),(.371,.28*r)],c,5)


def leaf(x,y,z,a,length,c):
    def ring(t,h,w):
        u=x+t*length*cos(a)
        v=y+t*length*sin(a)
        return [(u-d*sin(a),v+d*cos(a),z+h+e) for d,e in [(-w,0),(0,-w*.26),(w,0),(0,w*.28)]]
    loft([ring(0,0,.031),ring(.41,length*.29,length*.219),ring(1,length*.086,.018)],c)


def cluster(x,y,z,r,c):
    pot(x,y,z-r*.317,[(0,.413*r),(.263*r,r),(.758*r,.443*r)],c,5)

title="Cacao Orchard"
category="vegetation"
categories={"nursery":"furniture","platform":"structure"}


def cacao():
    pot(0,0,0,[(0,.218),(.264,.137),(1.86,.086)],17,7)
    for i in range(3):
        a=i*2*pi/3+.41
        x,y=.69*cos(a),.69*sin(a)
        z=1.78+i*.233
        rod((0,0,1.33),(x,y,z),.078,18,4)
        cluster(x,y,z,.749,22+i%4)
        pod(.147*cos(a),.147*sin(a),.504+i*.21,[27,29,28][i])
    cluster(0,0,2.314,.758,24)


def plantain():
    pot(0,0,0,[(0,.227),(.135,.167),(1.741,.102)],23,6)
    for i in range(7):
        leaf(0,0,1.477+i*.041,i*2.41,1.032+.141*(i%3),23+i%3)
    rod((0,0,1.643),(.232,-.32,1.327),.047,22)
    for j in range(3):
        pot(.232,-.32,1.288-.118*j,[(0,.121),(.14,.198)],25,6)
    pod(.232,-.32,.691,26,.077)


def pollard():
    pot(0,0,0,[(0,.262),(.437,.16),(1.095,.194),(1.18,.179)],17,6)
    for i in range(3):
        a=i*2*pi/3+.73
        x,y=.362*cos(a),.362*sin(a)
        z=1.438+i*.196
        rod((0,0,.842),(x,y,z),.061,18,5)
        for j in range(3):
            leaf(x,y,z-.032,a+1.71*j,.542,23+j)
    pot(0,0,1.173,[(0,.144),(.016,.144)],19,6)


def shade():
    pot(0,0,0,[(0,.31),(.702,.141),(2.317,.097)],18,6)
    for i in range(5):
        a=i*2*pi/5
        x,y=1.04*cos(a),1.04*sin(a)
        rod((0,0,1.78),(x,y,2.714),.097,17,4)
        cluster(x,y,2.714,.922,22+i%3)
    cluster(0,0,3.226,1.248,25)


def nursery():
    box(0,0,.081,1.163,.691,.162,17)
    for s in (-1,1):
        box(0,s*.337,.167,1.174,.064,.189,30)
    for j in range(6):
        x,y=(j%3-1)*.361,(j//3-.5)*.306
        pot(x,y,.156,[(0,.087),(.221,.136)],18,4)
        h=.494+j*.028
        rod((x,y,.361),(x,y,h),.016,22)
        for i in (-1,1):
            leaf(x,y,h-.014,j*.319+i*1.571,.187,24 if i>0 else 25)


def platform():
    for s in (-1,1):
        for t in (-1,1):
            box(.546*s,.426*t,.537,.098,.101,1.074,17)
        box(s*.546,0,1.003,.102,1.014,.121,17)
        rod((s*.54,-.433,.099),(s*.54,.433,.97),.048,18)
        box(.541*s,.422,1.451,.088,.085,1.031,17)
        rod((.519*s,-.394,1.091),(.519*s,-1.071,.041),.052,18)
    box(0,.422,1.906,1.241,.091,.148,30)
    for j in range(6):
        box(0,(j-2.5)*.172,1.084,1.364,.164,.09,19+j%2)
    for j in range(4):
        box(0,-.963+.138*j,.184+.227*j,1.161,.168,.069,20)
    box(0,-.412,.999,1.294,.116,.12,30)


items={
    cacao:("Trunk fruit cacao","ripe pods",(.412,1.844,.412),(-3.78,2.27,0,0)),
    plantain:("Plantain shade","pendant bloom",(.349,1.62,.369),(3.56,-2.22,0,0)),
    shade:("Nurse canopy","umbrella crown",(.526,2.61,.526),(0,2.86,0,0)),
    pollard:("Cutback stool","new flush",(.471,1.204,.471),(-3.645,-2.13,0,0)),
    nursery:("Nursery flat","young starts",(1.178,.371,.729),(0,-2.074,0,0)),
    platform:("Picking stage","rung access",None,(3.617,2.173,0,0)),
}
proxies={"platform":[proxy(0,.565,0,1.364,1.13,1.043),proxy(0,1.54,-.425,1.22,.82,.091)]+[proxy(0,(.217+.227*i)/2,.963-.138*i,1.162,.217+.227*i,.176) for i in range(4)]}
route=[(-5.63,0),(5.62,0)]
