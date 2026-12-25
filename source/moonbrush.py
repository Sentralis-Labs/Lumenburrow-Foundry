"""Night Pollination Equipment. Hand tools for the tropical orchard."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("2d233e 60364b 965047 cf7746 f4b662 f8e5a3 96255c d62d64 ff7089 fff2d4 16473d 217052 429452 98c545 417c89 80d7c9".split())
theme=["orchard","tropical","farm"]
title="Night Pollination Equipment"
category="furniture"


def legs(x,y,h):
    for s in (-1,1):
        for t in (-1,1):
            box(s*x,t*y,h/2,.059,.061,h,17)


def trolley():
    for s in (-1,1):
        for t in (-1,1):
            rod((.329*s,.307*t,.125),(.441*s,.307*t,.125),.125/cos(pi/8),16,8)
            box(.334*s,.307*t,.194,.066,.069,.212,18)
    box(0,0,.331,.779,.765,.116,30)
    box(0,.107,.529,.434,.346,.301,17)
    box(0,-.081,.532,.29,.041,.134,20)
    box(0,.267,1.274,.087,.086,1.901,16)
    box(0,.144,2.164,.917,.349,.137,30)
    for s in (-1,1):
        rod((.228*s,-.161,2.119),(.228*s,.085,2.176),.169,17,8)
        rod((.228*s,-.186,2.113),(.228*s,-.137,2.124),.144,21,8)


def tray():
    box(0,0,.039,.893,.561,.078,18)
    for s in (-1,1):
        box(.425*s,0,.111,.043,.559,.141,19)
        box(0,.259*s,.111,.841,.038,.134,19)
    for i in range(3):
        for j in (-1,1):
            x,y=(i-1)*.264,.116*j
            pot(x,y,.076,[(0,.071),(.107,.068)],30,8)
            pot(x,y,.172,[(0,.078),(.028,.079)],20 if j<0 else 23,8)


def cabinet():
    legs(.514,.211,.247)
    box(0,0,.767,1.108,.516,1.167,17)
    box(0,0,1.372,1.182,.578,.075,19)
    for i in range(3):
        for j in range(3):
            x,z=(i-1)*.346,.404+j*.367
            box(x,-.263,z,.324,.074,.312,18 if j%2 else 30)
            box(x,-.311,z+.052,.203,.032,.083,21)
            box(x,-.317,z-.064,.066,.047,.051,20)


def stand():
    box(0,0,.052,.707,.318,.104,17)
    for s in (-1,1):
        box(.317*s,0,.229,.056,.226,.44,19)
    box(0,0,.394,.65,.174,.05,18)
    for i in range(5):
        x=(i-2)*.117
        h=.529+i%3*.058
        rod((x,0,.077),(x,0,h),.023,23+i%2,5)
        pot(x,0,h-.041,[(0,.032),(.078,.036)],30,5)
        pot(x,0,h+.029,[(0,.034),(.077,.054),(.106,.033)],21,5)


def platform():
    legs(.588,.281,.615)
    box(0,0,.612,1.327,.712,.092,19)
    for x in (-.593,.593):
        box(x,.276,1.036,.067,.071,.926,17)
    for z in (.961,1.482):
        box(0,.272,z,1.252,.093,.064,20)
    for i in range(2):
        y,h=-.739+i*.252,.214+i*.218
        for s in (-1,1):
            box(s*.379,y,(h-.024)/2,.071,.262,h-.024,18)
            if i: box(s*.379,-.32,.452,.072,.132,.281,17)
        box(0,y,h-.031,.914,.26,.062,30)


def sleeves():
    for s in (-1,1):
        box(.521*s,0,.059,.098,.555,.118,17)
        box(.521*s,0,.681,.079,.077,1.343,19)
    box(0,0,1.284,1.161,.089,.063,18)
    for i in range(5):
        x=(i-2)*.193
        box(x,0,1.203,.042,.053,.164,20)
        pot(x,0,.568+i%2*.107,[(0,.087),(.464-i%2*.107,.083),(.149+.464-i%2*.107,.023)],21 if i%2 else 31,6)
        box(x,-.078,.678+i%2*.107,.068,.022,.051,23)


items={
    trolley:("Orchard floodlights","battery trolley",(.883,2.351,.765),(-3.531,1.691,0,0)),
    tray:("Pollen vials","specimen tray",(.893,.201,.561),(-1.142,1.491,0,0)),
    cabinet:("Pollen cabinet","label drawers",(1.18,1.41,.618),(1.691,1.59,0,0)),
    stand:("Brush stand","soft tips",(.707,.765,.318),(-3.173,-1.687,0,0)),
    platform:("Pollination platform","handrail",None,(-.791,-1.651,0,0)),
    sleeves:("Mesh covers","drying rail",(1.161,1.353,.555),(1.886,-1.655,0,0)),
}
proxies={"platform":[proxy(0,.329,0,1.327,.658,.712),proxy(0,1.073,-.274,1.252,.873,.091)]+[proxy(0,h/2,-y,.914,h,.26) for y,h in [(-.739,.214),(-.487,.432)]]}
route=[(-4.937,0),(3.435,0)]
