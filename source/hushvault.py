"""Hushvault. Crypt corridor on a 2.8 m span with a keyed passage."""
from math import cos,sin,pi
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
category="structure"
theme=["medieval","dungeon"]
title="Hushvault   /   Memorial passage"
palette.extend("222032 3c374a 544d63 746782 91849a c3b5ad f7e3be 22576a 42b8bf b2f1dd 8e5940 dba359".split())
sides=(-1,1)


def floor():
    box(0,0,.055,2.8,2.4,.11,16)
    for i in range(5):
        for j in range(4):
            box(.56*(i-2),.6*(j-1.5),.143,.553,.594,.074,18+(i*3+j)%2)


def sill():
    box(0,0,.064,2.8,.52,.128,16)
    box(0,0,.149,2.8,.507,.062,17)
    for s in sides:
        box(0,.212*s,.179,1.911,.041,.011,27)
    for i in range(7):
        x=(i-3)*.264
        for s in sides:
            rod((x-.091*s,0,.181),(x,.122,.181),.017,24)
            rod((x+.091*s,0,.181),(x,-.122,.181),.017,24)


def arch():
    for s in sides:
        x=s*1.19
        box(x,0,1.025,.328,.52,2.05,17)
        for j in range(7):
            box(x,0,.142+j*.281,.37,.398,.269,18+j%2)
        for z in (.123,1.994):
            box(x,0,z,.419,.489,.246,20)
        box(x,-.211,1.212,.107,.128,.661,23)
        box(x,-.282,1.21,.041,.021,.402,25)
    for j in range(11):
        def joint(t):
            a=pi*t/11
            d=.249 if j==5 else .204
            return [(r*cos(a),y,2.047+r*sin(a)) for r,y in
                    [(1,-d),(1.395,-d),(1.395,d),(1,d)]]
        loft([joint(j+.012),joint(j+.988)],27 if j==5 else 19+j%2)


def niche():
    box(0,.147,1.298,2.4,.126,2.596,16)
    for j in range(4):
        box(0,0,.098+.798*j,2.4,.423,.196,19)
    for s in sides:
        box(1.094*s,0,1.289,.212,.4,2.578,18)
    for j in range(3):
        z=.219+.798*j
        box(0,-.032,z+.103,1.709,.243,.253,17)
        box(0,-.024,z+.24,1.817,.301,.081,20)
        box(0,-.167,z+.108,.379,.038,.131,26)
        box(0,-.19,z+.117,.221,.017,.035,27)


def panel():
    box(0,.101,.621,2.4,.204,1.242,17)
    for j in range(3):
        box(0,0,.073+.551*j,2.4,.41,.146,19)
    for s in sides:
        box(1.131*s,0,.62,.138,.37,1.24,18)
    for j in range(2):
        for k in range(5):
            x=(k-2)*.416
            z=.193+.551*j
            box(x,-.074,z+.045,.164,.17,.156,21)
            pot(x,-.076,z+.105,[(0,.124),(.128,.162),(.231,.095)],22,8)
            for s in sides:
                box(x+.063*s,-.21,z+.149,.063,.043,.063,16)


def cap():
    box(0,-.049,.161,2.8,.318,.322,18)
    for s in sides:
        box(1.19*s,-.136,1.298,.402,.144,2.596,18)
    box(0,.033,1.315,2.8,.321,2.63,17)
    for i in range(4):
        for j in range(6):
            box(.7*(i-1.5),-.143,.21+j*.42,.686,.129,.409,18+(i+j)%2)
    box(0,0,2.569,2.8,.47,.156,20)
    box(0,-.23,1.377,.761,.139,2.139,16)
    for s in sides:
        for t in sides:
            rod((0,-.316,1.377+.734*s),(.294*t,-.316,1.377),.045,27,5)
    box(0,-.314,1.377,.064,.07,.762,24)
    box(0,-.334,1.377,.283,.065,.083,25)


items={
    floor:("Paving bay","stone flagstones",(2.8,.18,2.4),[(0,s*1.46,0,0) for s in sides]),
    sill:("Rune sill","glowing threshold",(2.8,.18,.52),(0,0,0,0)),
    arch:("Ribbed arch","stone doorway",None,(0,0,.18,0)),
    niche:("Burial niches","recessed coffers",(2.4,2.59,.42),(-1.19,1.46,.18,90)),
    panel:("Ossuary panel","bone shelf",(2.4,1.24,.41),(-1.19,-1.46,.18,90)),
    cap:("Blind end","rune seal",(2.8,2.631,.42),(0,2.868,0,0)),
}
proxies={"arch":[proxy(1.19*s,1.04,0,.42,2.08,.489) for s in sides]+
                [proxy(0,2.769,0,2.8,1.378,.427)]}
route_height=1.11
route=[(0,2.31),(0,-2.045)]
