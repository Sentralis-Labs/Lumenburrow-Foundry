"""Vinecross. Boardwalk bends around a forest root."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["tropical","nature"]
title="Vinecross   /   Understory walk"
palette.extend("2a2839 4b373e 775040 a07245 133d41 1e5f50 278258 58a84b a4c54b f1bd52 d8433d f47946 ffd495".split())


def platform():
    for j in range(3):
        x=j*1.6-1.6
        y=.8 if j>0 else -.8
        for i in range(8):
            box(x+(i-3.5)*.2,y,.832,.2,1.6,.096,18+i%2)
        for s in (-1,1):
            box(x,y+.568*s,.731,1.6,.149,.144,17)
            for t in (-1,1):
                pot(x+.568*t,y+.568*s,0,[(0,.103),(.707,.084)],17,6)
        if j==1:
            for i in range(8):
                box((i-3.5)*.2,-.8,.832,.2,1.6,.096,19-i%2)
            for s in (-1,1):
                box(.573*s,-.8,.721,.133,1.6,.139,17)
                box(.573*s,-1.42,.344,.149,.145,.688,17)
    for x,y in [(-1.61,-.062),(1.61,.062)]:
        for t in (-1,1):
            box(x+t*.706,y,1.339,.101,.106,1.053,18)
        for h in (1.301,1.812):
            rod((x-.786,y,h),(x+.786,y,h),.047,25,6)


def bypass():
    for i in range(12):
        a,b=i/12,(i+1)/12
        def p(t,s,h):
            return (2.4*t-1.2,.651*sin(pi*t)+s*.8,h)
        loft([[p(t,s,h) for t,s in [(a,-1),(b,-1),(b,1),(a,1)]] for h in (.772,.88)],18+i%2)
        for s in (-1,1):
            rod(p(a,s*.74,.713),p(b,s*.74,.713),.081,17)
            if i%3==0:
                pot(*p(a+.037,s*.74,0),[(0,.119),(.747,.099)],17,6)


def awning():
    for s in (-1,1):
        for t in (-1,1):
            box(.673*s,.653*t,1.116,.094,.105,2.232,17)
        box(0,.648*s,2.223,1.551,.143,.124,19)
        for j in range(5):
            box(0,s*(j+.5)*.201,2.682-j*.122,2.041,.244,.136,20+j%3)
    box(0,0,2.761,2.145,.143,.133,18)
    for j in range(12):
        x=(j-5.5)*.152
        rod((x,-.904,2.164),(x,-1.071,1.968+.072*sin(j*4)),.048,23)


def scope():
    for j in range(3):
        x,y=.491*cos(j*2.094),.491*sin(j*2.094)
        pot(x,y,0,[(0,.069),(.05,.064)],16,6)
        rod((x,y,.047),(0,0,1.268),.038,18,7)
    rod((-.169,0,1.287),(.169,0,1.287),.096,20,9)
    rod((0,-.476,1.233),(0,.574,1.603),.114,20,10)
    rod((0,-.585,1.191),(0,-.422,1.253),.066,17,8)
    rod((0,.316,1.517),(0,.615,1.624),.161,25,10)
    rod((0,.604,1.621),(0,.666,1.639),.126,16,10)


def flag():
    pot(0,0,0,[(0,.198),(.056,.204),(.161,.143)],16,8)
    rod((0,0,.084),(0,0,2.151),.038,17,7)
    rod((-.146,0,2.061),(.716,0,2.061),.047,18,6)
    for j in range(5):
        y=.024*sin(j*2.308)
        x=.117+j*.109
        box(x,y,1.702,.113,.074,.727,26)
        box(x,y,1.469,.114,.076,.137,25)
        box(x,y,1.296-.06*(j%2),.111,.067,.131,27)


def hide():
    box(0,0,.093,2.158,1.488,.186,17)
    for s in (-1,1):
        for j in range(7):
            box(s*1.024,0,.301+.222*j,.115,1.411,.221,21+j%2)
        for t in (-1,1):
            box(s*1.017,.669*t,1.192,.143,.139,2.384,17)
    for j in range(6):
        box(0,.676,.304+.211*j,2.034,.105,.207,21+j%2)
    box(0,.677,2.179,2.117,.136,.31,20)
    box(0,.554,1.449,2.009,.394,.071,18)
    for j in range(10):
        box((j-4.5)*.238,0,2.421,.237,1.851,.133,20+j%3)


items={
    platform:("Dogleg platform","turn deck",None,(-1.2,0,0,0)),
    bypass:("Root bypass","bent walkway",None,(2.4,.8,0,0)),
    awning:("Rain awning","thatch rest",None,(-2.786,-.899,.88,0)),
    scope:("Canopy scope","birding tripod",(.36,1.491,.426),(.407,1.181,.88,0)),
    flag:("Transect flag","survey marker",(.138,2.021,.132),(-1.861,.981,.88,0)),
    hide:("Observation hide","slotted blind",None,(2.009,-1.317,0,0)),
}
proxies={
    "hide":[proxy(0,.093,0,2.158,.186,1.488),proxy(0,1.25,-.671,1.94,2.121,.127),proxy(0,2.421,0,2.376,.133,1.851)]+[proxy(s*1.024,1.202,0,.115,2.031,1.411) for s in (-1,1)],
    "platform":[proxy(-.8,.44,.8,3.2,.88,1.6),proxy(.8,.44,-.8,3.2,.88,1.6),proxy(1.61,1.341,-.062,1.49,.925,.1),proxy(-1.61,1.341,.062,1.49,.925,.1)],
    "bypass":[proxy((i-5.5)*.2,.44,-.651*sin(pi*(i+.5)/12),.2,.88,1.6) for i in range(12)],
    "awning":[proxy(.673*s,1.108,.653*t,.094,2.216,.105) for s in (-1,1) for t in (-1,1)]+[proxy(0,2.427,0,1.973,.574,1.942)],
}
route_height=1.798
route=[(-1.214,1.317),(-1.214,-1.296)]
