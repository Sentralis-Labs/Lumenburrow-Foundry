"""Hearthstride. Hill caravan camp."""
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import tau,sin,cos
category="structure"
theme=["rural","medieval"]
title="Hearthstride   /   Caravan camp"
palette.extend("362636 55323a 734336 9d5637 ca7a48 e3a862 f2ce86 4d5262 3e6461 5e835b 99aa64 9c3941 f9713c ffd058".split())
sides=(-1,1)


def tent():
    for s in sides:
        for t in sides:
            box(s*1.485,t*1.137,.146,.257,.274,.292,17)
            rod((s*1.485,t*1.137,.124),(0,t*1.137,2.561),.108,19,6)
        rod((s*1.485,-1.194,.237),(s*1.485,1.194,.237),.084,18)
        loft([[(x,y,z) for x,z in [(0,2.621),(s*.883,1.171),(s*.926,1.211),(0,2.695)]]
              for y in ((1.282,-1.282) if s==1 else (-1.282,1.282))],25)
        for j in range(7):
            y=(j-3)*.361
            box(s*.908,y,1.171,.074,.352,.171,22 if j%2 else 26)
    rod((0,-1.456,2.59),(0,1.456,2.59),.087,17)


def bedding():
    box(0,0,.083,1.076,1.957,.166,17)
    box(0,-.209,.197,1.038,1.496,.137,24)
    for y in (-.781,-.624,.364):
        box(0,y,.267,1.041,.068,.024,21)
    rod((-.517,.728,.31),(.517,.728,.31),.174,22,10)
    for s in sides:
        rod((s*.301,.728,.31),(s*.379,.728,.31),.188,18,10)


def pile():
    for s in sides:
        box(.614*s,0,.076,.163,1.187,.152,17)
    for j in range(3):
        for k in range(4-j):
            y=(k-1.5+j*.5)*.294
            h=.288+j*.239
            d=.896+.041*((j+k)%3)
            rod((-d,y,h),(d,y,h),.148,18+j%2,8)
            for s in sides:
                rod((s*(d-.021),y,h),(s*(d+.014),y,h),.111,21,8)


def table():
    for s in sides:
        for t in sides:
            box(.489*s,.346*t,.332,.137,.153,.664,18)
    box(0,0,.678,1.296,.953,.162,23)
    pot(0,0,.733,[(0,.307),(.244,.461),(.327,.418),(.168,.273)],16,10)
    for i in range(5):
        a=tau*i/5
        pot(.183*cos(a),.183*sin(a),.944,[(0,.123),(.209,.151),(.441+.11*(i%2),.023)],28+i%2,6)


def saddle():
    for s in sides:
        for t in sides:
            rod((s*.382,t*.399,.064),(s*.382,-t*.069,1.151),.083,18)
            box(.382*s,.399*t,.056,.192,.195,.112,17)
        rod((s*.443,-.313,1.087),(s*.443,.313,1.087),.109,17)
        box(0,s*.291,.811,.884,.237,.468,27)
        box(0,s*.311,1.047,.914,.262,.128,19)
        for t in sides:
            box(.281*t,.421*s,.817,.089,.056,.49,21)
    box(0,0,1.092,.817,.531,.163,18)


def hitch():
    for s in sides:
        box(1.077*s,0,.647,.184,.193,1.294,18)
        box(1.077*s,0,.141,.367,.489,.282,23)
        rod((1.077*s,0,.611),(.554*s,0,1.112),.089,19)
    box(0,0,1.157,2.623,.199,.186,17)
    for x in (-.268,0,.268):
        pot(x,0,1.23,[(0,.079),(.093,.079)],21,8)
        rod((x,-.127,1.221),(x,-.127,.479),.036,22)
        rod((x,-.127,.483),(x,.129,.483),.042,22)
        rod((x,.127,.483),(x,.127,1.218),.036,22)


items={
    tent:("Open tent","cloth rafters",None,(0,1.053,0,0)),
    bedding:("Camp bed","blanket bolster",(1.061,.299,1.925),(-.422,1.137,0,0)),
    pile:("Cut wood","log stack",(1.844,.857,1.116),(2.991,1.753,0,7)),
    table:("Brazier table","campfire",(1.244,1.11,.932),(2.44,-.397,0,-8)),
    saddle:("Pack saddle","twin panniers",(.978,1.169,.869),(-2.742,.922,0,17)),
    hitch:("Tether rail","rope hitch",(2.36,1.245,.224),(-1.732,-1.724,0,8)),
}
proxies={"tent":[proxy(s*1.187,.664,0,.711,1.328,2.397) for s in sides]+[proxy(0,2.301,0,1.653,.735,2.592)]}
route=[(.641,2.731),(.641,.478)]
