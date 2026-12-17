"""Gypslight. Warm satin crystals on ochre shale."""
title="Gypslight   /   Flower caves"
from source.mesh import box,pot,rod,loft,palette
from math import sin,cos,pi
category="structure"
theme=["fantasy","cave"]
palette.extend("272537 403140 694443 976344 bf8952 dea85c 796468 b99479 d1a782 e6caa0 f7e0ba fff1d9 37485b 437479 94c2ab".split())


def shale(x,y,r,h,c=18):
    pot(x,y,0,[(0,r*.896),(h*.659,r),(h,r*.718)],c,7)


def blade(x,y,z,t,width,h,lean,c,b=.24):
    def ring(w,d,f):
        return [(x+i*w*cos(t)-j*d*sin(t)+lean*f*sin(t),
                 y+i*w*sin(t)+j*d*cos(t)-lean*f*cos(t),
                 z+h*f) for i,j in [(1,0),(.721,1),(-.788,1),(-1,0),(-.721,-1),(.788,-1)]]
    loft([ring(width*.673,width*b,0),ring(width,width*b,.818),ring(.051*width,.019*width,1)],c)


def fan():
    shale(0,0,.764,.32)
    for i in range(9):
        a=2*pi*i/9
        blade(.322*sin(a),-.322*cos(a),.193,a,.236,1.724-(i*5%7)*.182,.346+.047*i,24+i%4)
    blade(0,0,.174,1,.269,2.085,.118,27)


def flower():
    shale(0,0,.546,.273,19)
    for i in range(7):
        a=i*2*pi/7
        def point(j):
            d=.119+.054*j+.292*(1-cos(j*.516))
            return (d*cos(a),d*sin(a),.201+.047*j+(.451+.064*(i%3))*sin(j*.516))
        for j in range(7):
            rod(point(j),point(j+1),.088-j*.007,24+i%4)
    for i in range(5):
        a=i*2*pi/5
        blade(.12*cos(a),.12*sin(a),.21,a,.102,1.134+i*.034,.13,26+i%2)


def needles():
    for i in range(6):
        x=(i-2.5)*.413
        y=.147*(-1)**i
        shale(x,y,.422,.227,17+i%3)
        for j in range(6):
            a=j*pi/3
            blade(x+.197*sin(a),y-.197*cos(a),.156,a,.038,.231+.112*((i*3+j*5)%9),.131,24+(i+j)%4,.57)


def twin():
    shale(0,0,.758,.371,19)
    for s in [-1,1]:
        blade(s*.174,0,.239,s*1.53,.401,2.94+.283*s,.494,25+s,.443)
        for j in range(3):
            blade(.307*s,(j-1)*.317,.177,s*1.53,.193,1.391-.327*j,.57,26+j%2)

def ledge():
    for i in range(4):
        x=(i-1.5)*.602
        h=.365+i*.109
        shale(x,.032,.577,h,17+i%2)
        pot(x,.032,h*.857,[(0,.458),(.319,.542)],23,7)
        for j in range(8):
            a=j*pi/8
            rod((x+.41*cos(a),-.381*sin(a),h*.846),(x+.491*cos(a),-.502*sin(a),h*.865+.322),.067,24+(i+j)%4,5)
        pot(x,.032,h*.857+.312,[(0,.582),(.173,.547),(.219,.453)],19,7)


def crust():
    for i in range(7):
        x=(i-3)*.278
        h=.296+.113*(i*3%5)
        shale(x,.053,.343,h,18+i%2)
        for j in range(7):
            y=.184-(j*.063)
            rod((x,y,h*.759),(x+.123,y-.1,h+.054*(j%3)),.063,24+(i+2*j)%4,5)


items={
    twin:("Split spire","paired crystal",(.885,2.94,.707),(-3.622,1.82,0,0)),
    ledge:("Satin ledge","spar band",(2.554,.964,.823),(0,1.82,0,0)),
    fan:("Ivory fan","bladed growth",(.961,1.672,.881),(3.622,1.82,0,0)),
    needles:("Crystal garden","slender needles",None,(-3.622,-1.82,0,0)),
    flower:("Cave blossom","curling petals",None,(0,-1.82,0,0)),
    crust:("Fibrous crust","shale seam",None,(3.622,-1.82,0,0)),
}
route=[(-5,0),(5,0)]
