from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","mesa","desert"]


title="Stylized Wind Carved Mesas"
category="structure"


def column(x,y,z,w,d,h,lean,profile,n=9):
    rings=[]
    for t,r,c in profile:
        ring=[]
        for j in range(n):
            a=j*2*pi/n
            b=r*(1+.073*sin(3*a+.473)+.038*sin(5*a))
            ring.append((x+lean*t+b*w*cos(a),y+b*d*sin(a),z+t*h))
        rings.append(ring)
    start=len(faces)
    loft(rings,profile[-1][2])
    for i,(_,_,c) in enumerate(profile[:-1]):
        for j in range(n):
            k=start+2+i*n+j
            faces[k]=(faces[k][0],c-1 if j in (2,3) else c)


foot=[(0,1,18),(.141,.92,19),(.182,.78,21),(.227,.76,18)]
ledge=[(.804,.78,18),(.843,.93,20),(.945,1,21),(1,.842,22)]


def cap():
    column(0,0,0,1.492,1.139,2.553,.095,foot+[(.552,.63,20),(.614,.686,19)]+ledge)


def needle():
    column(0,0,0,1.083,.946,4.231,.739,foot+[(.51,.433,21),(.552,.457,19),(.738,.379,20),(.861,.421,21),(1,.091,22)],7)
    column(-.612,-.12,0,.631,.499,1.97,.179,foot+[(.737,.481,19),(.971,.323,21),(1,.167,22)],6)


def arch():
    for s in (-1,1):
        column(s*1.592,0,0,.698,.741,2.723,-s*.139,foot+[(.52,.65,20),(.639,.707,19)]+ledge,8)
    column(0,0,2.482,2.096,.659,.751,.116,[(0,.826,18),(.231,.978,19),(.514,1,20),(.591,.899,21),(1,.757,22)],10)


def hoodoo():
    column(0,0,0,.937,.81,2.872,-.346,foot+[(.429,.472,20),(.536,.516,19),(.821,.329,18),(1,.619,19)])
    column(-.361,0,2.751,1.488,1.103,.774,.145,[(0,.541,18),(.282,.943,19),(.618,1,21),(1,.564,22)])


def shelf():
    for j in range(3):
        column(.301*j,.251*j,j*.621,1.566-.294*j,1.283-.23*j,.683,.144,[(0,.918,17),(.512,1,19),(.833,.924,20),(1,.791,22)],8)


def fin():
    for j in range(4):
        column(-1.312+.839*j,.117*(j%2),0,.649,.863,1.239+.686*j,-.423,foot+[(.621,.576,20),(.727,.659,19),(.951,.342,21),(1,.211,22)],7)


items={
    cap:("Sunlit table rock","plateau",(2.316,2.553,1.731),(-5.179,3.093,0,0)),
    needle:("Leaning twin needles","spire",None,(0,3.093,0,0)),
    arch:("Wind tunnel arch","bridge",None,(5.179,3.093,0,0)),
    hoodoo:("Mushroom hoodoo","capstone",None,(-5.179,-3.093,0,0)),
    shelf:("Painted shelf terraces","terrace",None,(0,-3.093,0,0)),
    fin:("Sawtooth ridge","erosion",None,(5.179,-3.093,0,0)),
}
proxies={
    "needle":[proxy(0,1.02,0,1.664,2.04,1.268),proxy(.514,3.018,0,.756,1.956,.69)],
    "arch":[proxy(s*1.53,1.241,0,1.19,2.482,1.179) for s in (-1,1)]+[proxy(.037,2.857,0,3.94,.75,1.181)],
    "hoodoo":[proxy(-.135,1.376,0,1.131,2.752,.982),proxy(-.32,3.138,0,2.381,.774,1.73)],
    "shelf":[proxy(.301*j+.074,j*.621+.34,-.251*j,2.656-.51*j,.68,2.08-.39*j) for j in range(3)],
    "fin":[proxy(-1.48+j*.839,.597+j*.343,0,.839,1.194+j*.686,1.083) for j in range(4)],
}
route=[(-7.933,0),(7.934,0)]
