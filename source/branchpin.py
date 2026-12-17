"""Branchpin. Rural railway infrastructure."""
title="Branchpin   /   Wayside"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("1b2031 374157 617489 aab4bc 78402f bc6942 e4a643 ffe2a7 743332 c6473b 16484e 317776".split())
category="structure"
theme=["rural","industrial"]


def track(turn):
    def point(t,u,z):
        if not turn:
            return (4.4*t,u,z)
        a=t*pi/6
        return ((12-u)*sin(a),12-(12-u)*cos(a),z)
    def bar(t0,t1,u,w,z,h,c):
        loft([[point(t,v,b) for v,b in [(u-w,z),(u+w,z),(u+w,z+h),(u-w,z+h)]] for t in [t0,t1]],c)
    n=12 if turn else 8
    for i in range(n):
        t=(i+.5)/n
        bar(t-.214/n,t+.214/n,0,1.026,0,.117,20+i%2)
        for s in [-1,1]:
            bar(t-.117/n,t+.117/n,s*.6,.129,.116,.036,16)
    for i in range(n if turn else 1):
        for s in [-1,1]:
            a,b=(i/n,(i+1)/n) if turn else (0,1)
            bar(a,b,s*.6,.044,.117,.097,17)
            bar(a,b,s*.6,.067,.206,.034,19)


def straight():
    track(False)


def curve():
    track(True)


def buffers():
    for s in [-1,1]:
        box(0,s*.613,.077,1.541,.192,.154,17)
        rod((-.576,s*.613,.095),(.427,s*.613,.873),.098,18)
        box(.521,.613*s,.47,.172,.173,.902,17)
    box(.471,0,.891,.273,1.931,.346,25)
    for j in range(4):
        box(.618,(j-1.5)*.461,.891,.042,.219,.337,23)


def signal():
    box(0,0,.163,.641,.648,.326,17)
    box(0,0,1.874,.183,.184,3.64,23)
    for i in range(7):
        box(0,0,.362+.429*i,.213,.216,.127,16)
    box(.541,-.129,3.168,1.764,.094,.273,25)
    box(1.144,-.184,3.168,.183,.029,.272,23)
    for i in range(2):
        z=3.036+i*.281
        rod((0,-.152,z),(0,-.229,z),.168,16,10)
        rod((0,-.224,z),(0,-.261,z),.102,27 if i else 10,10)
    for s in [-1,1]:
        box(s*.216,.256,1.523,.041,.057,2.913,18)
    for j in range(10):
        box(0,.251,.124+j*.293,.456,.056,.059,18)
    for z in [.516,2.518]:
        box(0,.169,z,.449,.253,.045,18)


def stack():
    for j in range(5):
        for k in range(4):
            box((k-1.5)*.263,.049*sin(k+j),.059+j*.118,.24,2.051,.118,20+(j+k)%2)
    for s in [-1,1]:
        box(0,s*.673,.587,1.06,.082,.041,17)
        for t in [-1,1]:
            box(.521*t,s*.673,.302,.04,.082,.594,17)


def whistle():
    pot(0,0,0,[(0,.123),(.137,.121),(.193,.061),(1.988,.054)],17,8)
    box(0,-.069,1.782,.618,.078,.612,23)
    for s in [-1,1]:
        rod((.231*s,-.143,1.987),(.114*s,-.143,1.571),.043,16)
        rod((.114*s,-.143,1.571),(0,-.143,1.841),.043,16)

items={
    straight:("Tangent","straight rails",None,(-4.941,0,0,0)),
    curve:("Thirty degree bend","curved rails",None,(-.541,0,0,0)),
    buffers:("End stop","buffer beam",(1.362,1.01,1.608),(-5.704,0,0,0)),
    signal:("Home semaphore","signal ladder",(.431,3.598,.467),(-3.428,1.537,0,0)),
    stack:("Bound sleepers","timber stock",(1.043,.608,2.041),(.074,2.649,0,0)),
    whistle:("Whistle board","track sign",(.221,2.034,.22),(3.851,-.996,0,0)),
}
route=[(-5.116,1.879),(5.043,1.879)]
