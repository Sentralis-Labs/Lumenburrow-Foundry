from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("392347 6c3e56 a65845 ca6a35 ea9832 f4c359 f8dc94 fff2ce 163659 11526d 117f89 1eb2a9 5adbd3 a4f2df fff8da a2b557 e24a33 f9825d d83862 863847".split())
theme=["stylized","mineral","spring"]



title="Stylized Geothermal Terraces"
category="structure"


def basin(x,y,z,w,d,h,c=27,n=13,phase=0):
    def point(j,r,t):
        a=2*pi*j/n
        r*=1+.045*sin(3*a+phase)+.037*cos(5*a-phase)
        return x+r*w*cos(a),y+r*d*sin(a),z+t*h
    layers=[(0,.847,18),(.26,.955,19),(.68,.981,21),(.87,1,22)]
    rings=[[point(j,r,t) for j in range(n)] for t,r,k in layers]
    start=len(faces)
    loft(rings,c)
    faces[start]=(faces[start][0],18)
    for i,(_,_,k) in enumerate(layers[:-1]):
        for j in range(n):
            idx=start+2+i*n+j
            faces[idx]=(faces[idx][0],k if j%4 else k+1)
    for j in range(n):
        loft([[point(j,.804,t),point(j,1,t),point(j+1,1,t),point(j+1,.804,t)] for t in (.845,1.0+.074*(j%3))],23 if j%3 else 22)
    for r,t,col in [(.76,.881,c+1),(.563,.89,c),(.399,.899,c-1)]:
        loft([[point(j,r,a) for j in range(n)] for a in (.86,t)],col)


def vent(x,y,z,r,h):
    pot(x,y,z,[(0,r),(.27*h,.823*r),(.68*h,.524*r),(.937*h,.463*r)],19,9)
    pot(x,y,z+.73*h,[(0,.519*r),(.08*h,.527*r)],21,9)
    pot(x,y,z+.92*h,[(0,.53*r),(.08*h,.592*r)],22,9)
    pot(x,y,z+.998*h,[(0,.374*r),(.009*h,.363*r)],16,9)


def eye():
    basin(0,0,0,1.351,1.114,.474,26,17)
    for i in range(4):
        a=i*.354
        vent(1.173*cos(a),.945*sin(a),.352,.154+i*.027,.308+.088*i)


def tier():
    basin(0,0,0,1.514,1.247,.497)
    basin(-.197,.294,.414,1.074,.86,.438,26,12,1)
    basin(-.394,.536,.769,.731,.548,.408,27,11,2)


def cones():
    basin(0,0,0,1.203,.943,.316,21,11)
    for x,y,r,h in [(-.481,.168,.551,1.542),(.371,.196,.512,2.264),(.147,-.416,.347,1.053)]:
        vent(x,y,.239,r,h)


def twins():
    basin(-.548,.144,0,.882,.948,.51)
    basin(.542,-.123,.004,.898,.819,.364,20,14,.561)


def shelf():
    basin(0,0,0,1.248,1.102,.583,25,15,1)
    for i in range(9):
        a=i*pi/8
        h=.77+sin(a*3)*.26+sin(a)*.71
        x,y=1.098*cos(a),.932*sin(a)
        pot(x,y,.355,[(0,.246),(h,.261)],18+i%3,6)
        pot(x,y,.338+h,[(0,.267),(.121,.252)],22,6)


def steps():
    basin(0,0,0,1.592,1.039,.381,26,15,.643)
    for i in range(4):
        x,y=-.935+i*.604,.219*(-1)**i
        pot(x,y,.273,[(0,.288),(.227+.07*i,.311)],19,8)
        pot(x,y,.484+.07*i,[(0,.337),(.061,.298)],23,8)


items={
    eye:("Turquoise eye","geyser",(2.179,.484,1.859),(-3.86,2.673,0,0)),
    tier:("Travertine stairs","terrace",None,(0,2.673,0,0)),
    cones:("Fumarole cluster","vent",(1.727,1.86,1.259),(3.86,2.673,0,0)),
    twins:("Twin mineral wells","pools",(2.582,.451,1.331),(-3.86,-2.673,0,0)),
    shelf:("Basalt spring","columns",None,(0,-2.673,0,0)),
    steps:("Calcite crossing","stones",(2.734,.537,1.458),(3.86,-2.673,0,0)),
}
proxies={
    "tier":[proxy(0,.218,0,2.703,.436,2.122),proxy(-.197,.61,-.294,1.947,.348,1.462),proxy(-.394,.947,-.536,1.283,.326,.941)],
    "shelf":[proxy(0,.273,0,2.276,.546,1.971),proxy(0,1.021,-.802,1.794,.95,.571)],
}
route=[(-5.88,0),(5.884,0)]
