"""Riftmouth. Mineral caves in ember basalt."""
title="Riftmouth   /   Deep formations"
from source.mesh import pot,rod,loft,palette
from math import sin,cos,pi
palette.extend("20192e 332844 4a405d 665575 89748b 9a4547 fc733e ffca5c 354468 477795 83c9c2 d9e7bf".split())
category="structure"
theme=["fantasy","dungeon"]


def facet(x,y,z,r,h,c,lean=0):
    loft([[(x+b+r*k*cos(j*pi/3),y+r*k*sin(j*pi/3),z+t*h) for j in range(6)]
          for b,k,t in [(0,1,0),(.72*lean,.829,.752),(lean,.097,1)]],c)


def split():
    pot(0,0,0,[(0,.987),(.257,.839)],16,8)
    for s in [-1,1]:
        facet(s*.425,.083,.146,.522,2.159+.434*s,17,.294*s)
        for i in range(4):
            facet(s*(.386+.05*i),-.257,.347+i*.393,.207,.464,24+i%3,-.203*s)
    for j in [-1,0,1]:
        facet(j*.209,-.548,.165,.148,.589-.15*j,25+j%2,j*.094)


def organ():
    for i in range(8):
        x=(i-3.5)*.346
        h=.783+1.88*(.5+.5*cos(i*.788+.37))
        pot(x,.14*sin(i),0,[(0,.256),(h,.19)],17+i%3,6)
        pot(x,.14*sin(i),h-.021,[(0,.177),(.035,.149)],20,6)
        pot(x,.14*sin(i),h+.012,[(0,.101),(.011,.086)],16,6)
        pot(x,-.171,0,[(0,.18),(h*.416,.183)],17+i%2,6)


def tubes():
    pot(0,0,0,[(0,.929),(.188,.826)],17,8)
    for x,y,r,h in [(-.394,.218,.372,1.472),(.315,.294,.398,.783),(.069,-.324,.349,.563)]:
        pot(x,y,.146,[(0,r),(h*.755,r*.697),(h,r)],16,8)
        pot(x,y,.133+h,[(0,r*1.03),(.094,r*.88)],21,8)
        pot(x,y,.215+h,[(0,r*.736),(.021,r*.719)],22,8)
        pot(x,y,.234+h,[(0,r*.569),(.01,r*.401)],23,8)


def fissure():
    for i in range(8):
        x=(i-3.5)*.291
        y=.119*sin(i*1.7)
        pot(x,y,0,[(0,.241),(.088,.214)],22,6)
        for s in [-1,1]:
            pot(x,y+s*.319,0,[(0,.234),(.159+.118*((i+s)%3),.183)],17+i%3,6)
    for i in [-1,0,1]:
        x=i*.621
        y=.119*sin((i*2+3.5)*1.7)
        for j in range(3):
            p=(x+.079*(j%2),y,.069+.281*j)
            rod(p,(x+.079*((j+1)%2),y,p[2]+.286),.041-.007*j,26+j%2,5)


def veil():
    for j in range(11):
        x=(j-5)*.221
        y=.163*sin(1.44*j)
        h=2.14+.209*cos(.857*j)
        pot(x,y,0,[(0,.266),(h*.8,.214),(h,.248)],17+j%3,7)
        pot(x,y-.158,h-.171,[(0,.231),(.226,.158)],24,7)
        pot(x,y-.218,h-1.016-.425*(j%3),[(0,.031),(.687+.425*(j%3),.114),(.976+.425*(j%3),.161)],25+j%2,6)


def pearls():
    pot(0,0,0,[(0,.881),(.309,.746)],18,10)
    pot(0,0,.298,[(0,.719),(.067,.721)],25,10)
    for j in range(10):
        a=j*pi/5
        pot(.716*cos(a),.716*sin(a),.086,[(0,.266),(.345+.113*(j%2),.198)],17+j%3,6)
    for j in range(7):
        a=j*pi/3
        r=.37 if j<6 else 0
        pot(r*cos(a),r*sin(a),.327,[(0,.111),(.123,.179),(.224,.102)],27,8)


items={
    split:("Split geode","crystal pillar",(1.399,1.809,1.166),(-3.246,1.847,0,0)),
    organ:("Stone organ","basalt pipes",(2.734,1.425,.499),(.017,1.863,0,0)),
    veil:("Flowstone veil","mineral wall",(2.537,2.165,.617),(3.557,1.863,0,0)),
    tubes:("Lava tubes","hot vents",(1.352,.881,1.36),(-3.215,-1.941,0,0)),
    fissure:("Steam crack","fissure static",None,(.057,-1.884,0,0)),
    pearls:("Pearl basin","blue water",(1.521,.451,1.556),(3.536,-1.879,0,0)),
}
route=[(-4,0),(4,0)]
