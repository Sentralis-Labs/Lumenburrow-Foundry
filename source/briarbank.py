"""Briarbank. Midsummer hedge, pale umbels and roadside flowers."""
from math import cos,sin,tau
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
category="vegetation"
categories={"arch":"structure","woven":"structure"}
theme=["nature","rural"]
title="Briarbank   /   Wayside flowers"
palette.extend("493034 7e4c37 a77247 284942 40603e 658843 9aba57 e7d585 fbf3ca c65059 f09a97 934478 d474ac".split())
sides=(-1,1)


def thorn():
    pot(0,0,0,[(0,.193),(.529,.118),(1.308,.081)],16,6)
    for j in range(3):
        a=j*tau/3
        x,y=.443*cos(a),.443*sin(a)
        rod((0,0,.467),(x,y,1.329),.084,17,5)
        pot(x,y,1.021,[(0,.18),(.443,.547),(.917,.232)],20+j%2,6)
        for t in sides:
            pot(x+.307*t,y-.383,1.395,[(0,.069),(.126,.088)],25,4)
    pot(.054,.036,1.489,[(0,.246),(.464,.676),(.967,.271)],21,6)


def hedge():
    for j in range(4):
        x=(j-1.5)*.49
        pot(x,0,0,[(0,.156),(.438,.351),(.717+.132*(j%2),.271)],20+j%3,4)
        for t in sides:
            z=.532+.119*t
            pot(x+.11*t,-.239,z,[(0,.091),(.101,.105)],25+j%2,4)
            pot(x+.11*t,-.258,z+.098,[(0,.041),(.043,.046)],23,3)


def foxglove():
    for j in range(3):
        x=(j-1)*.178
        h=.783+.223*(j%2)+.063*j
        y=.109*(j%2)
        pot(x,y,0,[(0,.022),(h,.016)],20,4)
        rod((x,y,.031),(x+.107,y-.141,.271),.066,21,4)
        for i in range(5):
            dx=(-1)**i*.058
            z=h-.391+.083*i
            rod((x,y,z+.077),(x+dx,y-.091,z),.061-.004*i,27+i%2,4)


def lace():
    for j in range(4):
        a=tau*j/4
        x,y=.191*cos(a),.191*sin(a)
        h=.633+.105*j
        pot(x,y,0,[(0,.014),(h,.012)],21,4)
        for k in range(3):
            t=tau*k/3
            dx,dy=.107*cos(t),.107*sin(t)
            rod((x,y,h-.136),(x+dx,y+dy,h),.011,22,3)
            pot(x+dx,y+dy,h-.012,[(0,.038),(.058,.104)],24,4)


def arch():
    for s in sides:
        x=1.038*s
        pot(x,0,0,[(0,.15),(1.927,.103)],17,7)
        rod((x,0,1.626),(.68*s,0,2.354),.12,16,6)
        rod((.68*s,0,2.354),(0,0,2.493),.133,17,6)
        for j in range(6):
            z=.077+.286*j
            pot(x,.037*(-1)**j,z,[(0,.201),(.312,.334),(.58,.178)],19+j%3,6)
            pot(x+.143*(-1)**j,-.259,z+.316,[(0,.071),(.114,.087)],25+j%2,6)
    for j in range(7):
        x=(j-3)*.296
        z=2.301-.389*x*x
        pot(x,0,z,[(0,.138),(.319,.339),(.496,.133)],20+j%3,6)
        pot(x,-.303,z+.236,[(0,.095),(.124,.069)],26,5)


def woven():
    for j in range(5):
        x=(j-2)*.441
        pot(x,0,0,[(0,.067),(1.019+.075*(j%2),.043)],17,6)
    for j in range(8):
        def node(i):
            return ((i-2)*.441,.094*(-1)**(i+j),.132+j*.109)
        for k in range(4):
            rod(node(k),node(k+1),.054,18 if j%2 else 17,5)
    for j in range(4):
        x=(j-1.5)*.441
        pot(x,0,.822,[(0,.095),(.241,.243),(.362,.124)],20+j%3,5)


items={
    arch:("Bramble arch","flowering passage",None,(0,0,0,0)),
    thorn:("Hawthorn","berry tree",(.399,1.761,.398),(-2.579,1.217,0,0)),
    hedge:("Dog rose","flower hedge",(1.963,.76,.518),(-2.333,0,0,0)),
    woven:("Woven hedge","willow fence",(1.896,1.02,.222),(2.386,0,0,0)),
    foxglove:("Foxgloves","violet bells",None,[(-1.64,-.773,0,0),(2.97,-.46,0,7)]),
    lace:("Cow parsley","white umbels",None,[(1.981,-.739,0,0),(-2.773,-.764,0,9)]),
}
proxies={"arch":[proxy(1.037*s,1.06,0,.552,2.12,.54) for s in sides]+
                 [proxy(0,2.399,0,1.581,.477,.477)]}
route=[(0,1.921),(0,-1.683)]
