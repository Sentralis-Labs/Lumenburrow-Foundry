"""Vesperbay. A pointed arcade on a repeated 3.6 metre bay."""
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
from math import cos,sin,tau
category="structure"
theme=["medieval","garden"]
title="Vesperbay   /   Abbey cloister"
palette.extend("44384a 6c5554 9b7d6b bc9880 d5b393 e6c9a6 73413e a25644 bf6c4c 47594c 62744b 99aa5f".split())


def pier():
    box(0,0,.163,.581,.581,.326,18)
    pot(0,0,.32,[(0,.322),(.17,.219),(1.644,.181),(1.773,.289)],20,8)
    for j in range(4):
        x=.144*cos(j*tau/4)
        y=.144*sin(j*tau/4)
        pot(x,y,.35,[(0,.114),(.153,.091),(1.65,.074),(1.711,.114)],19,8)
    box(0,0,2.149,.597,.597,.118,21)


def arch():
    for s in (-1,1):
        for i in range(8):
            a=i/8
            b=(i+1)/8
            x=s*1.482
            rod((x*(1-a*a),0,.113+1.421*a),
                (x*(1-b*b),0,.113+1.421*b),.227,19+i%3,8)
            rod((x*(1-a*a),-.192,.103+1.421*a),
                (x*(1-b*b),-.192,.103+1.421*b),.071,21,6)
        box(1.482*s,0,.093,.592,.572,.186,20)
    for j in range(22):
        x=(j-10.5)*.16
        h=.10+1.421*(max(0,1-abs(x)/1.482)**.5)
        box(x,0,(h+1.776)/2,.16,.272,1.776-h,18+j%2)
    box(0,0,1.534,.354,.573,.523,18)
    box(0,-.298,1.543,.166,.049,.241,21)


def paving():
    box(0,0,.064,3.6,2.8,.128,17)
    for j in range(7):
        for i in range(9):
            x=(i-4)*.4
            y=(j-3)*.4
            box(x,y,.138,.395,.395,.036,18+(i+j)%2)
            if j in (1,5):
                pot(x,y,.154,[(0,.137),(.004,.137)],22,4)


def roof():
    for j in range(8):
        y=(j-3.5)*.362
        h=.088+j*.09
        box(0,y,h,3.6,.399,.176,22)
        for i in range(10):
            x=(i-4.5)*.36
            rod((x,y-.206,h+.059),(x,y+.206,h+.157),.08,23+(i+j)%2,5)
    box(0,1.084,.286,3.566,.302,.572,17)
    box(0,1.389,.405,3.599,.116,.809,17)


def bench():
    for s in (-1,1):
        box(s*.686,0,.201,.174,.421,.402,18)
        box(s*.686,0,.064,.302,.532,.128,19)
    box(0,0,.449,1.748,.524,.142,20)
    box(0,.196,.681,1.706,.1,.381,18)
    for j in range(7):
        rod(((j-3)*.227,.105,.697),((j-3)*.227,.177,.697),.089,21,6)


def screen():
    box(0,0,.249,2.389,.248,.498,19)
    box(0,0,.532,2.411,.287,.078,21)
    for j in range(5):
        x=(j-2)*.557
        box(x,0,1.175,.103,.133,1.217,20)
        if j==4:
            continue
        for s in (-1,1):
            rod((x+.279+.267*s,0,1.494),(x+.279,0,1.821),.069,19)
            rod((x+.279+.241*s,0,1.32),(x+.279,0,1.504),.046,21)
    box(0,0,1.859,2.393,.197,.129,18)


items={
    pier:("Clustered pier","pillar capital",(.482,2.208,.482),[(1.482*s,y,.156,0) for s in (-1,1) for y in (-1.084,1.084)]),
    arch:("Lancet bay","pointed arch",None,[(0,y,2.364,0) for y in (-1.084,1.084)]),
    paving:("Cloister floor","tile tessera",(3.6,.156,2.8),(0,0,0,0)),
    roof:("Tile lean-to","roof eaves",(3.598,.514,2.799),(0,0,4.121,0)),
    bench:("Carved seat","stone bench",(1.702,.802,.474),(1.05,0,.156,90)),
    screen:("Tracery panel","garden arcade",(2.334,1.894,.226),(0,1.113,.156,0)),
}
route_height=1.081
route=[(0,1.348),(0,-.627)]
