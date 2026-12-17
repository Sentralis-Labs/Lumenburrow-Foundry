"""Runstone. Twin stone channels with shared one-metre centers."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["rural","medieval"]
title="Runstone   /   Road drainage"
palette.extend("332735 503536 80463c ac6946 edbd72 494054 676173 908690 b6aca1 365553 629178 77bdaa c3ebe3".split())


def bed():
    box(0,0,.057,2.32,2,.114,22)
    for s in (-1,1):
        box(s*.5,0,.117,.826,2,.022,26)
        for i in range(7):
            box(s*.5+.257*sin(i*5),.262*(i-3),.129,.039,.181,.004,28)
    for x in (-1,0,1):
        box(x,0,.224,.18,2,.229,23)


def spill():
    bed()
    for i in range(8):
        x=(i-3.5)*.256
        box(x,0,.224,.251,.381,.206,23+i%2)
        if i%4 not in (0,3):
            box(x,-.097,.329,.234,.339,.019,27)
            rod((x,-.229,.332),(x,-.379,.14),.073,28,6)


def culvert():
    bed()
    for s in (-1,1):
        x=.5*s
        for j in range(9):
            a,b=j*pi/9,(j+1)*pi/9
            loft([[(x+r*cos(t),y,.328+r*sin(t)) for r,t in [(.408,a),(.507,a),(.507,b),(.408,b)]]
                  for y in [1,-1]],22+j%3)
        box(x,0,.871,1.03,2,.107,22)
    for i in range(10):
        box(0,(i-4.5)*.2,.983,2.32,.2,.116,23+i%2)


def ditch():
    bed()
    for s in (-1,1):
        for j in range(8):
            y=(j-3.5)*.25
            box(s*1.077,y,.229,.166,.249,.232,23+j%2)
            rod((s*1.053,y,.289),(s*1.26,y,.316+.046*(j%3)),.032,14,5)


def crossing():
    for s in (-1,1):
        box(s*1.277,0,.184,.24,1.546,.368,23)
        box(0,s*.589,.426,2.951,.161,.132,17)
        for t in (-1,1):
            box(t*1.276,s*.708,.924,.109,.109,1.223,18)
        rod((-1.39,.707*s,1.441),(1.39,.707*s,1.441),.066,20)
        rod((-1.286,.707*s,.979),(1.286,.707*s,.979),.032,19,6)
    for j in range(15):
        box((j-7)*.2,0,.538,.2,1.435,.096,19+j%2)


def grate():
    for s in (-1,1):
        box(s*1.06,0,.481,.131,.294,.962,18)
        box(s*1.06,0,.104,.219,.79,.208,23)
    rod((-1.173,0,.866),(1.173,0,.866),.067,22,8)
    for i in range(14):
        x=(i-6.5)*.137
        rod((x,0,.841),(x,-.477,.108),.031,22,6)
        rod((x,-.477,.108),(x,-.63,.146),.031,23,6)
    for s in (-1,1):
        x=.806*s
        rod((x-.058,0,.866),(x+.058,0,.866),.118,17,8)


def basin():
    box(0,0,.089,1.644,1.513,.178,23)
    box(0,0,.226,1.51,1.394,.144,26)
    for s in (-1,1):
        for j in range(3):
            box(s*.719,0,.259+.159*j,.171,1.482,.158,23+j%2)
        box(0,s*.667,.273,1.329,.154,.187,22)
        for t in (-1,1):
            box(.487*t,.665*s,.516,.321,.161,.329,24)
    for i in range(11):
        pot(.444*sin(i*4),.432*cos(i*3),.29,[(0,.118),(.091,.092),(.13,.04)],22+i%3,6)


items={
    spill:("Twin spillway","notched weir",(2.315,.314,2),(0,-2,0,0)),
    culvert:("Paired culvert","arched stone",(2.315,1.041,2),(0,2,0,0)),
    ditch:("Split drain","stone ditch",(2.315,.341,2),(0,0,0,0)),
    crossing:("Drain bridge","inspection boards",None,(0,0,0,0)),
    grate:("Raking grate","hinged debris",(2.178,.914,.344),(-2.352,-1.366,0,0)),
    basin:("Silt basin","runoff stones",(1.597,.64,1.457),(2.49,1.209,0,0)),
}
proxies={"crossing":[proxy(0,.538,0,3,.096,1.435)]+[proxy(0,1.044,s*.707,2.697,.916,.094) for s in (-1,1)]}
route_height=1.51
route=[(-1.147,0),(1.132,0)]
