"""Hazelbend. Hurdles and earthen walls."""
title="Hazelbend   /   Hazel hamlet"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("392832 593638 704032 975639 b77a49 c89c58 e4bb70 f9e1a3 657450 394d41 8d7567 c8af88 e7d6ad a14a3a 51515d".split())
category="structure"
theme=["medieval","rural"]


def weave(rows):
    for j in range(6):
        x=(j-2.5)*.347
        rod((x,0,.081),(x,0,.407+rows*.124),.043,19,6)
    for i in range(rows):
        z=.243+i*.124
        path=[(-.971,0,z)]+[((j-2.5)*.347,(-1)**(i+j)*.058,z) for j in range(6)]+[(.971,0,z)]
        for a,b in zip(path,path[1:]):rod(a,b,.053,20+i%2)


def hurdle():
    weave(8)
    box(0,0,.074,2,.123,.148,18)
    for x in [-.87,.87]:box(x,0,.727,.086,.102,1.454,17)


def unfinished():
    weave(12)
    box(0,0,.135,2,.243,.27,26)
    box(0,0,.506,2,.228,.641,27)
    for j in range(6):
        h=.119+(.087*j if j!=1 else .374)
        box((j-2.5)/3,0,.826+h/2,1/3,.228,h,27)
    for x in [-.934,.934]:box(x,0,1.163,.132,.249,2.326,18)
    box(0,0,2.266,2,.271,.164,18)
    for x in [-.41,.41]:box(x,0,1.952,.089,.104,.535,19)


def shutter():
    box(0,0,.164,2,.271,.328,26)
    box(0,0,.704,2,.222,.752,28)
    for x in [-.766,.766]:
        box(x,0,1.536,.468,.222,.912,28)
        box(x*1.205,0,1.24,.129,.256,2.046,18)
    box(0,0,2.153,2,.222,.322,28)
    for z in [1.071,1.991]:box(0,0,z,1.221,.298,.131,18)
    for i in range(8):
        box((i-3.5)*.133,0,1.53,.128,.156,.821,24+i%2)
    for x in [-.266,.266]:
        for z in [1.247,1.806]:box(x,-.106,z,.503,.069,.083,18)
    box(0,0,2.266,2,.271,.164,18)


def hazel():
    for j in range(17):
        a=j*2.391
        r=.042*j**.5
        x,y=r*cos(a),r*sin(a)
        h=1.287+.103*(j%5)
        pot(x,y,0,[(0,.029),(.965,.028),(h,.017)],17+j%4,6)
        if j%3==1:
            rod((x,y,1.094),(x+.222*cos(a),y+.222*sin(a),h-.059),.016,19)
    for z in [.315,.879]:
        pot(0,0,z,[(0,.196),(.077,.196)],22,12)


def pit():
    pot(0,0,0,[(0,.93),(.384,.968),(.384,.785),(.067,.757)],18,10)
    pot(0,0,.069,[(0,.751),(.224,.771)],29,10)
    for j in range(36):
        x=.105*j**.5*cos(j*2.391)
        y=.105*j**.5*sin(j*2.391)
        rod((x,y,.287),(x+.127*cos(j),y+.129*sin(j),.307),.017,21+j%2)


def fork():
    for i in [-1,0,1]:
        pot(.181*i,0,0,[(0,.009),(.337,.033)],20,7)
        rod((.181*i,0,.337),(0,.086,.583),.033,19,6)
    rod((0,.086,.546),(.125,.137,1.771),.045,20,8)
    pot(0,.086,.545,[(0,.074),(.119,.074)],30,8)


items={
    hurdle:("Hazel hurdle","woven rods",(2,1.382,.127),(-2,1.731,0,0)),
    unfinished:("Daub wall","part plastered",(2,2.348,.237),(0,1.731,0,0)),
    shutter:("Shutter bay","lime wash",(2,2.348,.243),(2,1.731,0,0)),
    hazel:("Hazel rods","bound bundle",(.338,1.29,.338),(-2.263,-1.516,0,0)),
    pit:("Daub pit","straw mix",(1.712,.354,1.704),(0,-1.516,0,0)),
    fork:("Straw fork","three tines",None,(2.192,-1.516,0,0)),
}
route=[(-4,0),(4,0)]
