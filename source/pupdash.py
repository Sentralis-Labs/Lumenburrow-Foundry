"""Dog Agility Course. A straight central lane with side obstacles."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("1a2344 2a4278 305abb 5b8ad5 5dc7dd fcf4dd ffce4d e99829 e66b3c a6392d 317861 58ad7d 9cdae0 603e49 92655b c59867".split())
theme=["modern","sport","park"]
title="Dog Agility Course"
category="structure"


def weave():
    box(0,0,.019,.137,3.264,.038,17)
    for j in range(6):
        y=(j-2.5)*.596
        box(0,y,.023,.566,.103,.046,18)
        for k in range(4):
            rod((0,y,.032+k*.248),(0,y,.281+k*.248),.029,21 if k%2 else 24,6)


def tunnel():
    for i in range(10):
        a,b=i*pi/10,(i+1)*pi/10
        for j in range(3):
            y=-.915+j*.61
            loft([[(r*cos(t),v,r*sin(t)) for r,t in [(.488,a),(.572,a),(.572,b),(.488,b)]]
                  for v in (y+.61,y)],18 if j!=1 else 22)
    for s in (-1,1):
        box(s*.541,0,.042,.167,1.865,.084,17)
        for j in (-1,1):
            box(s*.634,j*.496,.113,.259,.371,.226,24)


def table():
    for s in (-1,1):
        for t in (-1,1):
            box(.526*s,.525*t,.231,.081,.082,.462,17)
            box(.526*s,.525*t,.041,.135,.137,.082,21)
        box(.523*s,0,.318,.068,1.074,.081,18)
    box(0,0,.439,1.247,1.247,.101,18)
    box(0,0,.496,1.184,1.184,.019,22)
    for s in (-1,1):
        box(.465*s,0,.506,.048,.977,.007,21)


def broad():
    for s in (-1,1):
        box(s*.524,0,.027,.075,1.241,.054,17)
    for j in range(4):
        y=(j-1.5)*.308
        h=.124+j*.046
        for s in (-1,1):
            box(s*.521,y,h/2,.087,.183,h,18)
        box(0,y,h,1.229,.202,.054,22 if j%2 else 21)
        box(0,y-.079,h+.027,1.181,.032,.005,24)


def panel():
    for s in (-1,1):
        x=s*.701
        box(x,0,.049,.151,.705,.098,17)
        box(x,0,.545,.094,.094,1.09,21)
        box(x,0,1.057,.128,.126,.071,24)
        for j in range(4):
            box(x,0,.212+j*.194,.097,.097,.083,18)
    for j in range(3):
        box(0,0,.106+.173*j,1.371,.062,.171,21 if j%2 else 24)
    rod((-.713,0,.594),(.713,0,.594),.037,18,8)


def hoop():
    for s in (-1,1):
        box(s*.723,0,.043,.154,.774,.086,17)
        box(s*.723,0,.727,.069,.071,1.454,18)
        box(s*.595,0,.724,.277,.064,.061,21)
    box(0,0,1.43,1.503,.083,.074,17)
    for i in range(16):
        a,b=i*pi/8,(i+1)*pi/8
        loft([[(r*cos(t),v,.724+r*sin(t)) for r,t in [(.393,a),(.515,a),(.515,b),(.393,b)]]
              for v in (.069,-.069)],24 if (i//2)%2 else 22)


items={
    weave:("Weave poles","six slalom posts",None,(-3.441,.031,0,0)),
    tunnel:("Training tunnel","yellow band",None,(0,.039,0,0)),
    table:("Pause table","grip deck",(1.247,.508,1.247),(3.18,1.828,0,0)),
    broad:("Broad jump","four slats",None,(-1.814,-1.672,0,0)),
    panel:("Panel hurdle","striped wings",None,(2.637,-1.721,0,0)),
    hoop:("Tire jump","orange segments",None,(-1.75,1.674,0,0)),
}
proxies={
    "weave":[proxy(0,.526,-(i-2.5)*.596,.074,1.02,.074) for i in range(6)]+[proxy(0,.019,0,.181,.038,3.264)],
    "tunnel":[proxy(.528*s,.187,0,.216,.374,1.834) for s in (-1,1)]+[proxy(0,.487,0,.876,.169,1.83)],
    "broad":[proxy(0,(.151+j*.046)/2,-(j-1.5)*.308,1.229,.151+j*.046,.202) for j in range(4)],
    "panel":[proxy(.701*s,.54,0,.108,1.08,.124) for s in (-1,1)]+[proxy(0,.315,0,1.31,.63,.073)],
    "hoop":[proxy(.72*s,.729,0,.083,1.458,.087) for s in (-1,1)]+[proxy(.459*s,.724,0,.187,.691,.138) for s in (-1,1)]+[proxy(0,y,0,.712,.178,.138) for y in (.295,1.153)]+[proxy(0,1.431,0,1.482,.073,.083)]
}
route=[(1.192,3.182),(1.192,-3.341)]
