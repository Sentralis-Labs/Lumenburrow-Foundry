"""Larkmaze. Ordered gardens and secret green alleys."""
title="Larkmaze   /   Royal hedges"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("183632 225136 366637 4b883c 82a940 bacc46 f3ca61 b9814c 825639 cc9870 eaca99 ffe4b7 b73857 f47866".split())
category="structure"
theme=["garden","fantasy"]


def hedge(x,y,w,d,h):
    box(x,y,.113,w,d,.226,16)
    loft([[(x+i*(w/2-u),y+j*(d/2-u),z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]] for z,u in [(.158,.062),(.322,0),(h-.179,0),(h,.134)]],17)
    box(x,y,h-.176,w-.064,d-.064,.19,19)
    box(x,y,h-.031,w-.181,d-.181,.106,20)


def bloom(x,y,z,c):
    for j in range(5):
        a=j*pi*.4
        rod((x,y,z),(x+.091*cos(a),y-.064,z+.091*sin(a)),.067,c,5)
    rod((x,y-.071,z),(x,y-.111,z),.053,22,6)


def straight():
    hedge(0,0,3,.901,2.127)
    for i in range(9):
        x=(i-4)*.321
        box(x,-.452,.754+.126*cos(i),.312,.078,.583+.163*sin(i),18)
        box(x,.454,1.294+.123*sin(i),.313,.047,.391,18)
        for j in range(2):
            rod((x,-.441,1.226+.409*j),(x+.11*(-1)**i,-.487,1.372+.409*j),.077,19+j)


def arch():
    for s in [-1,1]:
        hedge(s*1.126,0,.748,1.042,2.607)
        box(1.126*s,0,.139,.748,1.063,.278,25)
        box(1.126*s,0,2.254,.748,1.072,.127,26)
        bloom(1.141*s,-.502,1.751,28)
        rod((1.137*s,-.416,2.287),(0,-.416,2.96),.084,22)
    box(0,0,2.743,3,.971,.488,18)
    box(0,0,3.019,2.919,.827,.132,20)
    for j in range(5):
        x=(j-2)*.52
        pot(x,0,3.036,[(0,.172),(.161,.239),(.381,.036)],19+j%2,8)
    rod((0,-.518,2.813),(0,-.584,2.813),.189,22,8)


def seat():
    hedge(0,.378,3,.634,2.127)
    for s in [-1,1]:
        hedge(s*1.223,-.226,.554,.845,2.127)
        box(s*.696,-.259,.274,.192,.501,.548,25)
        box(s*.773,-.264,.754,.137,.529,.107,26)
        box(s*.773,-.153,.601,.129,.149,.325,26)
        bloom(s*1.211,-.649,1.123,29)
    box(0,-.277,.513,1.828,.59,.118,27)
    for j in range(4):
        box(0,.005,.646+j*.117,1.703,.096,.098,23+j%2)
    rod((0,.101,1.61),(0,-.051,1.61),.286,22,6)
    rod((0,-.042,1.61),(0,-.093,1.61),.196,17,6)

def turn():
    hedge(0,.994,3,.901,2.127)
    hedge(-1.045,-.479,.91,2.042,2.127)
    hedge(-1.015,.988,.969,.954,2.633)
    pot(-1.012,.989,2.611,[(0,.278),(.211,.343),(.527,.072)],20,8)
    for j in range(3):
        x=-.341+j*.551
        bloom(x,.522,1.47+.187*(j%2),29)


def split():
    for s in [-1,1]:
        hedge(s*.99,0,1.02,.878,1.829)
        box(.607*s,0,1.062,.096,.932,2.124,24)
        pot(.607*s,0,2.099,[(0,.103),(.131,.157),(.324,.036)],22,6)
    for j in range(4):
        x=-.422+j*.233
        box(x,0,.055,.19,.769,.11,25+j%2)


def rose():
    hedge(0,0,3,.967,1.053)
    for s in [-1,1]:
        box(1.351*s,0,1.231,.097,.106,2.462,24)
        pot(1.351*s,0,2.436,[(0,.126),(.297,.029)],22,6)
    for j in range(6):
        x=-1.32+.444*j
        for s in [-1,1]:
            rod((x,0,1.057 if s>0 else 2.227),(x+.444,0,2.227 if s>0 else 1.057),.043,23)
        bloom(x+.222,-.069,1.611,28+j%2)
    box(0,0,2.232,2.787,.127,.101,24)


items={
    arch:("Bud arch","entrance opening",None,(0,0,0,0)),
    straight:("Clipped wall","box hedge",(3,2.141,.908),[(-3,0,0,0),(3,0,0,0)]),
    seat:("Garden recess","built bench",(3,2.14,1.369),(-3,-3,0,0)),
    rose:("Rose lattice","low hedge",(3,1.284,.974),(1.991,1.95,0,-90)),
    split:("Hidden cut","secret passage",None,(-4.5,-1.5,0,90)),
    turn:("Crowned elbow","return bend",None,(3,-1.95,0,180)),
}
proxies={
    "arch":[proxy(s*1.126,1.284,0,.748,2.568,1.032) for s in [-1,1]]+[proxy(0,2.774,0,1.501,.537,.91)],
    "turn":[proxy(0,1.055,-.994,3,2.11,.91),proxy(-1.045,1.055,.479,.91,2.11,2.042)],
    "split":[proxy(s*.99,.921,0,1.024,1.842,.876) for s in [-1,1]]
}
route=[(0,3.514),(0,-3.516)]
