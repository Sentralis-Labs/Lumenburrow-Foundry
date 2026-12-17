"""Blossomford. Four stone steps rise to either end of a low span."""
from math import sin,cos,tau
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
category="structure"
title="Blossomford   /   Orchard bridge"
theme=["spring","garden"]
palette.extend("393146 514653 716571 968582 b7a395 e0c9aa 513035 803e46 af525e dc7081 fba09a f8d9bf 517064 76a17c".split())


def span():
    box(0,0,.477,2.4,3.2,.178,18)
    for i in range(8):
        y=(i-3.5)*.4
        for j in range(5):
            box((j-2)*.48,y,.599,.475,.395,.074,19+(i+j*2)%3)
        for s in (-1,1):
            x=s*1.102
            box(x,y,.713,.196,.398,.171,18+i%2)
            if i in (0,3,4,7):
                box(x,y,.992,.188,.191,.418,23)
                box(x,y,1.221,.22,.226,.064,24)
                pot(x,y,1.25,[(0,.076),(.074,.091),(.147,.008)],21,6)
    for s in (-1,1):
        for k in range(3):
            h=.406-.117*k
            box(0,s*(1.475-k*.25),h/2,2.39,.25,h,17+k%2)
        box(s*1.098,0,1.125,.131,3.18,.093,24)
        box(s*1.098,0,.926,.082,3.18,.051,23)


def steps():
    for i in range(4):
        h=(i+1)*.159
        y=(i-1.5)*.38
        box(0,y,h/2,2.4,.38,h,18)
        for j in range(4):
            box((j-1.5)*.6,y,h-.028,.595,.374,.0562,19+(j+i)%3)
        for s in (-1,1):
            box(s*1.106,y,h+.058,.187,.375,.117,17)
            box(s*1.106,y,h+.128,.193,.375,.038,20)


def cherry():
    pot(0,0,0,[(0,.317),(.254,.207),(.97,.128)],22,8)
    rod((0,0,.821),(-.213,0,1.602),.154,22,7)
    for i in range(6):
        x=cos(i*tau/6)
        y=sin(i*tau/6)
        z=1.594+.294*(i%3)
        rod((-.104,0,1.232),(.673*x,.673*y,z),.101,22,6)
        rod((.673*x,.673*y,z),(1.065*x,1.065*y,z+.278),.071,22,5)
        for k in range(2):
            r=1.054-.463*k
            pot(r*x,r*y,z+.094+.286*k,[(0,.277),(.177,.571),(.488,.451),(.601,.193)],25+k,7)
        pot(.963*x,.963*y,z+.628,[(0,.29),(.137,.323),(.224,.117)],27,6)
    pot(-.113,0,2.339,[(0,.585),(.312,.781),(.627,.355)],26,8)


def petals():
    for i in range(29):
        a=i*2.39996
        x=.162*i**.5*cos(a)
        y=.116*i**.5*sin(a)
        pot(x,y,0,[(0,.051+i%2*.022),(.017+i%4*.006,.028)],25+i%3,5)


def wall():
    box(0,0,.134,2.4,.456,.268,18)
    box(0,0,.664,2.37,.284,.802,21)
    for i in range(3):
        box((i-1)*.948,0,.697,.112,.331,.852,22)
    box(0,0,1.118,2.4,.436,.116,23)
    for i in range(12):
        x=(i-5.5)*.2
        rod((x,-.317,1.167),(x,0,1.273),.105,17+i%2,8)
        rod((x,.317,1.167),(x,0,1.273),.105,17+i%2,8)
    rod((-1.2,0,1.309),(1.2,0,1.309),.124,16,8)


def basin():
    pot(0,0,0,[(0,.477),(.237,.328),(.482,.586),(.578,.562)],19,10)
    pot(0,0,.574,[(0,.447),(.017,.432)],28,10)
    for i in range(10):
        a=i*tau/10
        pot(.502*cos(a),.502*sin(a),.549,[(0,.171),(.097,.155)],18+i%2,6)
    pot(0,.301,.586,[(0,.077),(.473,.081)],29,8)
    rod((0,.314,.978),(0,-.134,.926),.069,29,8)
    rod((0,-.134,.926),(0,-.149,.923),.045,16,8)


items={
    span:("Orchard crossing","stone bridge",None,(0,0,0,0)),
    steps:("Bank stairs","stone approach",None,[(0,-2.36,0,0),(0,2.36,0,180)]),
    cherry:("Blossoming cherry","spring tree",(.417,1.588,.417),(-2.514,.781,0,0)),
    petals:("Petal drift","petals pink",None,(-2.242,-.127,0,0)),
    wall:("Tile cap wall","garden fence",(2.399,1.416,.364),(2.467,1.728,0,0)),
    basin:("Garden water bowl","stone bamboo",(.926,.627,.93),(2.252,-.757,0,0)),
}
proxies={
    "span":[proxy(0,.512,0,2.4,.248,3.2)]+[proxy(s*1.097,.933,0,.194,.593,3.19) for s in (-1,1)],
    "steps":[proxy(0,(j+1)*.0795,(1.5-j)*.38,2.4,(j+1)*.159,.38) for j in range(4)]
}
route_height=1.561
route=[(0,1.53),(0,-1.53)]
