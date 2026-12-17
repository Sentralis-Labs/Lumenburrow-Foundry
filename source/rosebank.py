"""Rosebank. Sage and chamomile nursery in terracotta and tin."""
from math import sin, cos, tau
from source.collision import box as proxy
from source.mesh import pot, rod, box, loft, palette

category = "garden"
title = "Rosebank   /   Kitchen garden"
palette.extend("578852 93b45b 334d36 c37c56 963e2a 779e92 e7dfba".split())


def sprig(x,y,z,h,n=4):
    rod((x,y,z),(x,y,z+h),.013,18)
    for j in range(n):
        a=j*2.4+h*14
        u,v=cos(a),sin(a)
        b=z+h*(.22+j*.15)
        loft([[(x+u*d+i*w,y+v*d+k*w,t) for i,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for t,d,w in [(b,0,.011),(b+h*.21,h*.29,h*.098),(b+h*.38,h*.42,.006)]],16+j%2)


def sage():
    box(0,0,.151,.86,.39,.302,20)
    box(0,0,.322,.94,.44,.082,19)
    box(0,0,.367,.83,.35,.02,0)
    for i in (-1,1):
        box(i*.31,0,.16,.053,.41,.32,1)
    for j in range(4):
        sprig((j-1.5)*.203,(-1)**j*.084,.377,(.32,.45,.39,.36)[j])


def tray():
    box(0,0,.027,.734,.424,.054,1)
    for i in (-1,1):
        box(i*.36,0,.067,.03,.44,.112,3)
        box(0,i*.205,.067,.69,.03,.112,2)
    for x in (-.218,0,.218):
        for y in (-.095,.095):
            pot(x,y,.054,[(0,.057),(.116,.082)],20,4)
            pot(x,y,.17,[(0,.068),(.006,.068)],0,3)
            sprig(x,y,.176,.15+x*.15+y*.22,2)


def cloche():
    pot(0,0,0,[(0,.365),(.059,.365)],1,10)
    pot(0,0,.06,[(0,.325),(.009,.325)],0,10)
    sprig(0,0,.069,.45,5)
    for j in range(6):
        u,v = cos(tau*j/6),sin(tau*j/6)
        rod((.337*u,.337*v,.05),(.312*u,.312*v,.42),.017,21)
        rod((.312*u,.312*v,.42),(.06*u,.06*v,.64),.017,21)
        a=tau*(j+1)/6
        rod((.312*u,.312*v,.42),(.312*cos(a),.312*sin(a),.42),.017,11)
    pot(0,0,.603,[(0,.096),(.058,.085),(.126,.036)],15,8)


def bench():
    for i in (-1,1):
        for j in (-1,1):
            h=1.67 if j==1 else .88
            box(.753*i,j*.302,h/2,.09,.087,h,1)
        box(i*.753,0,.79,.096,.69,.127,2)
    for j in range(4):
        box(0,(j-1.5)*.19,.909,1.72,.186,.058,3)
    for z in (.25,1.05,1.22,1.39):
        box(0,.298,z,1.47,.067,.147,2)
    box(0,.227,1.563,1.73,.30,.062,3)
    box(0,0,.227,1.43,.64,.061,1)
    for i in range(4):
        x=.288*(i-1.5)
        pot(x,.217,1.594,[(0,.061),(.163,.103),(.199,.118)],19,6)
        pot(x,.217,1.793,[(0,.09),(.004,.09)],0,6)
    for i in (-1,1):
        rod((i*.75,-.24,.272),(i*.37,-.24,.845),.056,1)


def watering():
    pot(-.092,0,0,[(0,.178),(.053,.207),(.356,.194),(.39,.169)],21,10)
    for z in (.05,.32):
        pot(-.092,0,z,[(0,.211),(.026,.211)],11,10)
    pot(-.092,0,.39,[(0,.115),(.006,.115)],5,10)
    rod((.05,0,.106),(.434,0,.444),.051,21,8)
    rod((.419,0,.432),(.49,0,.5),.088,15,8)
    rod((.49,0,.5),(.496,0,.506),.072,6,8)
    for j in range(8):
        a,b=tau*j/16,tau*(j+1)/16
        rod((-.092+.167*cos(a),0,.36+.235*sin(a)),(-.092+.167*cos(b),0,.36+.235*sin(b)),.024,11)
    rod((-.25,0,.083),(-.403,0,.214),.031,11)
    rod((-.403,0,.214),(-.27,0,.331),.031,11)


def basket():
    box(0,.42,.065,.64,.42,.13,6)
    box(0,.42,.96,.083,.084,1.92,1)
    box(0,.14,1.932,.097,.79,.104,2)
    rod((0,.42,1.47),(0,.13,1.9),.052,1)
    from source.mesh import faces
    start = len(faces)
    pot(0,0,0,[(0,.119),(.126,.258),(.212,.301)],2,6)
    for z in (.103,.19):
        r=.261 if z<.15 else .307
        pot(0,0,z,[(0,r),(.032,r)],3,6)
    pot(0,0,.222,[(0,.274),(.005,.274)],0,6)
    for i in range(3):
        a=tau*i/3
        rod((.289*cos(a),.289*sin(a),.2),(0,0,.85),.014,1)
        x,y=.155*cos(a+1),.155*sin(a+1)
        sprig(x,y,.227,.248,2)
        pot(x,y,.47,[(0,.084),(.038,.109)],8,5)
        pot(x,y,.508,[(0,.052),(.033,.033)],15,4)
    pot(0,0,.82,[(0,.04),(.093,.04)],6,5)
    for idx in range(start, len(faces)):
        points, color = faces[idx]
        faces[idx] = ([(x,y,z+.985) for x,y,z in points],color)


items = {
    sage: ("Sage trough","herbs medicinal planter",(.87,.36,.39),(-1.38,-.44,0,10)),
    tray: ("Seedling tray","sprouts seedlings pots",None,(-1.64,.88,.938,0)),
    cloche: ("Cloche frame","plant guard cage",(.69,.61,.69),(.94,-.31,0,0)),
    bench: ("Potting bench","shelf terracotta nursery",(1.59,.937,.69),(-1.23,.96,0,0)),
    watering: ("Watering can","tin spout handle",None,(-.75,.91,.938,0)),
    basket: ("Hanging basket","chamomile flowers rope",None,(.94,.92,0,0)),
}
proxies = {"basket":[proxy(0,.065,-.42,.64,.13,.42),
                     proxy(0,1.035,-.42,.09,1.81,.09),
                     proxy(0,1.184,0,.525,.398,.525)]}
route = [(0,1.7),(0,-1.6)]
