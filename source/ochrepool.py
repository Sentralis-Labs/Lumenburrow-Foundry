"""Ochrepool. Seasonal waterhole."""
title="Ochrepool   /   Dry season"
from source.mesh import box,rod,pot,loft,palette
from math import sin,cos,pi
palette.extend("492c38 784038 a35436 c97644 e69e53 f6ca75 485136 697037 98893a c1a144 d5bc63 fce490".split())
category="structure"


def mud():
    for i in range(3):
        loft([[(r*cos(j*pi/7),r*.68*sin(j*pi/7),h) for j in range(14)] for r,h in [(1.82-.247*i,.111*i),(1.833-.247*i,.086+.111*i),(1.63-.247*i,.173+.111*i)]],17+i)
    for i in range(7):
        a=i*pi/4
        pot(.926*cos(a),.586*sin(a),.366,[(0,.144),(.102,.119),(.187,.038)],18,6)


def erosion():
    for i in range(7):
        x=(i-3)*.494
        y=.186*sin(5*i)
        h=.942+.287*cos(2*i)
        pot(x,y,0,[(0,.57),(.362,.473),(h,.347)],18,7)
        pot(x,y,h-.039,[(0,.352),(.112,.381),(.159,.342)],20,7)
        for j in [-1,1]:
            rod((x+j*.123,y-.217,h+.061),(x+j*.119,y-.41,h-.238-.163*abs(sin(i+2*j))),.031,17,5)


def stack():
    for i in range(6):
        r=1.165-.111*i+.256*sin(4*i)
        pot(.188*cos(i),.117*sin(i),.461*i,[(0,r),(.089,r+.114),(.398,r),(.498,r-.123)],17+i%3,7)


def rub():
    pot(0,0,0,[(0,.58),(.232,.341),(.677,.289),(.812,.231),(1.693,.194),(2.116,.277),(2.371,.204)],17,8)
    pot(0,0,.729,[(0,.264),(.524,.231),(.96,.198)],20,8)
    rod((.046,0,1.905),(.591,-.078,2.297),.134,16)
    for i in range(7):
        a=i*pi/3.5
        pot(.542*cos(a),.427*sin(a),0,[(0,.182),(.152,.129)],18+i%2,5)


def cracked():
    for i in range(-2,3):
        for j in range(-2,3):
            if abs(i)+abs(j)>3:continue
            x,y=.578*i+.289*(j%2),.501*j
            h=.077+.048*cos(i*3+j)
            loft([[(x+r*sin(k*pi/3)+.063*sin((y+.334*cos(k*pi/3))*5.3),y+r*cos(k*pi/3)+.051*sin((x+.334*sin(k*pi/3))*4.5),z) for k in range(6)] for r,z in [(.317,0),(.302,h),(.278,h+.033)]][::-1],18+int((i+2*j)%4==0))


def colony():
    pot(0,0,0,[(0,.412),(.601,.269),(2.741,.157)],16,6)
    for i in range(5):
        a=i*2.4
        x,y=cos(a),sin(a)
        z=2.276+i*.311
        rod((0,0,1.529+.267*i),(1.816*x,1.816*y,z),.094,16,6)
        pot(1.625*x,1.625*y,z-.036,[(0,.474),(.378,.926),(.536,.662)],23+i%2,7)
        for j in range(2):
            t=.874+j*.581
            h=z-(1.816-t)*(.747+.044*i)/1.816
            rod((t*x,t*y,h),(t*x,t*y,h-.311),.032,25,5)
            pot(t*x,t*y,h-.656,[(0,.089),(.19,.196),(.298,.147),(.437,.037)],25+j%2,6)
            rod((t*x,t*y,h-.49),(t*x,t*y-.189,h-.49),.071,16,6)


items={
    mud:("Mud shelf","basin terrace",(3.221,.283,2.191),(-2.676,-1.779,0,0)),
    erosion:("Gullied bank","dry creek",(3.588,.983,.768),(2.974,2.403,0,0)),
    stack:("Sandstone stack","red strata",(1.871,2.683,1.828),(-4.436,1.162,0,0)),
    rub:("Polished post","elephant rub",(.52,2.146,.545),(1.433,-.727,0,0)),
    cracked:("Shrunken clay","earth patch",None,(3.721,-1.994,0,0)),
    colony:("Weaver colony","pendant nests",(.47,2.562,.47),(-1.529,1.934,0,0)),
}
route=[(0,3.236),(0,-3.123)]
