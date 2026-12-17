"""Dustbloom. Desert wash flora."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="vegetation"
theme=["nature","fantasy"]
title="Dustbloom   /   Desert wash"
palette.extend("4c333a 845241 b57047 e5a155 ffce69 fff2a2 4b5e4a 728046 9baa54 43816e 95b58b e65032".split())


def agave():
    pot(0,0,0,[(0,.107),(1.543,.027)],22,5)
    for i in range(12):
        a=i*pi/6
        h=.487+.489*(i%2)
        x,y=cos(a),sin(a)
        r=.811-.362*(i%2)
        loft([[(x*k-u*y,y*k+u*x,z+v) for u,v in [(-w,0),(0,-w*.48),(w,0)]]
              for k,w,z in [(.011,.031,.039),(.38*r,.159,h*.57),(r,.007,h)]],25+i%2)
    for j in range(3):
        pot(0,0,1.219+j*.144,[(0,.053),(.074,.19-j*.046),(.163,.039)],19+j,5)


def ocotillo():
    pot(0,0,0,[(0,.16),(.173,.122)],17,5)
    for j in range(8):
        a=j*pi/4
        x,y=.632*cos(a),.632*sin(a)
        h=1.77+.403*sin(j*2.63)
        rod((0,0,.078),(x,y,h),.047,22+j%2,3)
        rod((x,y,h-.022),(x*1.072,y*1.072,h+.216),.059,27,4)
        rod((x*.679,y*.679,h*.679),(x*.949,y*.949,h*.762),.046,24,3)


def mesquite():
    pot(0,0,0,[(0,.249),(.521,.171),(1.34,.081)],17,6)
    for j in range(5):
        a=j*2*pi/5
        x,y=1.07*cos(a),1.07*sin(a)
        z=1.607+.377*cos(a*2)
        rod((0,0,.812),(x,y,z),.111,17,4)
        pot(x,y,z-.122,[(0,.526),(.261,.893),(.601,.462)],22+j%3,6)
    pot(0,0,1.306,[(0,.621),(.643,1.017),(1.107,.546)],23,7)


def bush():
    pot(0,0,0,[(0,.129),(.28,.063)],16,4)
    for j in range(8):
        a=j*pi/4
        x,y=.493*cos(a),.493*sin(a)
        h=.489+.25*(j%2)
        rod((0,0,.106),(x,y,h),.041,18,3)
        pot(x,y,h-.166,[(0,.121),(.243,.287),(.396,.102)],22+j%3,4)
        pot(x+.06,y,h+.208,[(0,.083),(.084,.054)],20,3)


def marigold():
    for i in range(4):
        a=i*pi/2
        x,y=.161*cos(a),.161*sin(a)
        h=.287+.167*(i%2)
        pot(x,y,0,[(0,.026),(h,.014)],22,3)
        pot(x,y,h-.019,[(0,.066),(.087,.141),(.112,.096)],20,6)
        pot(x,y,h+.086,[(0,.079),(.051,.046)],19,6)
        rod((x,y,.076),(x+.216*cos(a),y+.216*sin(a),.181),.048,23,3)


def cholla():
    pot(0,0,0,[(0,.137),(.647,.102),(.72,.138),(1.169,.094)],18,6)
    for j in range(3):
        a=j*2*pi/3
        x,y=.522*cos(a),.522*sin(a)
        h=.872+j*.195
        rod((0,0,.531),(x,y,h),.107,19,5)
        rod((x,y,h),(x*.939,y*.939,h+.327),.083,18,5)
        for i in range(4):
            rod((x*.157,y*.157,.257+i*.201),(x*.254,y*.254,.263+i*.201),.043,16,4)


items={
    agave:("Flowering agave","rosette",None,(-1.683,-1.583,0,0)),
    ocotillo:("Ocotillo","red spires",None,(1.558,.174,0,0)),
    mesquite:("Velvet mesquite","shade tree",(.339,1.247,.33),(-2.261,1.634,0,0)),
    bush:("Creosote bush","gold buds",None,(1.717,1.974,0,0)),
    marigold:("Desert marigold","wildflower",None,[(.979,-1.337,0,0),(1.832,-1.857,0,38),(2.771,-1.639,0,5)]),
    cholla:("Cholla skeleton","dry cactus",None,(-1.145,-.021,0,0)),
}
route=[(0,2.437),(0,-2.501)]
