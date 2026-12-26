from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","honey","cottage"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)



def comb(x,y,z,r,c):
    rod((x,y,z),(x,y-.079,z),r,21,6)
    rod((x,y-.078,z),(x,y-.097,z),r*.784,c,6)


def bee(x,y,z,r):
    bun(x,y,z,r,r*.716,21)
    for s in (-1,1):
        bun(x+s*r*.48,y+.25*r,z+.615*r,r*.511,r*.446,23)
    box(x,y-r,z,r*.294,r*.177,r*.942,17)

title="Cozy Beekeeper Cottage Modules"
category="structure"


def frame():
    for x in (-1.371,1.371):
        box(x,0,1.35,.258,.412,2.7,18)
        box(x,0,.182,.257,.514,.364,31)
    box(0,0,2.574,2.748,.45,.252,19)


def entry():
    frame()
    for x in (-1.035,1.035):
        box(x,0,1.231,.474,.238,2.462,22)
        box(x*.792,0,1.243,.134,.374,2.486,20)
    box(0,0,2.377,1.63,.372,.238,19)
    bee(0,-.226,2.446,.14)


def window():
    frame()
    box(0,0,1.23,2.601,.231,2.46,22)
    for j in range(6):
        a=j*pi/3
        comb(.606*cos(a),-.101,1.437+.606*sin(a),.343,24)
    comb(0,-.103,1.437,.348,25)
    box(0,-.23,.614,2.223,.341,.167,19)
    for x in (-.844,.844):
        pot(x,-.28,.694,[(0,.144),(.242,.181)],30,7)
        for j in range(3):bun(x+(j-1)*.087,-.282,.974+j*.049,.117,.126,25+j,6)


def wall():
    frame()
    box(0,0,1.235,2.55,.264,2.47,22)
    for j in range(3):box(0,-.137,.168+.29*j,2.551,.126,.269,19+j%2)
    for s in (-1,1):
        rod((s*.014,-.151,.823),(s*1.245,-.151,2.464),.096,18,4)
        comb(s*.89,-.131,1.306,.239,25)


def floor():
    box(0,0,.043,3,3,.086,18)
    for i in range(10):
        box(-1.35+.3*i,0,.103,.3,3,.034,19+i%2)
        for y in (-1.283,1.283):
            pot(-1.35+.3*i,y,.117,[(0,.024),(.0028,.024)],17,6)


def roof():
    for s in (-1,1):
        for j in range(8):
            y=s*(.09375+j*.1875)
            box(0,y,1.143-j*.149,3,.1875,.2,25 if j%2 else 26)
            for x in (-1.409,1.409):box(x,y,1.143-j*.149,.178,.1875,.2,21)
    box(0,0,1.277,3,.317,.133,19)
    box(.861,.491,1.187,.47,.424,.989,31)
    box(.861,.491,1.714,.559,.547,.194,17)


def gable():
    for i in range(8):
        w=3-.375*i
        box(0,0,.0745+i*.149,w,.197,.149,22)
        for s in (-1,1):box(s*(w-.296)*.5,-.113,.0745+i*.149,.296,.136,.149,18)
    comb(0,-.097,.489,.316,25)


items={
    entry:("Honeybee doorway","entry",None,(-3,2.544,0,0)),
    window:("Comb window","window",(3,2.7,.474),(0,2.544,0,0)),
    wall:("Cottage brace wall","wall",(3,2.7,.45),(3,2.544,0,0)),
    floor:("Honey oak floor","floor",(3,.12,3),(-3,-2.544,0,0)),
    roof:("Green shingle roof","roof",(3,1.251,3),(0,-2.544,0,0)),
    gable:("Golden gable","gable",(3,1.083,.271),(3,-2.544,0,0)),
}
proxies={"entry":[proxy(s*1.126,1.129,0,.748,2.258,.462) for s in (-1,1)]+[proxy(0,2.479,0,3,.442,.462)]}
route=[(-5.16,0),(5.17,0)]
