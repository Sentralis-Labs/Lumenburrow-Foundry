"""Cinnapool. Courtyard carp."""
title="Cinnapool   /   Koi island"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("31263b 663039 992f34 d94a31 fe9136 ffdf8e fff4cf 284451 327079 5db8a5 4e7e47 94b947".split())
category="structure"


def pool():
    pot(0,0,0,[(0,3.314),(.378,3.423),(.536,3.401),(.537,3.108),(.179,3.058)],23,32)
    pot(0,0,.128,[(0,3.102),(.42,3.102)],24,32)
    for i in range(24):
        a=i*pi/12
        pot(3.264*cos(a),3.264*sin(a),.483,[(0,.371),(.14,.361),(.179,.31)],6+i%2,7)
    for i in range(10):
        a=2.399*i
        box(2.736*cos(a),2.736*sin(a),.551,.298,.058,.015,25)


def fish():
    for x,y,r,a in [(-.529,-.081,.758,.37),(.41,.319,.861,-.244),(.168,-.271,.61,.012)]:
        def pt(t,u,v):
            return (x+r*(t*cos(a)-u*sin(a)),y+r*(u*cos(a)+t*sin(a)),r*v)
        loft([[pt(t,w*cos(j*pi/4),.131+h*sin(j*pi/4)) for j in range(8)] for t,w,h in [(-.501,.078,.044),(-.347,.139,.113),(-.108,.146,.131),(.246,.083,.081),(.426,.043,.047)]],22)
        for t,h,w,c in [(-.334,.232,.096,19),(-.091,.246,.066,16),(.156,.214,.081,20)]:
            rod(pt(t,0,h-.041),pt(t,0,h+.019),r*w,c,7)
        for s in [-1,1]:
            rod(pt(-.386,s*.079,.178),pt(-.397,s*.114,.195),r*.028,16,6)
            rod(pt(.406,0,.122),pt(.641,s*.116,.134),r*.069,19,5)
            rod(pt(-.173,s*.107,.133),pt(-.046,s*.229,.119),r*.048,21)


def island():
    pot(0,0,0,[(0,1.066),(.342,.917),(.421,.728)],26,9)
    for i,(x,y,h) in enumerate([(-.367,.091,.832),(.066,.248,1.389),(.412,-.162,.655)]):
        loft([[(x+.071*z+r*cos(j*pi/3),y+r*sin(j*pi/3),.338+z) for j in range(6)] for z,r in [(0,.386),(h*.714,.244),(h,.157)]],6+i%2)
    for j in range(8):
        a=j*.785
        pot(.762*cos(a),.762*sin(a),.241,[(0,.231),(.21,.167),(.261,.077)],26+j%2,7)


def irises():
    pot(0,0,0,[(0,.589),(.106,.541)],26,9)
    for i in range(6):
        x,y=.37*cos(1.047*i),.37*sin(1.047*i)
        h=.706+.212*sin(i*4)
        rod((x,y,.079),(x,y,h),.031,26,5)
        for s in [-1,1]:
            rod((x,y,.083),(x+.162*s,y+.062,h*.821),.071,27)
        for j in range(5):
            a=j*1.257
            rod((x,y,h),(x+.159*cos(a),y+.159*sin(a),h+.082),.077,22 if i%2 else 21,5)
        pot(x,y,h,[(0,.063),(.134,.044)],20,6)

def pads():
    for j in range(3):
        x=(j-1)*.773
        y=.104*cos(j*3)
        pot(x,y,0,[(0,.221),(.361,.172),(.424,.386),(.512,.371)],6,9)
        pot(x,y,.491,[(0,.386),(.067,.364)],7,9)


def deck():
    for s in [-1,1]:
        for t in [-1,1]:
            pot(.774*s,.506*t,0,[(0,.128),(.924,.114),(.988,.069)],17,8)
            pot(.774*s,.506*t,.813,[(0,.126),(.062,.126)],21,8)
        box(0,.506*s,.486,1.729,.184,.165,17)
    for j in range(9):
        box((j-4)*.17,0,.612,.162,1.434,.111,18+j%2)
    pot(.403,.071,.661,[(0,.192),(.146,.231),(.157,.184),(.08,.144)],21,10)
    pot(.403,.071,.739,[(0,.142),(.046,.148),(.074,.038)],20,10)


items={
    pool:("Moon pond","ornamental water",None,(0,0,0,0)),
    fish:("Vermilion shoal","koi fish",None,(.27,-1.292,.522,0)),
    island:("Three peaks","rock island",(1.362,1.225,1.138),(-.623,.797,.497,0)),
    irises:("Iris rosette","aquatic bloom",None,(-2.21,-.817,.492,0)),
    pads:("River stones","stepping disks",None,(1.896,.792,.063,90)),
    deck:("Pellet deck","feeding platform",None,(.021,-2.984,0,0)),
}
categories={"fish":"animal"}
proxies={"pads":[proxy((j-1)*.773,.279,-.104*cos(j*3),.562,.558,.562) for j in range(3)],"deck":[proxy(0,.33375,0,1.671,.6675,1.387)]}
route_height=1.593
route=[(0,4.321),(0,2.487)]
