"""Maskfire. Red fox festival workshop."""
title="Maskfire   /   Lantern river"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
category="structure"
theme=["fantasy","medieval"]
palette.extend("251e38 462335 763843 b33b48 f85e40 fc9245 ffc65d ffe9a0 124758 14828b 5ac5ad b5784a 63344a".split())



def fox(x,y,z,r,c,paint=True):
    def disk(dx,dz,d,rad,color):
        rod((x+r*dx,y,z+dz*r),(x+r*dx,y-r*d,z+dz*r),rad*r,color,8)
    disk(0,0,.35,1,c)
    disk(0,-.547,.567,.453,c)
    for s in [-1,1]:
        loft([[(x+r*(s*u+i*w),y+r*j*v,z+r*h) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for u,w,v,h in [(.47,.423,.319,.42),(.878,.041,.111,1.423)]],c)
        if paint:
            disk(s*.421,.091,.406,.284,20)
            disk(s*.385,.066,.457,.166,16)
            for i in range(2):
                rod((x+s*r*.451,y-.354*r,z-r*(.242+i*.184)),(x+s*r*.784,y-.354*r,z-r*(.131+i*.184)),.054*r,19)
    if paint:disk(0,-.447,.614,.183,16)


def stand():
    pot(0,0,0,[(0,.396),(.069,.396),(.146,.208)],17,8)
    box(0,.048,.747,.111,.104,1.331,27)
    fox(0,0,1.244,.449,23)
    for s in [-1,1]:
        box(.347*s,0,.788,.071,.03,.714,19)
        box(.347*s,0,.552,.076,.038,.062,22)


def painting():
    for x in (-.741,.741):
        for y in (-.29,.29):box(x,y,.443,.082,.085,.886,17)
        box(x,0,.275,.086,.662,.09,18)
    box(0,0,.893,1.785,.854,.111,27)
    box(-.319,.156,1.168,.076,.125,.489,16)
    fox(-.319,.073,1.251,.293,23)
    for i,c in enumerate((19,24,22)):
        x=.218+i*.226
        pot(x,-.206,.948,[(0,.076),(.177,.094)],17,8)
        pot(x,-.206,1.124,[(0,.077),(.006,.077)],c,8)
    pot(.547,.212,.948,[(0,.09),(.28,.118)],25,8)
    for j in range(5):
        x=.454+j*.044
        rod((.547,.212,1.082),(x,.22,1.48+j%2*.092),.014,27)
        rod((x,.22,1.48+j%2*.092),(x,.22,1.557+j%2*.092),.029,16)


def mould():
    box(0,0,.072,.967,.582,.144,18)
    box(0,.084,.351,.168,.153,.424,17)
    fox(0,.019,.549,.387,27,False)


def ribbons():
    box(0,0,.055,1.287,.68,.11,17)
    for i,c in enumerate([19,22,25]):
        x=(i-1)*.412
        h=.235+i*.106
        pot(x,.12,.102,[(0,.193),(.045,.193),(.046,.127),(h,.127),(h+.001,.193),(h+.046,.193)],27,10)
        pot(x,.12,.145,[(0,.171),(h-.044,.171)],c,10)
        pot(x,.12,h+.139,[(0,.052),(.119,.052)],16,8)
        box(x+.127,-.087,.147+h/2,.022,.412,h-.06,c)


def rack():
    for x in (-.963,.963):
        box(x,0,.066,.226,.749,.132,16)
        box(x,0,.963,.102,.102,1.913,18)
    for i in (0,1):
        z=.516+.91*i
        box(0,0,z,2.249,.132,.14,27)
        for j,c in enumerate([23,26,22]):
            fox((j-1)*.68,-.063,z,.283,c if i else 27,bool(i))


def drum():
    pot(0,0,0,[(0,.468),(.158,.491),(.462,.543),(.873,.471)],19,12)
    for z in [0,.801]:pot(0,0,z,[(0,.509),(.091,.509)],16,12)
    pot(0,0,.889,[(0,.457),(.014,.457)],23,12)
    for j in range(12):
        a=j*pi/6
        p=(.574*cos(a),.574*sin(a),.451)
        for s in [-1,1]:
            t=a+s*pi/12
            rod((.491*cos(t),.491*sin(t),.055),p,.02,22)
            rod((.491*cos(t),.491*sin(t),.847),p,.02,22)
    for i in range(2):rod((-.381,-.221+i*.169,.932),(.338,.079+i*.169,.932),.035,27,8)


items={
    stand:("Fox mask","ribbon stand",(.476,1.698,.323),(-2.84,1.466,0,0)),
    painting:("Painting bench","pigment pots",(1.766,.937,.826),(0,1.466,0,0)),
    rack:("Drying display","carved faces",(2.021,1.812,.311),(2.84,1.466,0,0)),
    mould:("Paper mould","bare wood",None,(-2.84,-1.332,0,0)),
    ribbons:("Ribbon holder","tape spools",None,(0,-1.332,0,0)),
    drum:("Parade drum","laced shell",(.918,.884,.916),(2.84,-1.332,0,0)),
}
route=[(-4,0),(4,0)]
