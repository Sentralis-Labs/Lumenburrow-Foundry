"""Dragon Fruit Orchard. Night flowering climbing cacti."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("2d233e 60364b 965047 cf7746 f4b662 f8e5a3 96255c d62d64 ff7089 fff2d4 16473d 217052 429452 98c545 417c89 80d7c9".split())
theme=["orchard","tropical","farm"]
title="Dragon Fruit Orchard"
category="structure"
categories={"cutting":"vegetation","bloom":"vegetation","nursery":"furniture"}


def stalk(a,b,c=27,r=.069):
    rod(a,b,r,c,3)


def fruit(x,y,z):
    pot(x,y,z-.121,[(0,.041),(.113,.127),(.257,.071)],23,6)
    for i in range(3):
        a=2*pi*i/3
        stalk((x+.076*cos(a),y+.076*sin(a),z),(x+.143*cos(a),y+.143*sin(a),z+.103),29,.035)


def standard():
    box(0,0,.852,.188,.188,1.704,18)
    for z in (.502,1.197):
        box(0,0,z,.437,.327,.066,20)
    for i in range(6):
        a=i*pi/3
        def p(r,z):
            return (r*cos(a),r*sin(a),z)
        stalk(p(.144,.021),p(.127,1.722),26+i%2,.101)
        stalk(p(.127,1.681),p(.644,1.911),28,.118)
        stalk(p(.622,1.901),p(.795,1.126+.141*(i%3)),27,.109)
        if i%2: fruit(*p(.803,1.207+.141*(i%3)))


def twin():
    box(0,0,1.403,2.342,.142,.149,19)
    for s in (-1,1):
        box(.743*s,0,.757,.146,.162,1.514,18)
        rod((.731*s,0,.901),(.244*s,0,1.363),.047,17)
        stalk((.746*s,-.104,.026),(.739*s,-.154,1.417),27,.085)
        for t in (-1,1):
            x=.743*s+t*.387
            stalk((.739*s,-.154,1.399),(x,-.209,1.672),28,.105)
            stalk((x,-.209,1.658),(x,-.323,.892+.073*t),26,.099)
            fruit(x,-.392,1.038+.073*t)


def cutting():
    pot(0,0,0,[(0,.261),(.091,.173)],17,7)
    stalk((0,0,.05),(.144,.039,.602),28,.126)
    stalk((.141,.038,.576),(-.063,.02,1.037),27,.091)
    stalk((.079,.029,.383),(-.268,-.062,.678),27,.097)
    for i in range(4):
        x=-.032+i*.055
        rod((.137,-.013,.568),(x,-.139,.477),.014,20)
        rod((x,-.139,.477),(x+.018,-.154,.306+i*.031),.011,19)


def hoop():
    for s in (-1,1):
        box(.674*s,0,.71,.113,.142,1.42,19)
        box(.674*s,0,.085,.223,.591,.17,17)
    def p(i):
        a=i*pi/8
        return (.687*cos(a),0,1.308+.683*sin(a))
    for i in range(16):
        rod(p(i),p(i+1),.043,18,6)
    for z in (.918,1.223,1.522):
        box(0,0,z,1.343,.056,.044,20)


def nursery():
    pot(0,0,0,[(0,.29),(.087,.318),(.424,.411)],18,8)
    pot(0,0,.395,[(0,.446),(.103,.451)],19,8)
    pot(0,0,.492,[(0,.375),(.03,.366)],17,8)
    box(0,0,.92,.062,.076,1.141,20)
    for s in (-1,1):
        stalk((s*.175,0,.491),(s*.053,0,1.142),27,.092)
        stalk((s*.053,0,1.119),(s*.323,-.122,1.352),28,.091)
    box(0,0,.982,.311,.197,.058,23)


def bloom():
    pot(0,0,0,[(0,.139),(.077,.181),(.346,.112)],27,6)
    for i in range(12):
        a=i*pi/6
        stalk((0,0,.276),(.368*cos(a),.368*sin(a),.524+i%2*.086),25 if i%2 else 21,.102)
        if i%2:
            stalk((0,0,.215),(.461*cos(a),.461*sin(a),.346),28,.058)
    pot(0,0,.333,[(0,.068),(.176,.113),(.236,.052)],20,8)


items={
    standard:("Fruit crown","draping stems",(.376,1.729,.376),(-3.631,1.708,0,0)),
    twin:("Twin arms","braced posts",(2.342,1.593,.621),(-.38,1.656,0,0)),
    cutting:("Rooting stem","aerial roots",(.503,.941,.427),(2.192,1.472,0,0)),
    hoop:("Hoop trellis","three ties",(1.582,1.981,.591),(-3.123,-1.613,0,0)),
    nursery:("Nursery tub","staked pair",(.861,1.491,.861),(-.757,-1.712,0,0)),
    bloom:("Night flower","open corolla",(.73,.551,.73),(1.934,-1.405,0,0)),
}
route=[(-4.937,0),(3.435,0)]
