"""Stylized Alpine Hares. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "animal"
theme = ["stylized","alpine","hare"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("261f34 633d44 b9714b e59f62 f8c082 fff1d7 174857 287b70 f7b13b 645c7c abcecf f37880".split())
sides = (-1,1)



title = "Stylized Alpine Hares"

def oval(x,y,z,w,d,h,c,n=6,dx=0,dy=0):
    loft([[(x+w*r*cos(2*pi*i/n)+dx*t,y+d*r*sin(2*pi*i/n)+dy*t,z+h*t)
           for i in range(n)] for t,r in [(-1,.31),(-.34,.984),(.31,1),(1,.29)]],c)


def head(x,y,z,c,ears,sleep=False):
    oval(x,y,z,.141,.142,.139,c,8)
    oval(x,y-.108,z-.042,.092,.079,.064,W)
    oval(x,y-.181,z-.026,.026,.017,.016,C,5)
    for i,(u,v,h) in zip(sides,ears):
        a=x+i*.084
        if sleep:
            rod((a-i*.027,y-.111,z+.021),(a+i*.022,y-.094,z+.006),.009,O)
        else:
            oval(a,y-.104,z+.017,.022,.021,.031,D)
            oval(a-.004,y-.12,z+.029,.008,.008,.009,W,4)
        ex=x+i*(.064+u)
        ey=y+.019+v
        ez=z+.081+h
        oval(ex,ey,ez,.047,.04,h,c,6,i*u,v)
        oval(ex,ey-.03,ez,.029,.018,h*.72,C,5,i*u*.72,v*.72)
        oval(ex+i*u*.85,ey+v*.85,ez+.85*h,.038,.034,h*.24,D,5,i*u*.24,v*.24)


def rear(x,y,z,w,d,h,c):
    oval(x,y,z,w,d,h,c,8)
    oval(x,y+d*.91,z+.021,.063,.083,.061,W)


def foot(x,y,z,d=.113):
    oval(x,y,z,.053,d,.037,W)


def guard():
    rear(0,.059,.205,.171,.177,.205,H)
    oval(0,-.016,.368,.146,.144,.248,T,8,0,-.043)
    oval(0,-.105,.38,.113,.088,.179,W)
    for i in sides:
        foot(i*.114,-.058,.037,.152)
        oval(i*.138,-.144,.326,.045,.058,.096,H,6,0,.026)
    head(0,-.119,.597,T,[(.039,.013,.169),(.022,.063,.143)])


def nibble():
    rear(0,.081,.156,.168,.218,.156,T)
    oval(0,-.111,.182,.143,.155,.116,H)
    for i in sides:
        foot(i*.136,.041,.037)
        oval(i*.114,-.171,.103,.042,.055,.091,T)
        foot(i*.117,-.22,.037,.084)
    head(0,-.287,.149,T,[(.081,.102,.091),(.067,.146,.066)])
    rod((0,-.441,.077),(.146,-.457,.129),.014,F)
    oval(.149,-.463,.129,.067,.019,.032,F,5,.047,0)


def leveret():
    rear(0,.048,.107,.126,.133,.106,W)
    for i in sides:
        foot(i*.067,-.101,.037,.074)
    head(0,-.1,.214,P,[(.071,0,.064),(.03,.037,.098)])


def doze():
    rear(-.044,.059,.133,.169,.177,.132,I)
    oval(.093,.013,.113,.147,.147,.113,B)
    foot(.158,-.163,.037)
    head(.013,-.133,.164,W,[(.063,.117,.043),(.069,.126,.037)],True)


def leap():
    rear(0,.117,.284,.136,.22,.12,H)
    oval(0,-.083,.324,.129,.183,.13,T,7)
    for i in sides:
        z=.037 if i<0 else .13
        foot(i*.097,.425,z,.138)
        rod((i*.097,.341,z),(i*.096,.172,.264),.061,H,6)
        oval(i*.077,-.273,.271+i*.031,.043,.152,.045,W)
    head(0,-.244,.412,T,[(.033,.151,.077),(.069,.117,.083)])


def wash():
    rear(.015,.084,.188,.174,.191,.186,B)
    oval(.019,-.033,.294,.131,.158,.17,W)
    for i in sides:
        foot(i*.128,-.071,.037,.149)
        oval(i*.127,-.005,.126,.074,.092,.115,B)
        rod((i*.113,-.097,.278),(i*.068,-.294,.383),.044,B,6)
        oval(i*.067,-.298,.411,.046,.047,.064,W)
    head(0,-.149,.41,W,[(.091,.019,.114),(.037,.012,.158)],True)


def stretch():
    rear(0,.144,.241,.147,.152,.156,T)
    oval(0,-.038,.167,.119,.178,.109,H,8,0,.094)
    for i in sides:
        foot(i*.102,.16,.037,.153)
        oval(i*.096,.135,.167,.077,.093,.149,T)
        foot(i*.123,-.228,.037,.167)
        rod((i*.109,-.129,.151),(i*.119,-.194,.048),.039,H,6)
    head(0,-.219,.18,T,[(.095,.111,.074),(.103,.072,.107)])


def listen():
    rear(-.042,.076,.163,.165,.179,.161,O)
    oval(.041,-.067,.249,.137,.127,.159,H)
    for i in sides:
        foot(-.028+i*.133,.037,.037,.137)
        oval(.041+i*.07,-.118,.131,.042,.054,.112,H)
        foot(.041+i*.07,-.173,.037,.094)
    head(.128,-.159,.391,T,[(.027,.039,.149),(.149,.01,.05)])


items = {
    guard: ("Sentinel hare","lookout",(.327,.646,.42),(-4.5,1.967,0,0)),
    nibble: ("Leaf nibbling hare","forage",(.351,.25,.633),(-1.5,1.967,0,0)),
    leveret: ("Crouching leveret","juvenile",(.253,.267,.377),(1.5,1.967,0,0)),
    doze: ("Curled sleeping hare","asleep",(.426,.236,.433),(4.5,1.967,0,0)),
    leap: ("Hare pushing off","leap",(.286,.432,.682),(-4.5,-1.967,0,0)),
    wash: ("Snow hare washing","groom",(.339,.457,.49),(-1.5,-1.967,0,0)),
    stretch: ("Hare stretching forelegs","stretch",(.312,.335,.565),(1.5,-1.967,0,0)),
    listen: ("Copper hare listening","ear",(.418,.432,.513),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
