"""Painted Harbor Quays. Six metre grid at water level."""
from source.collision import box as proxy
from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


title="Painted Harbor Quays"
theme=["painted","harbor","quay"]
category="structure"


def base():
    box(0,0,.307,6,6,.614,17)
    for i in range(15):
        box((i-7)*.4,0,.682,.398,6,.136,22 if i%3 else 21)
    for s in (-1,1):
        box(0,s*2.964,.453,6,.072,.091,26)
        for i in range(9):
            box((i-4)*.673,s*2.964,.195,.666,.079,.231,18 if i%2 else 17)


def post(x,y):
    paint(x,y,.731,[(0,.262),(.12,.219),(.49,.159),(.54,.224),(.62,.214)],[(16,),(17,18),(27,),(27,23)])


def landing():
    base()
    for x in (-2.32,2.32):
        for y in (-2.38,2.38):
            post(x,y)


def light():
    base()
    for x in (-2.3,2.3):
        paint(x,2.3,.743,[(0,.487),(.285,.384),(2.023,.169),(2.167,.441),(2.837,.406),(3.286,.067)],[(17,18),(24,25),(27,),(23,31),(29,28)])
        for s in (-1,1):
            box(x+s*.402,2.3,3.257,.056,.077,.755,20)
        post(x,-2.38)


def cargo():
    base()
    for i in range(5):
        x=(i-2)*.957
        for j in range(1+i%3):
            box(x,2.158,1.166+.832*j,.892,1.123,.832,21 if (i+j)%2 else 24)
            for s in (-1,1):
                box(x+.344*s,2.158,1.166+.832*j,.073,1.163,.835,23)
            rod((x-.405,1.587,.797+.832*j),(x+.405,1.587,1.53+.832*j),.064,22)


def gate():
    base()
    for s in (-1,1):
        box(2.28*s,0,2.628,.431,.464,3.78,24)
        box(2.28*s,0,1.114,.66,.692,.748,17)
        box(2.28*s,0,4.335,.67,.696,.191,27)
        rod((2.28*s,0,3.167),(1.316*s,0,4.598),.128,22)
    box(0,0,4.684,5.718,.61,.335,20)
    for i in range(11):
        box((i-5)*.51,0,4.941,.51,.967,.195,28 if i%2 else 29)
    for y in (-.32,.32):
        rod((0,0,4.658),(0,y,4.658),.382,27,8)


def rail():
    base()
    for i in range(7):
        x=(i-3)*.921
        box(x,2.67,1.342,.166,.165,1.199,24)
        box(x,2.67,1.978,.22,.22,.097,27)
        if i<6:
            rod((x,2.67,.846),(x+.921,2.67,1.824),.075,25)
    box(0,2.67,1.839,5.87,.187,.126,20)


def shelter():
    base()
    for x in (-2.56,2.56):
        for y in (1.39,2.681):
            box(x,y,2.034,.193,.193,2.591,20)
    for i in range(11):
        x=(i-5)*.526
        box(x,2.04,3.383,.526,1.878,.163,31 if i%2 else 25)
        box(x,1.175,3.202,.526,.134,.318,23 if i%2 else 24)
    box(0,2.374,1.007,4.649,.544,.524,21)
    box(0,2.37,1.295,4.766,.602,.094,23)


items={
    landing:("Mooring square","bollard landing",None,(-6,4.15,0,0)),
    light:("Lantern pier","paired beacons",None,(0,4.15,0,0)),
    cargo:("Freight wharf","cargo stacks",None,(6,4.15,0,0)),
    gate:("Admiralty arch","harbor entrance",None,(-6,-4.15,0,0)),
    rail:("Promenade balustrade","safety railing",None,(0,-4.15,0,0)),
    shelter:("Ferry stop","awning seat",None,(6,-4.15,0,0)),
}
proxies={f.__name__:[proxy(0,.375,0,6,.75,6)] for f in items}
for x in (-2.32,2.32):
    for y in (-2.38,2.38):
        proxies["landing"].append(proxy(x,1.05,-y,.429,.601,.429))
for s in (-1,1):
    proxies["light"] += [proxy(2.3*s,1.05,2.38,.43,.6,.43),proxy(2.3*s,2.348,-2.3,.719,3.196,.719)]
    proxies["gate"].append(proxy(s*2.28,2.627,0,.559,3.754,.564))
    for y in (1.39,2.681):
        proxies["shelter"].append(proxy(s*2.56,2.025,-y,.193,2.55,.193))
proxies["gate"].append(proxy(0,4.771,0,5.718,.535,.798))
for i in range(5):
    h=.832*(1+i%3)
    proxies["cargo"].append(proxy((i-2)*.957,.75+h/2,-2.158,.892,h,1.163))
proxies["rail"].append(proxy(0,1.389,-2.67,5.87,1.278,.19))
proxies["shelter"] += [proxy(0,3.383,-2.04,5.786,.163,1.878),proxy(0,1.046,-2.37,4.766,.592,.602)]
route=[(-10.216,0),(10.317,0)]
