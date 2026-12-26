"""Cartoon Dragon Racecourse. Open lane centred at 2.65 metres."""
from source.collision import box as proxy
from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","dragon","racing"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)


title="Cartoon Dragon Racecourse"
category="structure"


def posts(c,d,h):
    box(0,0,.058,3.989,.527,.116,16)
    for s in (-1,1):
        pot(s*1.982,0,0,[(0,.521),(.246,.514),(.585,.292)],28,8)
        rod((s*1.982,0,.511),(s*1.982,0,h),.182,c,8)
        for j in range(5):
            pot(s*1.982,0,.661+.583*j,[(0,.217),(.212,.217)],d,8)


def start():
    posts(28,23,4.091)
    box(0,0,4.177,4.615,.344,.664,16)
    for i in range(3):
        rod((i-1,0,4.166),(i-1,-.293,4.166),.248,(19,22,26)[i],10)


def finish():
    posts(19,23,4.364)
    for j in range(3):
        for i in range(14):
            box((i-6.5)*.326,0,3.987+j*.326,.326,.188,.326,23 if (i+j)%2 else 16)
    for s in (-1,1):
        ball(s*1.982,0,4.98,.269,21)


def hoop():
    posts(29,30,3.136)
    for i in range(16):
        def point(j):
            return (1.964*cos(pi*j/8),0,2.645+1.834*sin(pi*j/8))
        rod(point(i),point(i+1),.164,22 if i%2 else 21,8)
        ball(*point(i),.178,22,5)


def boost():
    posts(24,27,4.232)
    for s in (-1,1):
        ball(1.982*s,0,4.316,.311,26)
        for j in range(3):
            x=s*1.982
            z=1.623+j*.877
            for t in (-1,1):
                rod((x+.398*t,-.147,z),(x,-.147,z+.425),.122,22,6)


def pennant():
    posts(18,21,4.39)
    for s in (-1,1):
        rod((s*1.928,0,4.172),(s*3.433,0,4.172),.105,16,6)
        for i in range(4):
            box(s*(2.314+i*.294),0,3.743+.079*i,.294,.11,.836-i*.158,30 if i%2 else 29)
        ball(s*1.982,0,4.479,.217,21)


def cup():
    posts(21,22,4.038)
    box(0,0,4.032,4.578,.359,.341,28)
    pot(0,0,4.194,[(0,.457),(.142,.301),(.499,.196),(.971,.653),(1.294,.678)],21,9)
    for s in (-1,1):
        rod((s*.473,0,5.311),(s*.958,0,5.311),.088,22,6)
        rod((s*.958,0,5.311),(s*.391,0,4.852),.099,22,6)
        ball(s*1.981,0,4.271,.243,22)


items={
    start:("Launch lights","starting signal",None,(-6.146,2.41,0,0)),
    finish:("Chequered finish","finish line",None,(0,2.41,0,0)),
    hoop:("Sun hoop","ring target",None,(6.146,2.41,0,0)),
    boost:("Updraft arrows","climb marker",None,(-6.146,-2.41,0,0)),
    pennant:("Breeze flags","slalom marker",None,(0,-2.41,0,0)),
    cup:("Trophy pass","victory gate",None,(6.146,-2.41,0,0)),
}
proxies={fn.__name__:[proxy(s*1.982,.294,0,1.016,.588,1.016) for s in (-1,1)]+[proxy(s*1.982,(.588+h)/2,0,.431,h-.588,.431) for s in (-1,1)] for fn,h in zip(items,(3.845,3.824,3.621,4.539,4.528,3.862))}
for shapes in proxies.values():
    shapes.append(proxy(0,.058,0,2.96,.116,.527))
for n,z,h in [("start",4.177,.664),("finish",4.313,.978),("hoop",4.221,.546),("cup",4.032,.341)]:
    proxies[n].append(proxy(0,z,0,4.336 if n!="hoop" else 2.551,h,.345))
proxies["hoop"].append(proxy(0,1.057,0,2.552,.486,.345))
proxies["cup"].append(proxy(0,4.842,0,1.378,1.288,.936))
proxies["pennant"] += [proxy(s*2.763,3.843,0,1.236,.667,.163) for s in (-1,1)]
route=[(-10.528,0),(10.567,0)]
