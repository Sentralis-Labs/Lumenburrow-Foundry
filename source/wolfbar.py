"""Wolfbar. Castle portcullis."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import sin,cos,tau
palette.extend("282637 353749 515166 68687c 867f84 aca098 533432 744035 a25d3a c58643 d5a457 9d3441".split())
category="structure"
theme=["medieval","castle"]
title="Wolfbar   /   Gatehouse"
sides=(-1,1)


def arch():
    for s in sides:
        for i in range(8):
            box(s*1.921,0,i*.342+.171,1.062,1.168,.342,18+i%3)
        for z in (.151,2.608):
            box(s*1.91,0,z,1.184,1.341,.291,21)
        for i in range(4):
            box(s*2.183,-.622,3.172+.391*i,.504,.176,.373,19+i%2)
    for j in range(13):
        loft([[(r*cos(a),y,2.732+r*sin(a)) for r,y in
               [(1.391,-.624),(2.161,-.624),(2.161,.624),(1.391,.624)]]
              for a in (j*tau/26,(j+1)*tau/26)],19+j%3)
    box(0,0,4.899,5.119,1.391,.282,18)
    for s in sides:
        for j in range(4):
            box(s*(1.022+.411*j),0,4.617,.422,1.19,.329,18+j%2)
        box(2.198*s,0,3.591,.492,1.166,1.92,18)


def gate():
    for j in range(9):
        x=(j-4)*.32
        box(x,0,1.748,.099,.12,2.984,17)
        loft([[(x+a*w,b*w,z) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for w,z in [(.008,0),(.104,.293)]],18)
    for k in range(6):
        z=.479+k*.533
        box(0,-.064,z,2.893,.074,.103,16)
        for j in range(9):
            box((j-4)*.32,-.102,z,.054,.035,.057,25)


def guide():
    box(0,0,1.835,.328,.264,3.67,22)
    for s in sides:
        box(.162*s,-.173,1.817,.058,.142,3.634,17)
    for j in range(5):
        z=.249+j*.756
        box(0,0,z,.456,.337,.118,18)
        rod((-.226,-.212,z),(.231,-.212,z),.084,16,8)


def weight():
    for j in range(4):
        box(0,0,.159+j*.314,.699,.619,.312,19+j%2)
    for s in sides:
        box(s*.247,0,.648,.083,.698,1.296,16)
    box(0,0,1.281,.634,.139,.143,17)
    for s in sides:
        rod((s*.209,0,1.31),(0,0,1.613),.053,18,6)


def pulley():
    box(0,0,.071,2.101,.779,.142,17)
    for s in sides:
        x=s*.586
        rod((x,-.232,.491),(x,.232,.491),.359,22,12)
        for t in sides:
            rod((x,.197*t,.491),(x,.263*t,.491),.414,24,12)
            box(x,.321*t,.37,.198,.102,.611,16)
        rod((x,-.437,.491),(x,.438,.491),.101,26,8)


def capstan():
    pot(0,0,0,[(0,.721),(.177,.729),(.27,.462),(.918,.416),(1.011,.606),(1.216,.561)],23)
    for j in range(7):
        pot(0,0,.311+j*.076,[(0,.473),(.056,.47)],16,10)
    for j in range(6):
        a=j*tau/6
        rod((0,0,1.094),(1.221*cos(a),1.221*sin(a),1.094),.069,25,6)
    pot(0,0,1.196,[(0,.23),(.157,.162)],17,8)


items={
    arch:("Passage arch","castle masonry",None,(0,1.219,0,0)),
    gate:("Drop gate","iron spikes",(2.849,3.224,.19),(0,.396,2.349,0)),
    guide:("Chain guide","roller run",(.375,3.571,.324),[(s*1.656,.342,0,0) for s in sides]),
    weight:("Counterweight","stone straps",(.701,1.337,.653),(-2.893,.209,0,16)),
    pulley:("Twin pulley","cable wheels",(2.036,.877,.71),(-2.181,-1.337,0,4)),
    capstan:("Winding capstan","gate handles",(1.387,1.242,1.362),(2.198,-1.468,0,-6)),
}
proxies={"arch":[proxy(s*1.918,2.467,0,1.117,4.934,1.207) for s in sides]+[proxy(0,4.232,0,2.712,1.482,1.251)]}
route=[(0,2.539),(0,-2.47)]
