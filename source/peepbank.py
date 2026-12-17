"""Peepbank. Static freshwater life, enlarged fantasy scale."""
title="Peepbank   /   Pool life"
from source.mesh import pot,rod,loft,palette
from math import pi,sin,cos
palette.extend("241d32 40394a 775042 9e703d cfa25b f2cf7e 517139 8fbd42 cfe669 197373 59afa1 d0ebbe e88039 b74137".split())
category="animal"
theme=["nature","wetland"]


def oval(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*2*pi/n),y+d*r*sin(i*2*pi/n),z+h*t)
           for i in range(n)] for t,r in [(-1,.46),(-.29,1),(.52,.909),(1,.37)]],c)


def eyes(x,y,z,c):
    for s in [-1,1]:
        oval(x*s,y,z,.056,.052,.057,c,6)
        oval(x*s,y-.033,z,.036,.033,.038,16,5)
        pot(x*s-.008,y-.064,z+.009,[(0,.011),(.013,.008)],8,4)


def squat(w,h,c):
    oval(0,.038,h,w,.238,h,c)
    oval(0,-.138,h*1.22,w*.946,.155,h*.864,c)
    oval(0,-.156,h*.832,w*.881,.158,h*.404,21)
    eyes(w*.614,-.191,h*1.952,15)
    for s in [-1,1]:
        oval(s*w,.114,.091,.108,.175,.091,c)
        rod((s*w*.683,-.093,h),(s*(w+.058),-.243,.044),.047,c,5)
        for j in [-1,0,1]:
            p=(s*(w+.065+.051*j),-.321+.018*j*j,.021)
            rod((s*(w+.058),-.243,.034),p,.016,28)
            oval(*p,.025,.026,.021,28,5)


def peeper():
    squat(.168,.147,23)
    for s in [-1,1]:
        rod((.121*s,-.152,.231),(.104*s,.155,.246),.023,22)


def toad():
    squat(.239,.112,18)
    for j in range(7):
        a=j*2*pi/7
        oval(.144*cos(a),.03+.168*sin(a),.196,.033,.037,.031,19+j%2,5)


def crawler(c,w):
    oval(0,0,.081,w,.312,.081,c)
    oval(0,-.282,.092,.138,.146,.081,c)
    eyes(.072,-.326,.151,21)
    for s in [-1,1]:
        for y in [-.172,.184]:
            rod((0,y,.079),(s*.202,y+.064,.049),.042,c,5)
            oval(s*.213,y,.029,.042,.088,.029,c,5)


def crest():
    crawler(25,.086)
    rod((0,.178,.08),(.052,.524,.075),.063,25,6)
    rod((.052,.524,.075),(.237,.676,.043),.037,26,5)
    for j in range(9):
        h=.133+.144*sin(pi*(j+1)/10)
        pot(0,-.203+.055*j,.102,[(0,.044),(h-.088,.007)],28+j%2,4)


def spotted():
    crawler(16,.126)
    rod((0,.198,.081),(-.109,.427,.078),.074,16,6)
    rod((-.109,.427,.078),(-.391,.477,.059),.051,16,6)
    for j in range(10):
        oval(.067*(-1)**j,-.188+.043*j,.142,.034,.042,.022,15,5)


def school():
    for j in range(4):
        x=(j-1.5)*.18
        y=.113*sin(j*4)
        oval(x,y,.052,.065,.092,.052,17)
        rod((x,y+.052,.046),(x+.062,y+.251,.035),.033,25,5)
        for s in [-1,1]:
            pot(x+.032*s,y-.052,.082,[(0,.015),(.017,.009)],21,5)


def spawn():
    for j in range(10):
        x=(j-4.5)*.085
        y=.112*sin(j*.974)
        oval(x,y,.081,.089,.089,.081,26,6)
        oval(x,y-.016,.139,.046,.046,.041,16,6)


items={
    peeper:("Tree frog","orange toe pads",None,(-1.36,.941,0,0)),
    toad:("Common toad","warty back",None,(0,.941,0,0)),
    school:("Tadpole school","juvenile frogs",None,(1.36,.941,0,0)),
    crest:("Crested newt","orange sail",None,(-1.36,-1.133,0,0)),
    spotted:("Fire salamander","yellow spots",None,(0,-1.133,0,0)),
    spawn:("Spawn ribbon","frog eggs",None,(1.36,-1.133,0,0)),
}
route=[(-2,0),(2,0)]
