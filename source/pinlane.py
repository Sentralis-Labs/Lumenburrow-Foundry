"""Pinlane. Neighborhood fitting studio."""
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
category="structure"
theme=["modern","urban"]
title="Pinlane   /   Alterations"
palette.extend("242336 424357 657483 a8bcc2 e4e4d6 92574a c08054 eab875 f7daae 245361 3e8b89 dd604e".split())


def hemmer():
    for s in (-1,1):
        box(s*.464,0,.378,.069,.453,.756,25)
        box(s*.464,0,.056,.144,.673,.112,17)
    box(0,0,.751,1.266,.72,.108,23)
    box(0,0,.847,.88,.41,.085,20)
    box(.292,0,1.066,.228,.326,.427,26)
    box(.027,0,1.258,.762,.305,.199,26)
    box(-.315,0,1.186,.136,.247,.227,20)
    rod((-.316,0,.877),(-.316,0,1.209),.013,16,6)
    rod((.389,0,1.227),(.518,0,1.227),.157,17,12)
    pot(.171,.026,1.352,[(0,.084),(.166,.081)],27,8)
    box(-.341,-.219,.903,.281,.386,.039,27)
    box(-.341,-.397,.661,.281,.034,.522,27)
    box(-.022,0,.041,.261,.216,.082,17)


def fitting():
    pot(0,0,0,[(0,.772),(.061,.81),(.247,.735),(.289,.708)],25,16)
    pot(0,0,.282,[(0,.688),(.042,.683)],21,16)
    for i in range(16):
        a=i*pi/8
        rod((.536*cos(a),.536*sin(a),.329),(.67*cos(a),.67*sin(a),.329),.017,24,4)
    pot(0,0,.322,[(0,.31),(.013,.314)],23,10)


def chalk():
    box(0,0,.069,.681,.439,.138,25)
    for i in range(3):
        y,z=(i-1)*.137,.13+.086*i
        box(0,y,z,.65,.115,.173*i+.075,26)
        for j in range(4):
            x=.146*(j-1.5)
            loft([[(x-.061,b,z+.172*i/2+.029),(x,b,z+.172*i/2+.161),(x+.061,b,z+.172*i/2+.029)]
                  for b in [y-.032,y+.032]],(20,27,23,19)[(i+j)%4])


def carousel():
    pot(0,0,0,[(0,.522),(.121,.442),(.26,.086),(1.841,.054)],17,10)
    for i in range(10):
        a,b=i*pi/5,(i+1)*pi/5
        x,y=.65*cos(a),.65*sin(a)
        rod((0,0,1.728),(x,y,1.728),.028,18,6)
        rod((x,y,1.728),(.65*cos(b),.65*sin(b),1.728),.039,19,6)
        if i in (1,4,8):
            continue
        rod((x,y,1.759),(x,y,1.537),.025,21,5)
        loft([[(x+u*w*cos(a)-v*.057*sin(a),y+u*w*sin(a)+v*.057*cos(a),z)
               for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for w,z in [(.276,.522+.063*(i%4)),(.182,1.174),(.264,1.438),(.089,1.562)]],(27,21,26,23)[i%4])


def pattern():
    rod((-.536,.217,.166),(.536,.217,.166),.164,24,12)
    for s in (-1,1):
        rod((.532*s,.217,.166),(.561*s,.217,.166),.073,21,10)
        box(s*.396,.224,.047,.192,.277,.094,17)
    box(0,-.261,.009,1.049,.977,.018,24)
    for j in range(2):
        x=(j-.5)*.472
        for s in [-1,1]:
            rod((x+.192*s,-.616,.032),(x+.122*s,-.197,.032),.009,17,6)
        box(x,-.616,.032,.396,.016,.019,17)
        box(x,-.192,.032,.252,.016,.019,17)
        box(x,-.412,.032,.019,.282,.019,21)


def mirror():
    for i in [-1,0,1]:
        if i:
            for z in (.43,1.763):
                rod((.342*i,0,z),(.359*i,.101,z),.042,20,6)
        a=-i*.593
        x,y=.629*i,-.102*abs(i)
        def panel(w,d,z,h,c):
            loft([[(x+u*w*cos(a)-v*d*sin(a),y+u*w*sin(a)+v*d*cos(a),z+t*h) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]] for t in [-1,1]],c)
        panel(.344,.032,1.109,.962,25)
        panel(.295,.041,1.109,.901,19)
        for j in range(2):
            rod((x-.235*cos(a)+.05*sin(a),y-.235*sin(a)-.05*cos(a),1.32+j*.116),(x+.089*cos(a)+.05*sin(a),y+.089*sin(a)-.05*cos(a),1.632+j*.116),.023,20,5)
        box(x,y,.088,.147,.388,.176,17)


items={
    hemmer:("Hemming machine","sewing station",(1.181,1.315,.669),(-1.674,1.304,0,0)),
    fitting:("Fitting turntable","measuring stage",(1.314,.324,1.319),(1.711,.167,0,0)),
    chalk:("Chalk organizer","marking wedges",(.662,.469,.437),(-1.523,-.155,0,0)),
    carousel:("Garment carousel","coat rail",(1.501,1.711,1.485),(-1.721,-1.651,0,0)),
    pattern:("Rolled patterns","tracing sheet",None,(1.426,-1.51,0,0)),
    mirror:("Folding mirror","fitting panels",(1.776,2.029,.286),(1.704,1.489,0,0)),
}
route=[(0,2.069),(0,-2.445)]
