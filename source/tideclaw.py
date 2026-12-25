"""Tideclaw. Intertidal animals on the cold coast."""
title="Tideclaw   /   Low tide"
from source.mesh import box,rod,pot,loft,palette
from math import sin,cos,pi
palette.extend("162437 28394b 425568 697b80 a8b3a3 f2d999 e6a553 a46138 873534 c64c37 f47b4c 1c4d58 30797b 58ac9a 7d4860".split())
theme=["coastal","nature"]

category="animal"


def shell(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*pi*2/n),y+d*r*sin(i*pi*2/n),z+v*h) for i in range(n)]
          for r,v in [(.781,0),(1,.425),(.521,1)]],c)


def feet(x,y,u,v,c):
    for s in [-1,1]:
        for j in range(4):
            a=y+j*.039
            b=a+(j-1.5)*.037
            k=(s*(x+u),b,.084)
            end=(s*(x+u*1.34),b+(j-1.5)*.023,.014)
            rod((s*x,a,.068),k,v,c)
            rod(k,end,v*.743,c+1)
            pot(end[0],end[1],0,[(0,.008),(.022,.011)],c+1,4)


def lobster():
    shell(0,-.043,.036,.104,.184,.148,17,10)
    feet(.069,-.121,.128,.019,27)
    for j in range(6):
        y=.114+j*.048
        w=.088-.006*j
        shell(0,y,.029,w,.039,.113-.01*j,27+j%2,6)
    for j in range(5):
        a=(j-2)*.421
        rod((0,.341,.049),(.181*sin(a),.341+.161*cos(a),.047),.039,28+j%2,5)
    for s in [-1,1]:
        shell(.047*s,-.185,.119,.024,.024,.033,16,6)
        rod((.031*s,-.163,.107),(.067*s,-.369,.187),.007,23)
        rod((.067*s,-.369,.187),(.161*s,-.572,.156),.004,22)
        rod((.071*s,-.139,.086),(.188*s,-.18,.129),.037,27,6)
        rod((.188*s,-.18,.129),(.248*s,-.281,.115),.047,28,6)
        r=.086+s*.021
        shell(.237*s,-.331,.051,r,.135,.122,27,8)
        rod(((.23+r*.61)*s,-.388,.108),(.219*s,-.502,.127),.034,28)
        rod((.182*s,-.372,.11),(.163*s,-.476,.108),.031,25)


def crab():
    shell(0,0,.037,.214,.132,.133,24,10)
    feet(.134,-.063,.127,.016,24)
    for s in [-1,1]:
        shell(.092*s,-.098,.116,.023,.025,.047,16,6)
        rod((.161*s,-.053,.084),(.216*s,-.153,.102),.039,25,6)
        rod((.216*s,-.153,.102),(.141*s,-.198,.169),.046,25,6)
        shell(.115*s,-.188,.134,.068,.05,.083,26)
        rod((.091*s,-.195,.172),(.039*s,-.188,.214),.021,21)
        rod((.098*s,-.196,.192),(.073*s,-.181,.247),.022,21)
    for j in range(5):
        shell((j-2)*.052,.034,.147,.021,.021,.019,25,5)


def limpets():
    pot(0,0,0,[(0,.31),(.083,.352),(.169,.284)],18,7)
    for j in range(5):
        t=j*pi*.4
        x,y=.188*cos(t),.188*sin(t)
        r=.089+.017*(j%2)
        loft([[(x+r*d*cos(i*pi/6)+a,y+r*.789*d*sin(i*pi/6),z) for i in range(12)]
              for d,z,a in [(1,.158,0),(.911,.212,0),(.113,.328,.042)]],20+j%2)
        for i in range(4):
            a=i*pi/2
            rod((x+.902*r*cos(a),y+.713*r*sin(a),.214),(x+.043,y,.33),.007,23)

def star():
    pot(0,0,0,[(0,.082),(.037,.091),(.059,.063)],30,10)
    for j in range(5):
        def p(i):
            a=2*pi*j/5+.186*sin(i*.727+j)
            d=.059+i*.043
            return (d*cos(a),d*sin(a),.031)
        for i in range(9):
            rod(p(i),p(i+1),.027-i*.002,30 if i%3 else 26,5)
        rod((0,0,.059),p(1),.011,21)


def chiton():
    shell(0,0,0,.144,.303,.067,23,16)
    for i in range(8):
        y=(i-3.5)*.064
        r=.114-.004*(i-3.5)**2
        loft([[(x*r,y+t*d,h) for x,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for r,d,h in [(r,.031,.033),(r*.91,.032,.072),(r*.45,.026,.091)]],27+i%2)
        box(0,y-.014,.091,r*.679,.012,.006,29)
    for j in range(20):
        a=j*pi/10
        pot(.121*cos(a),.257*sin(a),.016,[(0,.018),(.037,.013)],22,4)


def anemone():
    pot(0,0,0,[(0,.185),(.077,.121),(.222,.193)],24,12)
    pot(0,0,.215,[(0,.194),(.033,.141)],26,10)
    for j in range(24):
        a=j*2.4
        r=.061+.045*(j%3)
        x,y=r*cos(a),r*sin(a)
        p=(1.53*x,1.53*y,.302+.036*(j%4))
        q=(p[0]-.037*sin(a),p[1]+.037*cos(a),p[2]+.101)
        rod((x,y,.211),p,.026,25)
        rod(p,q,.017,26)
        pot(q[0],q[1],q[2]-.01,[(0,.023),(.021,.009)],21,4)


items={
    lobster:("Blue lobster","claw pair",None,(-1.377,.944,0,0)),
    crab:("Shore crab","wide shell",None,(0,.944,0,0)),
    limpets:("Sea limpets","rock colony",None,(1.377,.944,0,0)),
    star:("Brittle star","five arms",None,(-1.377,-.877,0,0)),
    chiton:("Chiton","eight plates",None,(0,-.877,0,0)),
    anemone:("Sea anemone","tentacle crown",None,(1.377,-.877,0,0)),
}
route=[(-2,0),(2,0)]
