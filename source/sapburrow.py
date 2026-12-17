"""Sapburrow. Packed earth ant galleries."""
title="Sapburrow   /   Sugar vaults"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("221a30 442037 702b38 99373a b75235 e27a3e f3ab4a ffde81 fff1be a4bf46 58944d 30624c 84c6bd 906251 71443c".split())
theme=["fantasy","dungeon"]
category="structure"


def clay(x,y,z,w,d,h,c):
    loft([[(x+w*r*cos(j*pi/4),y+d*r*sin(j*pi/4),z+t*h) for j in range(8)]
          for r,t in [(.861,0),(1,.334),(.78,.871),(.387,1)]],c)


def arch():
    for s in [-1,1]:
        for j in range(4):
            clay(s*(1.741-.063*j),0,.523*j,.537,.718,.793,29+j%2)
        clay(s*1.097,0,2.16,.566,.655,.674,20)
        clay(s*.631,0,2.486,.5,.639,.591,29)
    clay(0,0,2.657,.582,.646,.617,21)


def brace():
    for j in range(6):
        clay(.157*j-.338,0,.372*j,.661-j*.047,.739,.619,29+j%2)
    for j in range(4):
        clay(.164*j-.466,-.434,.283*j,.281,.414,.453,20)


def nursery():
    for i in range(5):
        x,y=.456*cos(i*pi*.4),.456*sin(i*pi*.4)
        pot(x,y,0,[(0,.203),(.44,.286),(.44,.222),(.112,.174)],30,8)
        clay(x,y,.114,.223,.218,.489+i*.036,24)
    clay(0,0,0,.257,.252,.801,23)


def compost():
    clay(0,0,0,1.174,.781,.432,30)
    for j in range(13):
        a=j*2.399
        r=.23*j**.5
        x,y=r*cos(a),r*sin(a)*.67
        z=.438-.067*r+.012*(j%3)
        loft([[(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z+h+u*.053)
               for u,v in [(-.376,0),(-.044,-.201),(.316,0),(.064,.162)]]
              for h in [0,.043]],25+j%3)
        rod((x-.286*cos(a),y-.286*sin(a),z+.032),(x+.244*cos(a),y+.244*sin(a),z+.058),.024,27)


def sap():
    clay(0,0,0,.86,.638,.336,30)
    for j in range(3):
        x=(j-1)*.452
        z=.641+j*.19
        pot(x,0,.196,[(0,.134),(z-.196,.167)],29,7)
        clay(x,0,z-.104,.242,.244,.459,22)
        clay(x,-.123,z+.148,.09,.126,.131,23)


def mouth():
    for s in [-1,1]:
        clay(s*2.162,0,0,1.119,1.597,1.847,30)
        clay(s*1.79,0,1.026,.79,1.411,1.559,29)
        clay(s*1.46,0,2.031,.736,1.166,1.041,20)
        for j in range(4):
            clay(s*(2.106-.173*j),-1.117+j*.057,.503*j,.55,.637,.872,29+j%2)
    clay(0,0,2.347,1.228,1.062,1.075,29)
    for i in range(5):clay((i-2)*.39,-.801,2.512,.286,.361,.49,21)


items={
    arch:("Gallery arch","clay ribs",None,(0,2.447,0,0)),
    brace:("Gallery brace","curved buttress",(.932,1.816,1.067),(-3.787,2.101,0,0)),
    nursery:("Nursery cups","egg cluster",(1.213,.456,1.129),(3.525,2.123,0,0)),
    compost:("Leaf heap","cuttings",(1.781,.354,1.251),(-4.843,-2.389,0,0)),
    sap:("Sap silos","amber beads",(1.441,.971,.517),(4.612,-2.389,0,0)),
    mouth:("Mound portal","packed earth",None,(0,-2.389,0,0)),
}
proxies={
    "arch":[proxy(s*1.645,1.128,0,1.164,2.256,1.168) for s in [-1,1]]+[proxy(0,2.752,0,2.297,.787,1.035)],
    "mouth":[proxy(s*2.041,1.121,0,2.027,2.242,2.677) for s in [-1,1]]+[proxy(0,2.773,0,2.972,.853,1.915)],
}
route=[(0,5),(0,-5)]
