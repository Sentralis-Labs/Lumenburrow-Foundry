"""Sealwind. Brass and indigo courier airship for Bellmoor."""
title="Sealwind   /   Express post"
from source.mesh import loft,pot,rod,box,palette,face
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("1a1b30 293052 404978 656e9a 803243 cb4941 ee7b43 edaf52 ffde91 f3deb1 216b73 59c8bc 734134 ab613c".split())
theme=["fantasy","travel"]
category="structure"
deck=1.22
rotor=1.079


def courier():
    profile=[(-6.38,.19),(-5.94,.94),(-4.579,1.808),(-2.141,2.271),(1.551,2.242),(3.69,1.886),(5.674,1.138),(6.741,.194)]
    rings=[[(x,r*cos(i*pi/8),5.862+r*sin(i*pi/8)) for i in range(16)] for x,r in profile]
    face(reversed(rings[0]),23)
    face(rings[-1],23)
    for j,(a,b) in enumerate(zip(rings,rings[1:])):
        for i in range(16):
            c=21 if j in [0,6] else 25 if i in [0,1,8,9] else 17+i%2
            face([a[i-1],a[i],b[i],b[i-1]],c)
    for x,r in profile[2:6]:
        rod((x-.059,0,5.862),(x+.059,0,5.862),r*1.043,23,16)
    for s in [-1,1]:
        for x in [-2.141,1.551]:
            rod((x,s*2.196,5.842),(x,s*1.032,1.181),.049,28,5)
        for i in range(4):
            x=-1.45+i*.754
            rod((x,2.24*s,5.974),(x+.409,2.213*s,5.576),.102,20,4)
        for x in [-2.374,-.521,1.432,2.314]:
            box(x,s*.932,2.177,.114,.143,2.201,28)
        for i in range(5):
            x=(i-2)*.957
            if i!=2:
                box(x,s*.917,2.201,.824,.084,1.944,26+i%2)
                box(x,s*.968,2.196,.053,.051,1.927,23)
        box(0,s*.983,3.228,5.093,.136,.166,23)
    loft([[ (x+u*w,v*d,z) for u,v in [(-1,-.523),(-.681,-1),(.717,-1),(1,-.618),(1,.618),(.717,1),(-.681,1),(-1,.523)] ] for x,w,d,z in [(0,1.723,.534,0),(0,2.56,.856,.647),(-.111,2.968,1.011,deck)]],28)
    box(0,0,1.152,5.136,1.983,.132,29)
    box(0,0,3.333,5.214,2.153,.154,17)
    for x in [-2.476,2.476]:
        box(x,0,2.216,.129,1.912,2.056,18)
        for s in [-1,1]:
            box(x*1.032,s*.437,2.347,.082,.712,1.218,27)
    rod((-6.92,0,5.862),(-6.254,0,5.862),.196,23,8)


def motor():
    rod((-.612,0,rotor),(.747,0,rotor),.373,17,10)
    for x in [-.441,.464]:
        rod((x,0,rotor),(x+.089,0,rotor),.411,23,10)
    rod((-.158,0,rotor),(-.158,1.862,rotor-.63),.098,28,6)
    rod((.41,0,rotor),(.41,1.862,rotor-.63),.098,28,6)
    rod((.651,0,rotor),(1.083,0,rotor),.146,20,8)
    for i in range(3):
        a=2*pi*i/3
        rod((.969,0,rotor),(.969,.842*sin(a),rotor-.842*cos(a)),.139,29,5)
        rod((.969,.828*sin(a),rotor-.828*cos(a)),(.969,rotor*sin(a),rotor-rotor*cos(a)),.117,23,5)


def rudder():
    for s in [-1,1]:
        loft([[(x,y,2.17+z*s) for x,z in [(0,0),(.631,1.97),(2.033,2.17),(1.734,0)][::s]] for y in [-.107,.107]],20)
        for t in [-1,1]:
            rod((.481,.116*t,2.17+s*.983),(1.811,.116*t,2.17+s*1.398),.104,23)
        loft([[(x,s*y,z) for x,y in [(0,0),(1.731,0),(1.989,2.983),(.943,2.714)][::s]] for z in [2.088,2.252]],18)

def bridge():
    box(0,0,.092,1.882,3.6,.184,28)
    for j in range(12):
        box(0,.3*(j-5.5),.195,1.9,.283,.054,29)
    for s in [-1,1]:
        for j in range(5):
            box(.891*s,.867*(j-2),.784,.083,.087,1.146,17)
        for h in [.684,1.278]:
            box(.891*s,0,h,.076,3.6,.071,23)


def crane():
    pot(0,0,0,[(0,.74),(.221,.722),(.521,.413)],17,8)
    pot(0,0,.481,[(0,.318),(.196,.302)],23,8)
    box(0,0,1.896,.311,.321,2.583,28)
    rod((0,0,1.676),(1.385,0,3.177),.135,29)
    box(.757,0,3.217,2.576,.243,.241,28)
    rod((1.791,-.18,3.213),(1.791,.182,3.213),.279,23,10)
    rod((1.987,0,3.171),(1.987,0,1.274),.034,17)
    for s in [-1,1]:
        rod((1.987,0,1.301),(1.987,.423*s,.847),.052,17)
    box(1.987,0,.808,1.343,.931,.108,23)


def cage():
    for z in [.067,1.173]:
        box(0,0,z,1.285,.844,.134,17)
    for s in [-1,1]:
        for t in [-1,1]:
            box(.603*s,.386*t,.627,.077,.078,1.201,23)
        for x in [-.376,0,.376]:
            box(x,.39*s,.631,.049,.042,1.166,28)
    for j in range(3):
        box(0,0,.277+j*.318,1.13,.717,.291,20+j)
        box(0,-.364,.283+j*.318,.456,.029,.112,25)


items={
    courier:("Postal dirigible","mail envelope",None,(0,0,0,0)),
    motor:("Screw drive","propeller outrigger",None,[(1.781,-2.809,.75,0),(1.781,2.809,.75,180)]),
    rudder:("Tail fins","rudder planes",None,(5.724,0,3.692,0)),
    bridge:("Mooring spur","boarding ramp",None,(0,-2.801,.998,0)),
    crane:("Mail derrick","dock hoist",(.706,3.22,.674),(-5.011,-2.889,0,0)),
    cage:("Post cage","sealed freight",(1.289,1.234,.842),(-3.024,-2.889,.862,0)),
}
proxies={
    "courier":[proxy(0,.609,0,5.39,1.218,2.011),proxy(0,5.858,0,10.484,3.656,3.7)]+[proxy(s*1.584,2.194,0,2.112,1.926,1.949) for s in [-1,1]],
    "bridge":[proxy(0,.111,0,1.884,.222,3.6)]+[proxy(s*.891,.787,0,.088,1.13,3.6) for s in [-1,1]],
}
route_height=2.133
route=[(0,4.369),(0,-.714)]
