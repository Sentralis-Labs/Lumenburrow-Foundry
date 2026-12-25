"""Natural History Gallery. Four metre visitor bays."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("1d283a 334558 516070 82716b b79878 d9b587 f1d9a9 fff2cb 603a36 93583f b97a46 e1ae55 173e47 246668 649d84 ab4b41".split())
theme=["museum","fossils","history"]
title="Natural History Gallery"
category="structure"


def pilaster(x):
    box(x,0,1.776,.446,.471,3.552,20)
    for z in (.187,3.367):
        box(x,0,z,.642,.622,.374,19)
        box(x,0,z+.158,.699,.654,.073,21)
    for i in (-1,0,1):
        rod((x+.132*i,-.24,.321),(x+.132*i,-.24,3.336),.067,22,6)


def portal():
    for s in (-1,1):
        pilaster(1.586*s)
        rod((1.391*s,0,2.404),(.703*s,0,3.378),.217,19,8)
    box(0,0,3.582,4,.614,.366,18)
    box(0,0,3.212,3.184,.517,.406,28)
    for i in range(6):
        x=(i-2.5)*.283
        rod((x,-.238,3.213),(x,-.29,3.213),.102,27,6)


def alcove():
    for s in (-1,1):
        pilaster(1.586*s)
    box(0,0,3.582,4,.614,.366,18)
    box(0,.101,1.783,3.871,.185,3.566,28)
    box(0,0,.317,3.269,.634,.634,19)
    box(0,-.273,.628,2.809,.992,.112,21)
    for i in range(7):
        a=i*pi/7
        rod((0,.017,2.407),(1.016*cos(a),-.017,2.407+.712*sin(a)),.041,30)
    rod((0,.021,2.407),(0,-.169,2.407),.293,27,10)


def counter():
    for x in (-.817,0,.817):
        box(x,0,.511,.796,.673,1.022,24)
        box(x,-.342,.523,.694,.044,.813,29)
        rod((x,-.345,.537),(x,-.405,.537),.163,27,8)
    box(0,0,.099,2.51,.777,.198,16)
    box(0,0,1.041,2.647,.893,.135,20)
    box(.83,.051,1.261,.531,.214,.372,16)
    box(.83,-.074,1.271,.441,.054,.239,30)
    for i in range(3):
        box(-.972+i*.342,-.021,1.152,.271,.409,.108,21+i)


def barrier():
    for s in (-1,1):
        pot(1.337*s,0,0,[(0,.254),(.101,.237),(.199,.069),(.982,.049)],16,10)
        pot(1.337*s,0,.948,[(0,.052),(.098,.117),(.187,.046)],27,8)
    for i in range(12):
        a=(i-6)*.223
        b=a+.223
        rod((a,0,.67+.191*a*a),(b,0,.67+.191*b*b),.048,31,6)


def panel():
    box(0,0,.063,1.736,.771,.126,17)
    for s in (-1,1):
        box(.621*s,0,.98,.078,.122,1.899,26)
    box(0,0,1.372,1.619,.172,1.404,16)
    box(0,-.091,1.372,1.513,.043,1.294,22)
    for j in range(6):
        y=1.834-j*.177
        rod((-.52,-.105,y),(-.52,-.138,y),.069,29+j%2,8)
        box(.104,-.122,y,.763+.077*(j%3),.037,.053,17)


def seat():
    for x in (-.948,.948):
        pot(x,0,0,[(0,.269),(.109,.266),(.354,.153),(.439,.247)],18,8)
    box(0,0,.442,2.681,.637,.117,24)
    for j in range(3):
        box(.876*(j-1),0,.558,.832,.639,.151,29)
        box(.876*(j-1),-.317,.542,.841,.043,.043,27)


items={
    portal:("Gallery entry","braced opening",None,(0,0,0,0)),
    alcove:("Display recess","sunburst back",(4,3.764,.742),(4,0,0,0)),
    counter:("Admission counter","ticket trays",(2.646,1.106,.886),(-3.449,-2.125,0,0)),
    barrier:("Velvet cord","brass finials",(3.117,1.061,.321),(3.832,-2.24,0,0)),
    panel:("Epoch panel","time markers",(1.661,2.088,.455),(-3.733,2.692,0,0)),
    seat:("Gallery rest bench","teal pads",(2.655,.632,.63),(3.781,2.598,0,0)),
}
proxies={"portal":[proxy(s*1.588,1.88,0,.695,3.76,.653) for s in (-1,1)]+[proxy(0,3.252,0,2.521,1.027,.559)]}
route=[(0,-4.38),(0,4.185)]
