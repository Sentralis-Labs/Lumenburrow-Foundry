"""Ashlaunder. Communal medieval washhouse."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,tau
category="structure"
theme=["medieval","urban"]
title="Ashlaunder   /   Washhouse"
palette.extend("3b3039 54434a 645756 826c62 968579 b5a189 cbbb9e 562e2b 854735 b66b42 715057 455664 687b84".split())
sides=(-1,1)


def wall():
    box(0,0,1.119,2,.195,2.238,17)
    for j in range(7):
        n=3+j%2
        for k in range(n):
            box((k+.5)*2/n-1,0,.161+j*.32,2/n-.014,.248+.014*((k+j)%3),.304,18+(k*5+j)%4)
    box(0,0,2.316,2,.299,.168,23)


def tympanum():
    loft([[(x,y,z) for x,z in [(-1.902,0),(1.902,0),(0,1.206)]]
          for y in (.081,-.081)],22)
    for j in range(-2,3):
        h=1.185-.322*abs(j)
        box(j*.51,0,h/2,.112,.203,h,23)
    for s in sides:
        rod((s*1.916,0,.094),(0,0,1.211),.091,24)
    box(0,0,.084,4,.268,.168,23)


def arch():
    for s in sides:
        for j in range(6):
            box(1.551*s,0,.15+j*.302,.909,.303,.300,18+j%3)
        box(1.572*s,0,2.101,.866,.246,.598,18)
    for j in range(10):
        loft([[(r*cos(a),y,1.792+h*sin(a)) for r,y,h in
               [(1.093,-.17,.44),(1.419,-.17,.606),(1.419,.17,.606),(1.093,.17,.44)]]
              for a in [tau*j/20,tau*(j+1)/20]],20+j%2)
        aa,bb=tau*j/20,tau*(j+1)/20
        loft([[(1.277*cos(a),y,z) for a,z in
               [(aa,1.792+.528*sin(aa)),(aa,2.379),(bb,2.379),(bb,1.792+.528*sin(bb))]]
              for y in (.087,-.087)],19)
    box(0,0,2.373,2.631,.223,.054,23)


def roof():
    for s in sides:
        for j in range(5):
            x=s*(2.192-j*.444)
            h=.273*j
            loft([[(u,v,z) for u,z in [(x,h),(x-.502*s,h+.309),(x-.502*s,h+.404),(x,h+.095)]]
                  for v in ((-1,1) if s>0 else (1,-1))],27+j%2)
        box(s*1.918,0,.148,.197,2,.227,23)
    box(0,0,1.406,.246,2,.161,16)
    for s in sides:
        for j in range(4):
            box(.89*s,(j-1.5)*.29,1.027,.667,.181,.081,24)
        box(.89*s,0,.796,.694,1.274,.421,16)


def flue():
    box(0,0,.597,.584,.596,1.194,18)
    for i in range(4):
        box(0,0,.139+.318*i,.623,.633,.219,19+i%2)
    box(0,0,1.224,.743,.746,.154,21)
    for s in sides:
        for t in sides:
            box(.268*s,.269*t,1.452,.081,.081,.352,16)
    pot(0,0,1.569,[(0,.617),(.239,.168)],27,8)


def hearth():
    box(0,0,.156,1.291,1.098,.312,19)
    for s in sides:
        box(.481*s,0,.549,.318,.883,.531,18)
    box(0,.31,.543,1.207,.321,.571,17)
    box(0,0,.884,1.352,1.091,.186,16)
    pot(0,0,.937,[(0,.459),(.279,.547),(.342,.517),(.344,.449),(.219,.437)],17,12)
    pot(0,0,1.18,[(0,.451),(.064,.441)],28,12)
    for j in range(4):
        rod(((j-1.5)*.137,-.444,.391),((j-1.5)*.137,.12,.391),.073,25,7)


items={
    wall:("Coursed stone","masonry wall",(2,2.4,.241),[(-2,0,0,90),(2,0,0,-90),(-1,1,0,0),(1,1,0,0)]),
    tympanum:("Timber gable","plaster panel",(3.812,1.081,.177),[(0,s,2.4,0) for s in sides]),
    arch:("Bathhouse arch","entry stones",None,(0,-1,0,0)),
    roof:("Louver roof","slate vents",(4.109,1.171,1.886),(0,0,2.4,0)),
    flue:("Smoke hood","chimney cap",None,(1.629,.316,2.614,0)),
    hearth:("Corner hearth","water kettle",(1.277,1.188,1.071),(1.177,.316,0,0)),
}
proxies={"flue":[proxy(0,1.128,0,.618,1.241,.632)],"arch":[proxy(s*1.551,1.178,0,.906,2.356,.298) for s in sides]+[proxy(0,2.215,0,2.19,.368,.252)]}
route=[(0,2.721),(0,-.414)]
