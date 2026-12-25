"""Rainfold. Understory leaves and flowers in saturated jade."""
title="Rainfold   /   Below the canopy"
from source.mesh import face,rod,pot,palette
from math import pi,cos,sin
palette.extend("392734 6d3d30 a95c33 1c4736 246044 328248 6aaa3e b4d443 1e8580 73cf98 a7344c e65333 ff9837 ffda63".split())
category="vegetation"
theme=["rainforest","fantasy"]


def leaf(p,a,l,w,h,b,c):
    x,y,z=p
    def v(u,t,k):
        return x+l*u*cos(a)-t*w*sin(a),y+l*u*sin(a)+t*w*cos(a),z+h*u+k*b
    edge=[p,v(.29,-.85,.7),v(.68,-1,.8),v(1,0,0),v(.68,1,.8),v(.29,.85,.7)]
    for i in range(6):
        face([edge[i-1],edge[i],v(.51,0,1.33)],c if i<4 else c+1)
        face([edge[i],edge[i-1],v(.51,0,.4)],c)


def stilt():
    for i in range(6):
        a=pi*i/3
        pot(.503*cos(a),.503*sin(a),0,[(0,.081),(.132,.067)],17,4)
        rod((.503*cos(a),.503*sin(a),.073),(0,0,.839),.072,17+i%2)
    pot(0,0,.658,[(0,.147),(1.264,.087),(1.471,.142)],20,7)
    for i in range(9):
        leaf((0,0,2.083),2.399*i,1.198-.048*i,.182,-.726+.211*i,.359,20+i%3)


def shield():
    for j in range(3):
        a=j*2.094
        p=(.492*cos(a),.492*sin(a),.593+j*.048)
        rod((0,0,.032),p,.026,20,3)
        for i in range(3):
            for s in [-1,1]:
                t=.3+i*.211
                leaf(tuple(u*t for u in p),a+s*.998,.384-i*.075,.079,.093,.057,20+(i+j)%3)
        leaf(p,a,.218,.087,.041,.062,21)
    pot(0,0,0,[(0,.121),(.091,.071)],19,4)


def trap():
    pot(0,0,0,[(0,.164),(.109,.094),(.919,.039)],19,6)
    for j in range(3):
        a=2.094*j
        z=.251+j*.146
        x,y=.419*cos(a),.419*sin(a)
        rod((0,0,z+.166),(x,y,z+.067),.035,22)
        pot(x,y,z-.229,[(0,.053),(.064,.116),(.233,.075),(.335,.128),(.373,.138)],26+j%2,4)
        pot(x,y,z+.14,[(0,.099),(.004,.103)],16,4)
        leaf((x+.091*cos(a),y+.091*sin(a),z+.132),a,.171,.087,.106,.069,27)
        leaf((0,0,.743),a+.626,.519,.173,.146,.218,20+j%2)

def fan():
    pot(0,0,0,[(0,.143),(.219,.091)],20,6)
    for j in range(11):
        a=(j-5)*.248
        x,y,z=.924*sin(a),.061*(j%2),.247+1.106*cos(a)
        rod((0,0,.134),(x*.632,0,z*.69),.021,23,3)
        def blade(t,d,v):
            return (d*sin(t),v,.207+d*cos(t))
        p=blade(a,.415,-.013)
        r=blade(a-.143,1.021,.031)
        q=blade(a,1.365-.028*(j%3),.048)
        l=blade(a+.143,1.021,.031)
        edge=[p,l,q,r]
        for i in range(4):
            face([edge[i-1],edge[i],blade(a,.854,-.114)],20+j%3)
            face([edge[i],edge[i-1],blade(a,.854,.079)],20+j%2)


def ginger():
    pot(0,0,0,[(0,.154),(.114,.11)],19,5)
    for j in range(8):
        leaf((0,0,.083),2.399*j,.658-.043*j,.154,.041+.118*j,.191,20+j%2)
    for i in range(2):
        x=.158*(2*i-1)
        z=.787+i*.324
        rod((0,0,.042),(x,0,z+.513),.027,21)
        for j in range(6):
            s=1 if j%2 else -1
            leaf((x*(z+.081*j-.042)/(z+.513-.042),0,z+.081*j),0 if s>0 else pi,.203-.016*j,.086,.143,.038,26+j//3)


def pool():
    pot(0,0,0,[(0,.207),(.069,.142),(.233,.216)],24,8)
    pot(0,0,.228,[(0,.181),(.016,.182)],25,8)
    for j in range(16):
        a=2.399*j
        p=(.187*cos(a),.187*sin(a),.129)
        leaf(p,a,.387-.019*j,.127,.045+.039*j,.162,19+j%4)


items={
    stilt:("Stilt palm","aerial roots",(.472,1.896,.473),(-1.568,.893,0,0)),
    shield:("Shield fern","split frond",None,(-1.521,-.994,0,0)),
    trap:("Pitcher vine","carnivorous cups",None,(.366,.789,0,0)),
    fan:("Pleat fan","palm blades",None,(2.113,.749,0,14)),
    ginger:("Torch ginger","scarlet bracts",None,(.193,-.933,0,23)),
    pool:("Rain rosette","water tank",None,(1.863,-.864,0,0)),
}
route=[(-2.481,1.934),(2.589,1.934)]
