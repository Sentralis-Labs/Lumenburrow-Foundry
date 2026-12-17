"""Tendrilrow. Small summer garden plots."""
title="Tendrilrow   /   Pickle farm"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("3a2630 5e3932 835034 ae6e39 cf9751 f4ce81 fff0b8 224438 3f6734 66973b a4c54e ffc73c e67829 bd392b 667480".split())
theme=["rural","garden"]
category="vegetation"
categories={"cucumber":"structure","arbor":"structure"}


def leaf(x,y,z,a,r,c):
    loft([[(x+r*(u*cos(a)-v*sin(a)),y+r*(v*cos(a)+u*sin(a)),z+r*(h-.23*u)) for u,v in [(0,0),(.417,-.467),(1,0),(.414,.464)]]
          for h in [0,.082]],c)


def cucumber():
    for x in [-.754,.754]:
        box(x,0,.895,.081,.093,1.79,18)
    for j in range(5):
        box(0,0,.341+.332*j,1.639,.067,.059,20)
    for i in range(3):
        x=(i-1)*.514
        box(x,-.068,.861,.037,.043,1.721,24)
        for j in range(6):
            s=(-1)**(i+j)
            z=.293+j*.266
            leaf(x,-.075,z,s*1.177-1.571,.306,24+(i+j)%3)
            if j%3==1:
                rod((x,-.076,z),(x+.063*s,-.169,z-.126),.027,25)
                rod((x+.063*s,-.169,z-.126),(x+.052*s,-.267,z-.407),.068,23,7)


def melon():
    pot(0,0,0,[(0,.167),(.152,.329),(.429,.277),(.538,.126)],24,8)
    for i in range(6):
        a=i*pi/3
        rod((.309*cos(a),.309*sin(a),.153),(.261*cos(a),.261*sin(a),.416),.025,26)
    rod((0,0,.496),(.543,.114,.117),.036,24)
    for j in range(4):
        leaf(.539,.114,.119,j*1.418-1.664,.426,25+j%2)


def blossom():
    pot(0,0,0,[(0,.096),(.267,.063)],24,6)
    for j in range(7):
        a=j*pi*2/7
        leaf(0,0,.224,a,.596,23+j%3)
    rod((0,0,.171),(.294,-.212,.137),.085,23,7)
    for x,y,z in [(0,0,.254),(.285,-.218,.171)]:
        pot(x,y,z-.046,[(0,.039),(.174,.134),(.159,.079),(.073,.046)],27,6)


def arbor():
    for x in [-1.14,1.14]:
        for y in [-.474,.474]:box(x,y,1.336,.126,.126,2.672,18)
        box(x,0,2.542,.167,1.324,.136,19)
        rod((x,-.522,.203),(x*.825,-.522,2.714),.038,24)
        for j in range(8):
            leaf(x*(1-.021*j),-.522,.328+j*.316,(j%2)*pi-.19,.373,24+j%3)
    for y in [-.472,0,.472]:
        box(0,y,2.687,2.747,.105,.154,18)
    for i in range(7):
        x=(i-3)*.376
        y=-.47 if i%2 else 0
        h=2.608-.079*(i%3)
        rod((x,y,h-.056),(x,y,2.802),.023,25)
        pot(x,y,h-.427,[(0,.059),(.115,.136),(.246,.053),(.338,.087),(.443,.029)],26,7)
        for a in [-.824,1.476]:leaf(x,y,2.788,a,.461,24+i%2)


def tomato():
    box(0,0,.749,.058,.058,1.498,19)
    rod((0,-.044,.06),(.04,-.059,1.409),.024,24)
    for i in range(5):
        x=(-1)**i*.229
        z=.342+.212*i
        rod((.007*i,-.051,z),(x,-.126,z+.078),.018,24)
        leaf(x,-.126,z+.078,i%2*pi-.347,.271,25)
        pot(x,-.126,z-.118,[(0,.059),(.079,.118),(.201,.05)],29 if i<4 else 26,5)


def pumpkin():
    for j in range(6):
        a=j*pi/3
        pot(.166*cos(a),.166*sin(a),0,[(0,.098),(.202,.189),(.397,.093)],28,5)
    rod((0,0,.254),(.071,0,.571),.067,24)
    rod((.045,0,.499),(.434,.141,.109),.029,25)
    for j in range(4):leaf(.434,.141,.109,j*1.2-1.471,.374,24+j%2)


items={
    cucumber:("Cucumber trellis","hanging fruit",(1.533,1.716,.142),(-3,2.275,0,0)),
    melon:("Melon runner","striped rind",None,(0,-1.873,0,0)),
    blossom:("Courgette","gold flowers",None,(3,2.275,0,0)),
    arbor:("Gourd arbor","bottle gourds",None,(0,2.275,0,0)),
    tomato:("Staked tomato","ripening truss",None,(-3,-1.873,0,0)),
    pumpkin:("Pumpkin","lobed fruit",None,(3,-1.873,0,0)),
}
proxies={"arbor":[proxy(x,1.298,y,.126,2.596,.126) for x in [-1.14,1.14] for y in [-.474,.474]]+[proxy(0,2.666,0,2.747,.181,1.243)]}
route=[(0,-3.71),(0,-.413)]
