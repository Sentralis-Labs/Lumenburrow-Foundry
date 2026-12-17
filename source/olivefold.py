"""Olivefold. Sunlit terraces and silvery foliage."""
title="Olivefold   /   Hillside harvest"
from math import cos, sin, sqrt
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
palette.extend("392927 5e4134 795239 a77848 ce9d60 414f35 667346 899565 b9bd80 b88867 d4a97a e9ca91 964535 653639".split())
theme=["rural","orchard"]
category="vegetation"


def crown(x,y,z,r,c):
    pot(x,y,z,[(0,r*.58),(.39*r,r),(.85*r,.69*r),(1.04*r,.26*r)],c,5 if r>.4 else 4)


def ancient():
    pot(0,0,0,[(0,.55),(.29,.33),(.94,.238),(1.22,.322)],17,7)
    rod((.05,-.235,.155),(-.197,-.228,.73),.121,18,5)
    for j,(x,y,z,r) in enumerate([(-1,.1,1.68,.947),(.27,.52,2.14,1.093),(1.18,-.18,1.45,.836),(-.225,-.704,1.5,.683)]):
        rod((0,0,.85),(x,y,z+.192),.174,18 if j%2 else 17,5)
        crown(x,y,z,r,[22,23,22,21][j])


def pollard():
    pot(0,0,0,[(0,.295),(.89,.158),(1.127,.299)],18,6)
    for j,(x,y) in enumerate([(-.512,.12),(.478,.167),(.09,-.355)]):
        a=(x,y,1.44+j*.081)
        rod((0,0,.91),a,.107,17,6)
        rod(a,(x,y,a[2]+.026),.096,20,6)
        rod((x*.69,y*.69,1.285),(x*1.43,y*1.48,1.727),.038,18,4)
        crown(x*1.53,y*1.52,1.679,.316,22+j)


def graft():
    pot(0,0,0,[(0,.242),(.24,.279),(.339,.165)],19,7)
    pot(-.117,0,.087,[(0,.035),(1.23,.034)],20,5)
    pot(0,0,.25,[(0,.051),(1.184,.028)],18,5)
    for z in [.56,.97]:
        box(-.061,0,z,.218,.101,.068,28)
    for j in range(4):
        x=(-1)**j*.136
        z=1.026+.096*j
        rod((0,0,z),(x,0,z+.121),.034,17)
        crown(x,0,z+.058,.169,22+j%3)


def terrace():
    for s in [-1,1]:
        for j in range(3):
            for i in range(2):
                box(s*(.694+.531*i),.351,.139+j*.28,.518,.639,.277,25+(i+j)%3)
        box(s*.957,.353,.868,1.081,.701,.076,27)
    for i in range(5):
        h=.1812*(i+1)
        box(0,(i-2)*.32,h/2,.828,.319,h,26+i%2)


def cloth():
    for i in range(8):
        box((i-3.5)*.236,0,.012,.236,1.445,.024,27 if i not in [1,6] else 28)
    for j in range(19):
        pot(cos(j*2.4)*sqrt(j)*.146,sin(j*2.4)*sqrt(j)*.107,.024,[(0,.026),(.053,.048),(.088,.021)],21 if j%3 else 29,5)


def comb():
    box(0,.137,.034,.068,1.345,.068,19)
    box(0,-.55,.048,.458,.109,.096,28)
    for i in range(9):
        x=(i-4)*.05
        rod((x,-.58,.046),(x*1.12,-.826,.109),.021,20,6)
    box(0,.739,.043,.081,.157,.085,17)


categories={"terrace":"structure","cloth":"structure","comb":"furniture"}
items={
    ancient:("Old olive","twisted trunk",(.61,1.43,.61),(-2.62,1.88,0,0)),
    pollard:("Pollarded tree","pruning buds",(.44,1.22,.44),(2.316,1.74,0,0)),
    graft:("Staked graft","sapling burlap",(.35,.99,.35),(3.733,1.23,0,0)),
    terrace:("Orchard stair","dry stone",None,(0,1.982,0,0)),
    cloth:("Picking cloth","scattered fruit",None,(-1.76,-1.31,0,0)),
    comb:("Olive comb","harvest rake",None,(1.428,-1.178,0,-54)),
}
proxies={"terrace":[proxy(.956*s,.453,-.353,1.08,.906,.701) for s in [-1,1]]+[proxy(0,.0906*(i+1),(2-i)*.32,.828,.1812*(i+1),.32) for i in range(5)]}
route=[(-3,0),(3,0)]
