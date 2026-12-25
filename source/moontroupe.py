"""Moontroupe. Traveling theater."""
title="Moontroupe   /   Night play"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
palette.extend("312138 58405c 713f39 99533a ca7845 e8a646 ffe18b 841f47 cd3b58 f38771 394378 38768c".split())


def star(x,y,z,r):
    for t in range(5):
        a=t*2*pi/5
        rod((x,y,z),(x+r*sin(a),y,z+r*cos(a)),r*.271,22,5)


def stage():
    box(0,0,.808,4.616,2.237,.332,18)
    for i in range(9):
        box(0,(i-4)*.267,1.004,4.8,.261,.088,19+i%2)
    for s in [-1,1]:
        box(0,1.153*s,.874,4.792,.122,.248,20)
        for t in [-1,1]:
            x,y=1.594*s,1.129*t
            z=.416*cos(pi/12)
            rod((x,y-.117,z),(x,y+.117,z),.416,17,12)
            rod((x,y-.13,z),(x,y+.13,z),.334,19,12)
            rod((x,y-.153,z),(x,y+.153,z),.132,21,8)
            for j in range(6):
                a=j*pi/3
                rod((x,y+.126*t,z),(x+.343*cos(a),y+.126*t,z+.343*sin(a)),.041,18)
    for i in range(7):
        y=-1.343-.249*i
        box(0,y,.07485*(7-i),1.152,.249,.1497*(7-i),19+i%2)


def arch():
    for s in [-1,1]:
        box(2.142*s,0,1.562,.174,.246,3.124,18)
        box(2.142*s,0,.092,.381,.674,.184,19)
        for i in range(6):
            x=(2.061-i*.149)*s
            rod((x,-.147,3.059),((1.956-.031*i)*s,-.128,1.096),.137,23+i%2,7)
            rod(((1.956-.031*i)*s,-.128,1.096),(x,-.197,.158),.131,23+i%2,7)
        box(1.897*s,-.199,1.096,.387,.301,.152,21)
    box(0,0,3.141,4.706,.317,.198,20)
    for i in range(7):
        x=(i-3)*.601
        rod((x,-.167,3.017),(x,-.287,3.017),.371,23,10)
        star(x,-.326,3.006,.167)


def moon():
    for s in [-1,1]:
        box(s*.689,0,.056,.149,.659,.112,18)
    box(0,0,1.186,1.824,.138,2.312,26)
    rod((0,-.071,1.377),(0,-.109,1.377),.659,22,16)
    rod((.267,-.104,1.583),(.267,-.13,1.583),.564,26,16)
    for x,z in [(-.647,2.031),(-.577,.528),(.581,.875),(.462,1.649)]:
        rod((x,-.055,z),(x,-.153,z),.033,22,6)
        star(x,-.153,z,.153)


def clouds():
    for s in [-1,1]:
        box(s*.996,0,1.323,.092,.117,2.646,18)
        box(s*.996,0,.073,.152,.78,.146,17)
    box(0,0,2.631,2.417,.147,.099,19)
    for i in range(3):
        x=(i-1)*.606
        z=1.552-.419*(i%2)
        rod((x,0,z),(x,0,2.664),.019,22)
        for j in range(3):
            rod((x+(j-1)*.178,-.066-.022*j,z+.094*(j%2)),(x+(j-1)*.178,.068+.022*j,z+.094*(j%2)),.213,8 if j==1 else 7,9)


def thunder():
    for s in [-1,1]:
        box(.736*s,0,.962,.099,.101,1.924,18)
        box(.736*s,0,.067,.216,.628,.134,17)
        rod((.422*s,0,1.928),(.422*s,0,1.574),.034,21)
    box(0,0,1.926,1.627,.136,.136,19)
    for j in range(9):
        x=(j-4)*.129
        box(x,.028*cos(j*2.071),.972,.131,.054,1.331,6+j%2)
    star(0,-.106,1,.316)


def footlights():
    box(0,0,.082,2.161,.401,.164,17)
    for i in range(5):
        x=(i-2)*.424
        pot(x,0,.164,[(0,.128),(.233,.077)],22,8)
        rod((x,0,.214),(x,.109,.391),.177,21,8)
        box(x,.149,.321,.316,.079,.315,18)


items={
    stage:("Wagon boards","stage stair",None,(0,.836,0,0)),
    arch:("Velvet gateway","scalloped curtains",None,(0,.619,1.048,0)),
    moon:("Crescent scene","painted flat",(1.793,2.296,.196),(-1.391,1.611,1.048,0)),
    clouds:("Hanging clouds","scenery rig",(2.094,2.646,.153),(1.035,1.574,1.048,0)),
    thunder:("Thunder sheet","sound effect",(1.509,1.96,.188),(3.617,-.217,0,0)),
    footlights:("Footlight row","stage lighting",None,(-1.291,-.112,1.048,0)),
}
proxies={"stage":[proxy(0,.524,0,4.8,1.048,2.404)]+[proxy(0,.07485*(7-i),1.343+.249*i,1.152,.1497*(7-i),.249) for i in range(7)],
         "arch":[proxy(1.773*s,1.522,0,.858,3.044,.483) for s in [-1,1]]+[proxy(0,3.008,0,2.733,.667,.466)]}
route_height=1.979
route=[(0,2.639),(0,-1.023)]
