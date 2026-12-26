from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


theme=["painted","tournament","archery"]
palette.extend("894735 ab6553 d89568 f6c6a8 cdd7e5 4771aa 443060 8f62a1".split())

title="Painted Tournament Archers"
category="animal"


def person(c,d,skin,hair,foot,grip,elbow,hand,slant,draw):
    for s in (-1,1):
        x,y=s*foot,s*.074
        box(x,y-.044,.069,.154,.291,.138,20)
        rod((x,y,.096),(x*.763,y-.071,.491),.079,21,6)
        rod((x*.763,y-.071,.491),(s*.103,0,.881),.087,17,7)
    paint(0,0,.766,[(0,.265),(.19,.168),(.521,.217),(.589,.12)],[[c,c,d],[c,d,c],[27]],9)
    pot(0,0,.945,[(0,.187),(.082,.19)],20,9)
    pot(0,0,1.319,[(0,.079),(.181,.071)],skin,7)
    paint(0,-.019,1.391,[(0,.081),(.114,.171),(.284,.133),(.346,.057)],[[skin],[skin],[hair]],8)
    pot(0,-.01,1.588,[(0,.178),(.127,.149),(.247,.047)],c,9)
    for s in (-1,1):
        rod((.041+s*.055,-.137,1.546),(.041+s*.055,-.179,1.546),.017,16,6)
    mid=(grip[0]*.56+.084,grip[1]*.5,grip[2]*.55+.511)
    for s,p,q in [(1,mid,grip),(-1,elbow,hand)]:
        rod((s*.138,0,1.282),p,.067,d,7)
        rod(p,q,.051,skin,7)
        pot(q[0],q[1],q[2]-.067,[(0,.04),(.059,.072),(.135,.048)],skin,6)
    x,y,z=grip
    for s in (-1,1):
        p=grip
        for j in range(1,5):
            u=j*.153
            q=(x+s*slant*u-.57*u*u,y,z+s*u)
            rod(p,q,.024,22 if j<4 else 27,6)
            p=q
        rod(q,hand if draw else (x-.214,y,z),.009,31,5)
    if draw:
        rod(hand,(x+.13,y,z),.018,31,6)
    else:
        rod((-.104,.124,.902),(.14,.188,1.48),.082,21,7)
        for j in range(3):
            rod((.14,.188,1.438),(.198+.043*j,.19,1.701+.037*j),.017,27,5)


def aim():
    person(25,26,35,20,.201,(.741,-.211,1.433),(-.396,-.178,1.427),(.045,-.211,1.433),0,True)


def low():
    person(29,28,34,17,.274,(.51,-.282,.919),(-.367,-.084,1.014),(-.057,-.237,.928),.431,False)


def salute():
    person(37,36,33,16,.179,(.449,-.11,1.693),(-.414,-.111,1.17),(.081,-.201,1.24),-.149,False)


def high():
    person(38,39,35,21,.287,(.716,-.19,1.685),(-.361,-.099,1.348),(.058,-.19,1.485),-.32,True)


def ready():
    person(24,22,34,20,.143,(.352,-.387,1.18),(-.348,-.28,1.079),(.138,-.387,1.18),.069,False)


def release():
    person(28,27,33,17,.33,(.804,-.136,1.271),(-.443,-.065,1.356),(-.199,-.228,1.641),.154,False)


items={
    aim:("Juniper draw","aim",(.468,1.808,.415),(-2.095,1.65,0,0)),
    low:("Rosewood rest","low",(.61,1.826,.468),(0,1.65,0,0)),
    salute:("Blue team salute","salute",(.433,1.827,.451),(2.095,1.65,0,0)),
    high:("Violet high arc","high",(.67,1.821,.419),(-2.095,-1.65,0,0)),
    ready:("Pine guard","ready",(.425,1.817,.521),(0,-1.65,0,0)),
    release:("Crimson release","release",(.696,1.809,.407),(2.095,-1.65,0,0)),
}
route=[(-3.597,0),(3.597,0)]
