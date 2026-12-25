"""Caneshade. Tropical cane terraces and irrigation."""
title="Caneshade   /   Cane harvest"
from source.mesh import box,rod,pot,palette,loft,face
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("45292c 744132 96533a b37242 d59656 f7bf59 ffe395 364b2e 597432 85a939 bad147 36635b 408c83 72b596".split())
theme=["rural","tropical"]
category="structure"


def blade(x,y,z,a,l,h,c):
    p=(x,y,z)
    r=(x+.5*l*cos(a),y+.5*l*sin(a),z+.249)
    q=(x+l*cos(a),y+l*sin(a),z+h)
    t=(r[0]-.092*sin(a),r[1]+.092*cos(a),r[2]-.045)
    u=(r[0]+.092*sin(a),r[1]-.092*cos(a),r[2]-.045)
    face([p,u,r],c)
    face([p,r,t],c+1)
    face([r,u,q],c)
    face([r,q,t],c+1)
    face([p,t,u],c)
    face([u,t,q],c)


def cane():
    for j in range(3):
        x,y=.171*cos(2.11*j),.171*sin(2.11*j)
        z=1.799+.265*j
        pot(x,y,0,[(0,.061),(z,.049)],24+j%2,5)
        for i in range(3):
            pot(x,y,z*.269*(i+1),[(0,.063),(.048,.063)],21,4)
        for i in range(5):
            blade(x,y,z-.161+.04*i,2.387*i+j,.869-.067*i,-.497+.229*i,23+(i+j)%3)


def ridge():
    ring=[(-.39,0),(.39,0),(.39,.129),(.223,.314),(-.223,.314),(-.39,.129)]
    for i in range(4):
        x=i*.75-1.5
        box(x+.375,0,.049,.75,1.28,.098,17)
        loft([[(a,y,z) for y,z in ring] for a in [x,x+.75]],17+i%2)
    for i in range(12):
        x=-1.326+.24*i
        pot(x,.413*(-1)**i,.081,[(0,.146),(.117,.074)],18+i%2,5)


def stubble():
    for i in range(8):
        x,y=(i%4-1.5)*.201,.091*(-1)**i
        z=.161+.106*sin(i)
        pot(x,y,0,[(0,.061),(z,.059)],24,6)
        pot(x,y,z-.009,[(0,.062),(.013,.058)],22,6)
    for j in range(4):
        blade(.123,.094,.031,j*1.573,.487,.012,24)


def drain():
    box(0,0,.061,2.46,1.781,.122,17)
    for s in [-1,1]:
        box(0,s*.723,.329,2.46,.337,.588,19)
        for i in range(6):
            x=(i-2.5)*.409
            box(x,s*.741,.69,.396,.469,.161,20+i%2)
    box(0,0,.174,2.46,1.117,.126,28)
    for x,y in [(-.856,.281),(-.127,-.37),(.543,.172)]:
        box(x,y,.239,.463,.043,.008,29)
    for j in range(4):
        box((j-1.5)*.361,0,.856,.351,1.871,.172,18+j%2)

def screen():
    for x in [-1.377,0,1.377]:
        pot(x,0,0,[(0,.109),(2.102,.089),(2.25,.02)],17,6)
        for z in [.396,1.849]:
            pot(x,0,z,[(0,.121),(.136,.119)],21,6)
    for k in range(7):
        for s in [-1,1]:
            x=.681*s
            z=.336+.236*k
            for j in range(4):
                u=x-.692+.346*j
                rod((u,.073*(-1)**j,z),(u+.346,-.073*(-1)**j,z),.103,18+(k+j)%3)
    box(0,0,2.046,3,.171,.098,19)


def bundle():
    for j in range(3):
        for i in range(4-j):
            y=(i-1.5+j*.5)*.104
            x=.731+.067*cos(j+i)
            z=.061+j*.091
            rod((-x,y,z),(x,y,z),.061,24+i%3,6)
            for s in [-1,1]:
                rod((s*x,y,z),(s*(x+.013),y,z),.051,22,6)
    for s in [-1,1]:
        loop=[(-.262,.015),(.262,.015),(.091,.312),(-.091,.312)]
        for a,b in zip(loop,loop[1:]+loop[:1]):
            rod((s*.423,*a),(s*.423,*b),.015,17,8)


items={
    cane:("Cane stool","standing crop",None,[(x,1.277,.314,j*67) for j,x in enumerate([-2.11,-1.241,-.398,.497])]),
    ridge:("Furrow bed","earth bank",(3,.249,1.075),[(x,1.277,0,0) for x in [-1.5,1.5]]),
    stubble:("Cut shoots","harvest stumps",None,[(x,1.277,.314,0) for x in [1.468,2.524]]),
    drain:("Ditch culvert","water channel",(2.457,.808,1.773),(1.715,-.871,0,0)),
    screen:("Woven windbreak","field fence",(3,2.077,.173),[(x,2.431,0,0) for x in [-1.5,1.5]]),
    bundle:("Bound cane","cut stalks",None,(-1.473,-.822,0,19)),
}
route=[(-3.19,2.457),(3.158,2.457)]
categories={"cane":"vegetation"}
