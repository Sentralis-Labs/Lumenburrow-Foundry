"""Rushwing. Reed ferry and outfitting slip."""
title="Rushwing   /   Delta landing"
from source.mesh import loft,rod,box,pot,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("432836 75402f a96032 ce8948 edb958 f5d996 fdf2c1 184c54 28827a 69c29c 783535 b74932 517341 8faf4c".split())
theme=["ancient","river"]
category="structure"
deck=.468


def skiff():
    # Bundles narrow and lift as they sweep towards each end.
    for j in range(-3,4):
        rings=[]
        for x,r,z in [(-2.99,.089,1.224),(-2.839,.161,.758),(-2.137,.719,.299),(-1.338,.967,.148),(0,1,.143),(1.415,.954,.158),(2.188,.693,.369),(2.704,.279,.864),(2.812,.154,1.571)]:
            rings.append([(x,j*.223*r+.127*r*cos(a*pi/3),z+.142*r*sin(a*pi/3)+.021*j*j*r) for a in range(6)])
        loft(rings,19+(j%3))
    for s in [-1,1]:
        for x in [-1.348,0,1.348]:
            rod((x,.704*s,.426),(x,.484*s,.072),.045,17)
        rod((-1.721,.643*s,.38),(1.607,.643*s,.38),.093,18,6)
    pot(-2.946,0,1.034,[(0,.122),(.11,.106)],27,7)
    pot(2.784,0,1.372,[(0,.173),(.127,.154)],23,8)
    for i in range(11):
        box(.306*(i-5),0,deck-.06,.292,1.231,.12,18+i%2)
    box(0,0,.224,2.808,1.067,.365,19)
    box(0,0,.1,2.112,.579,.2,17)


def sail():
    pot(0,0,0,[(0,.177),(.134,.17),(.251,.092)],17,8)
    rod((0,0,.143),(0,0,3.834),.067,18,7)
    for z,w in [(.804,.856),(3.417,1.357)]:
        rod((0,-w,z),(0,w,z),.061,17,6)
    for j in range(9):
        def edge(i):
            t=i/9
            x=-.251*sin(t*pi)
            w=.797+.471*t
            return [(x+a,b*w,.801+2.617*t) for a,b in [(-.026,-1),(.026,-1),(.026,1),(-.026,1)]]
        loft([edge(j),edge(j+1)],27 if j in [1,7] else 21+j%2)
    for s in [-1,1]:
        rod((0,s*1.249,3.423),(0,0,3.778),.021,17)
        rod((0,s*.783,.811),(0,0,.119),.023,18)
    rod((-.032,0,3.799),(.032,0,3.799),.154,20,9)

def slip():
    for i in range(10):
        box((i-4.5)*.39,0,deck-.063,.376,1.78,.126,18+i%2)
    for s in [-1,1]:
        box(0,.703*s,.286,3.823,.161,.207,17)
        for t in [-1,1]:
            x=s*1.817
            y=t*.771
            pot(x,y,0,[(0,.091),(.867,.108)],17,7)
            pot(x,y,.632,[(0,.133),(.142,.134)],21,8)
            pot(x,y,.846,[(0,.115),(.056,.109)],24,7)


def jig():
    for x in [-.747,.747]:
        box(x,0,.071,.186,1.372,.142,17)
        for s in [-1,1]:
            rod((x,0,.159),(x,.597*s,.929),.101,18)
            rod((x,.587*s,.799),(x,.587*s,1.157),.083,19)
    for i in range(5):
        y=(i-2)*.161
        z=.368+.147*abs(i-2)
        rod((-1.229,y,z),(1.273,y,z),.119,19+i%3,6)
        for s in [-1,1]:
            rod((1.259*s,y,z),(1.219*s,y,z),.067,28,5)


def spool():
    for s in [-1,1]:
        box(.342*s,0,.067,.143,.824,.134,17)
        box(.342*s,0,.397,.134,.148,.679,18)
        rod((.217*s,0,.526),(.273*s,0,.526),.394,17,10)
    rod((-.457,0,.526),(.529,0,.526),.062,19,7)
    for i in range(7):
        x=-.216+i*.062
        rod((x,0,.526),(x+.061,0,.526),.302+.011*(i%2),20+i%2,9)
    box(.5,0,.659,.069,.074,.316,23)
    rod((.483,0,.811),(.719,0,.811),.062,19,7)


def paddle():
    rod((0,0,.387),(0,0,2.209),.042,18,7)
    rod((-.16,0,2.179),(.16,0,2.179),.055,23,7)
    loft([[(x*w,y*.041,z) for x,y in [(-1,0),(0,-1),(1,0),(0,1)]] for z,w in [(0,.049),(.15,.212),(.497,.133),(.811,.044)]],19)
    for s in [-1,1]:
        for t in [-1,1]:
            rod((0,.042*s,.238),(.136*t,.014*s,.334),.023,23)
    pot(0,0,1.614,[(0,.054),(.217,.054)],27,6)


items={
    skiff:("Delta reed skiff","river boat",None,(0,0,0,0)),
    sail:("Woven square sail","mast cloth",None,(-.679,0,deck,-43)),
    slip:("Ferry landing","tie pier",None,(0,-1.691,0,0)),
    jig:("Bundle cradle","reed binding",(1.812,.74,.853),(3.648,-2.298,0,9)),
    spool:("Lashing reel","twine crank",(.773,.739,.656),(-3.042,-1.913,0,0)),
    paddle:("Chevron paddle","steering blade",None,(1.433,-1.813,deck,0)),
}
proxies={
    "skiff":[proxy(0,.234,0,3.38,deck,1.602)],
    "slip":[proxy(0,.234,0,3.902,deck,1.78)]+[proxy(s*1.817,.69,t*.771,.218,.417,.218) for s in [-1,1] for t in [-1,1]],
}
route_height=deck+.913
route=[(.552,2.419),(.552,-.389)]
