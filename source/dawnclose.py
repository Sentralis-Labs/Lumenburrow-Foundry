"""Dawnclose. Romanesque ambulatory in warm ashlar."""
title="Dawnclose   /   Abbey walk"
from source.mesh import box,pot,loft,rod,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("4d393e 755349 9e7560 bd9070 d5ad80 edcb9c f2dcb2 794135 a4563c c97443 404a48 477971 7eb9a6 986031 e4a944".split())
category="structure"


def bay(opening=False,turn=False):
    box(0,0,.085,3,3,.17,18)
    for i in range(6):
        box((i-2.5)*.5,0,.189,.489,2.995,.038,20+i%2)
    if not opening:
        box(0,1.354,1.72,2.998,.291,3.04,19)
        box(0,1.295,.416,2.999,.403,.424,18)
        box(0,1.263,.649,2.998,.462,.095,21)
    for s in [-1,1]:
        x=1.298*s
        box(x,-1.201,.363,.385,.458,.31,19)
        pot(x,-1.201,.503,[(0,.193),(.136,.148),(1.51,.133),(1.647,.191)],21,8)
        box(x,-1.201,2.133,.399,.48,.134,20)
        if opening:
            box(x,1.303,1.733,.398,.372,3.066,19)
    for i in range(13):
        a=i*pi/13
        b=(i+1)*pi/13-.003
        loft([[(r*cos(t),y,2.197+r*.779*sin(t)) for t,r in [(a,1.094),(a,1.498),(b,1.498),(b,1.094)]] for y in [-.989,-1.422]],22 if i==6 else 19+i%3)
    box(0,0,3.414,2.997,2.986,.174,18)
    for i in range(6):
        y=(i-2.5)*.5
        box(0,y,3.552+.057*i,2.998,.5,.106+.114*i,23+i%2)
    if turn:
        box(1.369,0,1.774,.261,2.412,3.148,19)


def gallery():
    bay()
    for j in range(3):
        box(j-1,1.194,1.137,.788,.062,.698,18)
        box(j-1,1.157,1.137,.683,.034,.593,20)


def elbow():
    bay(True,True)
    for j in range(3):
        box(1.212,j*.491-.559,1.641,.105,.332,2.822,20)
    box(1.139,0,2.962,.195,1.944,.237,21)


def garden():
    bay(True)
    for s in [-1,1]:
        x=s*.998
        box(x,1.256,1.719,.179,.292,3.042,18)
        for j in range(4):
            a=x-s*.369
            box(a,1.212-j*.184,.937,.084,.142,1.44,27)
        for z in [.489,1.321]:
            box(a, .941,z,.132,.794,.085,26)
        box(s*.799,1.211,.957,.459,.117,.116,26)
    box(0,1.263,2.766,2.063,.281,.913,20)


def bell():
    bay()
    for s in [-1,1]:
        box(.639*s,.978,1.842,.143,.456,2.441,17)
    box(0,.955,2.786,1.402,.447,.172,16)
    pot(0,.762,1.579,[(0,.444),(.16,.413),(.39,.248),(.887,.209),(1.161,.096)],29)
    pot(0,.762,1.621,[(0,.46),(.074,.452)],30)
    pot(0,.762,1.351,[(0,.081),(.203,.063),(.313,.057)],16,7)


def basin():
    bay()
    pot(0,.637,.204,[(0,.446),(.147,.329),(.645,.207),(.837,.528),(.948,.542)],22)
    pot(0,.637,1.151,[(0,.455),(.022,.454)],27)
    box(0,1.111,1.667,.477,.311,.726,18)
    rod((0,1.032,1.801),(0,.596,1.801),.089,29,8)
    rod((0,.597,1.801),(0,.597,1.166),.037,28,6)


def chapter():
    bay(True)
    for s in [-1,1]:
        box(.988*s,1.275,1.769,.612,.393,3.122,19)
        box(.723*s,1.091,1.424,.212,.473,2.432,21)
        for j in range(4):
            box(.881*s,1.056,.438+j*.601,.204,.502,.245,18)
    box(0,1.289,2.928,1.448,.398,.784,19)
    box(0,1.149,2.487,1.922,.628,.245,22)
    for j in range(7):
        rod(((j-3)*.193,1.041,2.662),((j-3)*.193,1.041,3.184),.039,17)


items={
    gallery:("Quiet arcade","recess panels",None,(-7.5,0,0,0)),
    garden:("Garden wicket","open gate",None,(-4.5,0,0,0)),
    chapter:("Chapter entrance","lintel gate",None,(-1.5,0,0,0)),
    bell:("Call bell","cloister bronze",None,(1.5,0,0,0)),
    basin:("Lavabo","hand fountain",None,(4.5,0,0,0)),
    elbow:("Gallery return","corner passage",None,(7.5,0,0,0)),
}
proxies={}
for m in items:
    shapes=[proxy(0,.104,0,3,.208,3),proxy(0,3.629,0,3,.614,2.988)]
    shapes.extend(proxy(s*1.291,1.204,1.204,.392,1.992,.411) for s in [-1,1])
    shapes.append(proxy(0,2.761,1.202,2.989,1.122,.413))
    if m in (garden,chapter):
        shapes.extend(proxy(s*1.057,1.297,-1.241,.857,2.178,.429) for s in [-1,1])
        shapes.append(proxy(0,2.854,-1.242,2.927,.936,.431))
    elif m==elbow:
        shapes.append(proxy(1.355,1.755,0,.289,3.094,2.016))
    else:
        shapes.append(proxy(0,1.734,-1.313,2.998,3.052,.37))
    if m==basin:shapes.append(proxy(0,.702,-.623,1.07,.988,1.033))
    if m==bell:shapes.append(proxy(0,1.967,-.829,1.389,1.466,.728))
    if m==garden:shapes.extend(proxy(.629*s,.958,-.863,.129,1.5,.556) for s in [-1,1])
    proxies[m.__name__]=shapes
route_height=1.123
route=[(-8.612,.329),(8.104,.329)]
