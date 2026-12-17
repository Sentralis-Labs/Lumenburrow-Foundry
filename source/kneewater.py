"""Kneewater. Cypress backwater."""
title="Kneewater   /   Firefly bend"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("212032 392835 54373a 705045 a57352 c9975a e3b86a 1d4042 245659 447360 719453 a9bf59 dfe66c fff8a9 965964".split())
theme=["nature","fantasy"]


def crown(x,y,z,w,h,c):
    loft([[(x+r*w*cos(j*pi/3),y+r*w*.784*sin(j*pi/3),z+t*h) for j in range(6)]
          for r,t in [(.536,0),(1,.428),(.409,1)]],c)

category="vegetation"


def cypress():
    loft([[((r+u*(j%2))*cos(j*pi/7),(r+u*(j%2))*sin(j*pi/7),z) for j in range(14)]
          for r,u,z in [(.436,.379,0),(.323,.146,.963),(.218,.019,1.842),(.158,.011,4.844)]],18)
    for s in [-1,1]:
        rod((0,0,2.573),(s*1.032,.133,3.868),.151,19,4)
        crown(s*1.013,.133,3.523,1.172,1.121,24)
    for j in range(3):crown(.153*j,-.138,4.083+j*.634,1.553-j*.416,1.246,25+j%2)


def knees():
    for j in range(11):
        a=j*2.394
        r=.284*j**.5
        h=.239+j%4*.127
        pot(r*cos(a),r*sin(a),0,[(0,.153),(h*.793,.09),(h,.033)],18+j%2,5)


def moss():
    rod((-.967,0,1.471),(.946,0,1.738),.112,18,6)
    for j in range(9):
        x=(j-4)*.206
        h=1.608+x*.141
        z=.258*(j%3)
        loft([[(x+t+u*r,v*r,w) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for r,t,w in [(.017,.033,z),(.091,-.047,z+.493),(.084,.021,h)]],24+j%3)
    for s in [-1,1]:crown(s*.484,0,1.534+.071*s,.644,.392,23)


def snag():
    pot(0,0,0,[(0,.562),(.841,.349),(2.215,.222)],18,8)
    for i in range(6):
        a=i*pi/3
        x,y=.133*cos(a),.133*sin(a)
        rod((x,y,1.924),(x*1.263,y*1.263,2.32+(i%3)*.284),.079,20,4)
    for s in [-1,1]:
        rod((0,0,1.213),(.96*s,0,1.832),.133,19,5)
        rod((.822*s,0,1.721),(.755*s,.097,2.166),.092,19)


def tupelo():
    pot(0,0,0,[(0,.465),(.558,.576),(1.264,.221),(2.717,.134)],19,8)
    for i in range(4):
        a=i*pi/2+.47
        x,y=.909*cos(a),.867*sin(a)
        rod((0,0,1.773),(x,y,2.793),.119,18)
        crown(x,y,2.341+.172*(i%2),1.143,1.366,25+i%3)
    crown(-.12,0,3.083,1.355,1.224,26)


def duckweed():
    for j in range(18):
        a=j*2.39
        r=.187*j**.5
        pot(r*cos(a),.754*r*sin(a),0,[(0,.114),(.023+j%3*.007,.125)],25+j%3,5)


items={
    cypress:("Bald cypress","fluted trunk",(.674,3.877,.664),(-4.743,2.74,0,0)),
    snag:("Lightning snag","broken limbs",(.578,2.178,.575),(0,2.74,0,0)),
    tupelo:("Water tupelo","swollen bole",(.751,2.313,.746),(4.743,2.74,0,0)),
    moss:("Hanging moss","draped branch",None,(-4.743,-2.317,0,0)),
    knees:("Cypress knees","emergent spikes",None,(0,-2.317,0,0)),
    duckweed:("Duckweed","floating mat",None,(4.743,-2.317,0,0)),
}
route=[(-6,0),(6,0)]
