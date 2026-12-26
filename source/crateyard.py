from source.mesh import pot,rod,box,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("191e2b 34404a 62717d 9daab0 c9d2cb f6f1d6 1d4751 52939a 245544 49864c 94bb4d 942e30 d84f37 e99430 f8c859 fff3ae".split())
theme=["classic","warehouse","logistics"]
title="Modern Warehouse Pallet Loads"
category="structure"


def pallet():
    for x in (-.537,0,.537):
        box(x,0,.068,.126,1,.136,22)
    for j in range(6):
        box(0,j*.168-.42,.16,1.2,.16,.048,29)


def cartons():
    pallet()
    for j in range(3):
        for x in (-.291,.291):
            for y in (-.238,.238):
                z=.361+.354*j
                box(x,y,z,.576,.468,.354,29 if j%2 else 23)
                box(x,y,z,.059,.474,.358,18)
                box(x-.131,y-.233,z,.156,.012,.084,21)


def drums():
    pallet()
    for x in (-.272,.272):
        for y in (-.239,.239):
            pot(x,y,.184,[(0,.217),(.731,.217)],24,12)
            for z in (.223,.511,.847):pot(x,y,z,[(0,.228),(.034,.228)],19,12)
            pot(x+.087,y,.913,[(0,.041),(.027,.041)],17,7)


def timber():
    pallet()
    for j in range(7):
        for i in range(4):box(0,-.348+.232*i,.239+j*.11,1.153,.224,.11,23 if (i+j)%2 else 29)
    for x in (-.39,.39):box(x,0,.575,.061,.951,.786,17)


def tank():
    pallet()
    box(0,0,.669,1.059,.822,.97,20)
    for s in (-1,1):
        for i in range(5):box(-.516+i*.258,s*.413,.677,.026,.036,.988,18)
        for j in range(4):box(0,s*.424,.278+j*.267,1.112,.036,.027,18)
    pot(0,0,1.152,[(0,.148),(.061,.148)],28,10)
    rod((0,-.398,.391),(0,-.493,.391),.075,17,8)


def pipes():
    pallet()
    for j in range(3):
        for i in range(4-j):
            y=(i-(3-j)/2)*.232
            z=.293+j*.19
            rod((-.571,y,z),(.571,y,z),.115,18,10)
            rod((.566,y,z),(.581,y,z),.084,16,8)
    for s in (-1,1):box(0,s*.468,.264,1.08,.056,.16,22)


def produce():
    pallet()
    for j in range(3):
        z=.21+j*.292
        box(0,0,z,1.098,.945,.052,25)
        for x in (-.512,.512):
            for y in (-.423,.423):box(x,y,z+.132,.061,.069,.272,24)
        for h in (.082,.21):
            for s in (-1,1):
                box(0,.449*s,z+h,1.09,.043,.069,25)
                box(.531*s,0,z+h,.041,.887,.069,25)
    for x in (-.36,-.12,.12,.36):
        for y in (-.237,0,.237):pot(x,y,.818,[(0,.077),(.12,.109),(.218,.048)],28,7)


items={
    cartons:("Taped cartons","shipping",None,(-2.341,1.683,0,0)),
    drums:("Steel drums","caps",None,(0,1.683,0,0)),
    timber:("Strapped boards","timber",None,(2.341,1.683,0,0)),
    tank:("Water tote","cage",None,(-2.341,-1.683,0,0)),
    pipes:("Pipe bundle","tubes",None,(0,-1.683,0,0)),
    produce:("Produce crates","tomatoes",None,(2.341,-1.683,0,0)),
}
proxies={fn.__name__:[proxy(x,.068,0,.126,.136,1) for x in (-.537,0,.537)]+[proxy(0,.136+h/2,0,1.2,h,1)] for fn,h in zip(items,[1.11,.813,.832,1.081,.67,.942])}
route=[(-3.981,0),(3.986,0)]
