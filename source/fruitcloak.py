"""Static covers for orchard rows and wildlife deterrent props."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["orchard","farm","harvest"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("412932 6e3928 955739 c68542 dfbb73 fbedc4 184439 477745 e5a548 4a4b51 85a75d bc4230".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)

title = "Orchard Wind and Wildlife Covers"


def cloche():
    pot(0,0,0,[(0,.72),(.117,.718)],H,10)
    pot(0,0,.087,[(0,.193),(.418,.093)],O,6)
    for i in range(5):
        x,y=.35*cos(i*1.257),.35*sin(i*1.257)
        rod((0,0,.264),(x,y,.594+.237*sin(i)),.076,F)
        pot(x,y,.519+.237*sin(i),[(0,.132),(.29,.046)],B,5)
    for i in range(12):
        x,y=.671*cos(i*pi/6),.671*sin(i*pi/6)
        rod((x,y,.071),(x,y,.962),.023,I)
        rod((x,y,.96),(0,0,1.537),.027,I)
    for z,r in [(.32,.67),(.944,.671),(1.192,.397)]:
        for i in range(12):
            rod((r*cos(i*pi/6),r*sin(i*pi/6),z),(r*cos((i+1)*pi/6),r*sin((i+1)*pi/6),z),.025,W)
    pot(0,0,1.48,[(0,.109),(.159,.091)],G,6)


def tent():
    box(0,0,.091,2.104,1.523,.182,O)
    for s in sides:
        for t in sides:
            rod((s*.967,t*.726,.156),(s*.967,0,1.919),.079,H,6)
        rod((s*.978,0,.096),(s*.978,0,1.913),.051,T)
    rod((-1.103,0,1.92),(1.104,0,1.92),.091,S,8)
    for i in range(8):
        z=.274+i*.221
        y=.726*(1.919-z)/1.763
        for s in sides:
            rod((-.976,y*s,z),(.977,y*s,z),.027,W)
    for i in range(7):
        x=(i-3)*.271
        for t in sides:
            rod((x,t*.726,.154),(x,0,1.917),.028,F)
    for i in range(4):
        pot((i-1.5)*.444,0,.161,[(0,.178),(.461,.207),(.916-.34*sin(i*2),.064)],B,6)


def bags():
    pot(0,0,0,[(0,.367),(.391,.153)],O,8)
    pot(0,0,.371,[(0,.153),(1.615,.082)],O,8)
    for i in range(5):
        x=(i-2)*.48
        z=1.821+.214*sin(i*1.59)
        rod((0,0,1.354),(x,.113,z),.054,H)
        rod((x,.105,z),(x,-.182,z-.437),.032,F)
        pot(x,-.141,z-.768,[(0,.171),(.309,.198),(.419,.065)],P if i%2 else W,6)
        pot(x,-.141,z-.414,[(0,.089),(.123,.114)],F,6)
        stud(x,-.299,z-.609,.046)


def skirt():
    pot(0,0,0,[(0,.238),(1.675,.133)],H,8)
    pot(0,0,.421,[(0,.872),(.654,.182)],F,12)
    for i in range(12):
        a=i*pi/6
        x,y=.846*cos(a),.846*sin(a)
        rod((x,y,.437),(.198*x,.198*y,1.077),.043,W)
    pot(0,0,1.051,[(0,.219),(.154,.203)],G,8)
    pot(0,0,1.551,[(0,.312),(.416,.783),(.834,.332)],B,7)
    for i in range(5):
        a=i*1.257
        pot(.596*cos(a),.596*sin(a),1.791,[(0,.147),(.254,.176)],C,6)


def screen():
    for x,y in [(-1.19,.32),(0,-.329),(1.19,.32)]:
        box(x,y,.087,.221,.684,.174,O)
        box(x,y,.97,.132,.136,1.86,H)
        box(x,y,1.837,.156,.163,.124,G)
    for s in sides:
        for j in range(8):
            z=.238+.192*j
            rod((0,-.331,z),(1.196*s,.329,z),.128,P if j%2 else F)
        rod((0,-.334,1.741),(1.197*s,.331,1.741),.081,S)
        stud(1.19*s,.274,1.692)


def shelter():
    # Half cylinder of reeds cradling a potted whip.
    pot(0,0,0,[(0,.717),(.162,.717)],O,10)
    pot(0,0,.143,[(0,.269),(.479,.364)],C,8)
    pot(0,0,.579,[(0,.086),(1.163,.048)],H,6)
    for s in sides:
        rod((0,0,1.216),(s*.422,0,1.577),.079,F)
    for i in range(14):
        a=i*pi/13
        x,y=.632*cos(a),.632*sin(a)
        rod((x,y,.097),(x,y,1.79+.251*sin(a)),.089,T if i%2 else P,6)
        if i:
            for z in (.415,1.496):
                rod((x,y,z),(.632*cos(a-pi/13),.632*sin(a-pi/13),z),.095,S)


def mirrors():
    pot(0,0,0,[(0,.411),(.214,.342)],S,8)
    pot(0,0,.168,[(0,.092),(1.954,.071)],H,8)
    for i in range(3):
        a=i*2*pi/3
        x,y=.826*cos(a),.826*sin(a)
        rod((0,0,1.797),(x,y,1.797),.053,T)
        rod((x,y,1.804),(x,y,1.129),.031,W)
        rod((x,y+.056,1.186),(x,y-.061,1.186),.279,I,8)
        rod((x,y-.051,1.186),(x,y-.083,1.186),.212,W,8)
        stud(x,y-.081,1.186,.074)
    pot(0,0,1.691,[(0,.161),(.324,.144)],G,8)


def kite():
    box(0,0,.091,1.017,.929,.182,O)
    rod((0,0,.114),(0,.261,2.694),.071,H,6)
    rod((-.827,.211,2.19),(.827,.211,2.19),.043,P)
    for s in sides:
        rod((0,.239,2.707),(s*.764,.212,2.19),.063,T)
        rod((s*.764,.213,2.194),(0,.176,1.383),.048,F)
        rod((s*.76,.209,2.196),(s*.623,.031,1.601),.069,C)
    loft([[(x,y,z) for x,z in [(0,1.384),(.779,2.192),(0,2.749),(-.779,2.192)]]
          for y in (.202,.144)],S)
    for s in sides:
        rod((s*.259,.161,2.143),(s*.259,.091,2.143),.146,W,8)
        rod((s*.263,.102,2.132),(s*.263,.053,2.132),.082,D,6)


items = {
    cloche: ("Wire seedling cloche","sapling cage",(1.341,1.309,1.327),(-4.5,1.967,0,0)),
    tent: ("Bird net tent","berry screen",(2.041,1.591,1.328),(-1.5,1.967,0,0)),
    bags: ("Bagged fruit branch","sleeves",(.596,1.906,.519),(1.5,1.967,0,0)),
    skirt: ("Browsing skirt","shield",(1.437,1.794,1.411),(4.5,1.967,0,0)),
    screen: ("Hinged wind panels","screens",(2.444,1.822,.985),(-4.5,-1.967,0,0)),
    shelter: ("Reed half shelter","windbreak",(1.403,1.871,1.264),(-1.5,-1.967,0,0)),
    mirrors: ("Orchard mirror spinner","reflector",(.833,1.922,.824),(1.5,-1.967,0,0)),
    kite: ("Watchful kite","pennants",(1.163,2.409,.728),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
