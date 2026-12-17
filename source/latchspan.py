"""Latchspan. Fortified oak drawbridge."""
title="Latchspan   /   Gate crossing"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("272737 464555 6b6a73 959092 c4b8a7 59342d 844730 b96a3e d09151 e2b262 883038 c53e39".split())
category="structure"


def leaf():
    for j in range(24):
        box(0,-.125-j*.25,.292,3.544,.246,.168,22+j%2)
    for s in [-1,1]:
        box(1.353*s,-3,.122,.309,6,.244,21)
        box(1.747*s,-3,.403,.165,6,.167,21)
        for j in range(6):
            y=-.43-j*1.029
            box(s*1.562,y,.387,.512,.178,.027,16)
            pot(s*1.405,y,.387,[(0,.063),(.046,.057)],18,6)
    rod((-2.061,0,.193),(2.061,0,.193),.181,17,12)


def abutment():
    box(0,1.173,.917,5.651,2.234,1.834,18)
    for s in [-1,1]:
        box(2.329*s,.127,1.147,.988,.849,2.294,17)
        box(2.329*s,.14,2.297,1.064,.941,.18,19)
        rod((1.824*s,0,2.027),(2.182*s,0,2.027),.249,16,10)
        for j in range(5):
            box(2.324*s,-.307,.217+j*.413,.905,.073,.373,18+j%2)
    for j in range(7):
        box((j-3)*.525,1.245,2.016,.521,2.091,.388,19+j%2)


def arms():
    for s in [-1,1]:
        x=2.289*s
        box(x,0,2.109,.327,.361,4.218,21)
        box(x,-.937,3.941,.271,4.667,.341,22)
        rod((x,0,2.623),(x,-1.345,3.903),.137,21)
        for z in [.194,2.677,3.959]:
            box(x,0,z,.378,.421,.173,16)
        box(x,1.019,3.531,.516,.61,.737,18)
    box(0,0,4.213,4.94,.457,.249,21)
    for j in range(9):
        box((j-4)*.379,-.247,4.201,.263,.085,.198,26+j%2)


def chains():
    for s in [-1,1]:
        def link(t):
            return (s*(1.749+.54*t),-5.582+2.491*t, .081+3.803*t)
        for j in range(16):
            rod(link(j/16),link((j+1)/16),.061 if j%2 else .093,16+j%2,6)
        box(1.749*s,-5.582,.057,.191,.29,.114,17)

def winch():
    for s in [-1,1]:
        box(.556*s,0,.093,.194,.926,.186,21)
        box(.556*s,0,.61,.172,.21,1.22,22)
        rod((.381*s,0,.867),(.443*s,0,.867),.408,16,10)
    rod((-.789,0,.867),(.847,0,.867),.106,17,8)
    for i in range(12):
        x=(i-6)*.064
        rod((x,0,.867),(x+.062,0,.867),.256,23+i%2,10)
    rod((.803,0,.871),(.803,-.227,1.241),.057,18)
    rod((.798,-.227,1.241),(1.016,-.227,1.241),.063,23,6)


def stops():
    for s in [-1,1]:
        box(1.578*s,0,.823,.996,1.333,1.646,17)
        box(1.578*s,0,1.711,1.093,1.432,.206,19)
        box(1.396*s,0,1.812,.465,1.013,.044,21)
        for j in range(4):
            box(s*1.605,-.674,.216+j*.384,.89,.071,.352,18+j%2)


items={
    leaf:("Pivot leaf","oak drawbridge",None,(0,0,1.834,0)),
    abutment:("Hinge masonry","bridge seat",None,(0,0,0,0)),
    arms:("Counterpoise","lifting frame",None,(0,.14,2.387,0)),
    chains:("Twin stays","draw chains",None,(0,0,2.32,0)),
    winch:("Winding drum","gate winch",(1.393,1.174,.814),(1.009,1.622,2.21,0)),
    stops:("Landing pads","stop stones",None,(0,-5.623,0,0)),
}
proxies={"leaf":[proxy(0,.188,3,3.541,.376,6)],
         "abutment":[proxy(0,1.105,-1.249,5.64,2.21,2.116)]+[proxy(s*2.329,1.181,-.101,.991,2.362,.836) for s in [-1,1]],
         "arms":[proxy(s*2.289,2.109,0,.36,4.218,.36) for s in [-1,1]],
         "stops":[proxy(1.578*s,.917,0,1.051,1.834,1.349) for s in [-1,1]]}
route_height=3.136
route=[(0,6.179),(0,-2.162)]
