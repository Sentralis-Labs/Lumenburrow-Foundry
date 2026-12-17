"""Vaultline. Community gymnastics floor."""
title="Vaultline   /   Training hall"
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["modern","urban"]
palette.extend("1a293d 233d67 275090 4277b8 71badc c4e6e9 f4eedf 7d3936 ba4c32 ec8140 e4b784 c58f64 55657d 94a9b4".split())


def foot(x,y,d):
    box(x,y,.072,.146,d,.096,28)
    for s in [-1,1]:
        box(x,y+s*(d/2-.061),.041,.22,.164,.082,16)


def beam():
    for s in [-1,1]:
        x=s*1.754
        foot(x,0,1.119)
        rod((x,0,.112),(x,0,1.089),.068,29,8)
        rod((x,0,.626),(x,0,1.086),.086,18,8)
        for t in [-1,1]:
            rod((x,t*.446,.088),(x,0,.639),.046,28,6)
        box(x,0,1.039,.418,.149,.084,16)
    box(0,0,1.151,5,.103,.198,26)
    box(0,0,1.194,4.996,.129,.061,27)
    for s in [-1,1]:
        box(s*2.467,0,1.151,.071,.135,.211,23)


def vault():
    box(0,0,.072,1.44,.819,.144,17)
    pot(0,0,.144,[(0,.393),(.253,.172),(.856,.16)],18)
    pot(0,0,.722,[(0,.193),(.127,.193),(.251,.268)],29)
    def rim(z,x,w,d):
        return [(x+w*cos(i*pi/7),d*sin(i*pi/7),z) for i in range(14)]
    loft([rim(.93,0,.452,.341),rim(1.074,-.058,.611,.466)],24)
    loft([rim(1.074,-.058,.611,.466),rim(1.209,.012,.574,.447),rim(1.253,.133,.388,.381)],26)


def bars():
    for y,h in [(-.797,1.72),(.797,2.52)]:
        for x in [-1.245,1.245]:
            foot(x,y,1.166)
            rod((x,y,.079),(x,y,h),.048,29,8)
            rod((x,y,.108),(x,y,h*.656),.065,18,8)
            rod((x,y,h-.108),(x,y,h+.039),.069,25,8)
            for s in [-1,1]:
                rod((x,y+s*.49,.107),(x,y,1.18),.022,28,6)
        rod((-1.273,y,h),(1.273,y,h),.029,26,10)


def horse():
    for x in [-.479,.479]:
        foot(x,0,.992)
        for y in [-.35,.35]:
            rod((x,y,.078),(x,0,.879),.069,28,6)
    box(0,0,.897,1.566,.348,.134,23)
    box(0,0,1.034,1.609,.405,.173,27)
    for x in [-.232,.232]:
        for y in [-.136,.136]:
            rod((x,y,1.114),(x,y,1.247),.035,22,8)
        rod((x,-.15,1.241),(x,.15,1.241),.034,22,8)

def rings():
    for x in [-1.134,1.134]:
        foot(x,0,1.994)
        box(x,0,1.929,.106,.121,3.692,17)
        for s in [-1,1]:
            rod((x,s*.857,.11),(x,0,1.621),.038,29)
    box(0,0,3.831,2.383,.128,.118,19)
    for x in [-.276,.276]:
        box(x,0,3.162,.049,.023,1.274,16)
        box(x,0,2.667,.091,.06,.079,25)
        for j in range(14):
            def pt(i):
                return (x+.131*cos(i*pi/7),0,2.399+.131*sin(i*pi/7))
            rod(pt(j),pt(j+1),.019,26,6)


def floor():
    box(0,0,.044,4.752,3.241,.088,17)
    for i in range(5):
        box((i-2)*.948,0,.104,.944,3.221,.032,19)
    for s in [-1,1]:
        box(s*2.039,0,.123,.062,2.656,.006,22)
        box(0,s*1.297,.123,4.015,.062,.006,22)
        for t in [-1,1]:
            box(s*2.226,t*1.451,.124,.226,.162,.008,25)


items={
    beam:("Balance beam","padded suede",None,(-5.391,2.66,0,0)),
    rings:("Still rings","suspended straps",None,(0,2.66,0,0)),
    bars:("Uneven bars","asymmetric rails",None,(5.391,2.66,0,0)),
    floor:("Practice mat","boundary lines",(4.752,.12,3.241),(-5.391,-2.66,0,0)),
    horse:("Pommel horse","double grips",(1.609,1.23,.599),(0,-2.66,0,0)),
    vault:("Vaulting table","curved pad",(1.41,1.25,.874),(5.391,-2.66,0,0)),
}
proxies={
    "rings":[proxy(s*1.134,1.907,0,.136,3.814,1.821) for s in [-1,1]]+[proxy(0,3.831,0,2.383,.118,.128)],
    "bars":[proxy(0,h/2,y,2.56,h,.229) for h,y in [(1.752,.797),(2.552,-.797)]],
    "beam":[proxy(0,1.151,0,5,.207,.135)]+[proxy(s*1.754,.513,0,.221,1.026,.999) for s in [-1,1]],
}
route=[(0,0),(0,-4.2)]
