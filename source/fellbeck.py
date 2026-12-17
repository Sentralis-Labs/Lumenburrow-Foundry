"""Fellbeck. Static pasture animals and field furniture."""
from math import cos, sin, tau
from source.mesh import loft, rod, box, pot, palette
from source.collision import box as proxy

palette.extend("f6ecd5 d5bc94 563630 322936 b27a4d 393746 d9ded7 75746e 565858 aeb192 b09760".split())
category="furniture"
categories={"ram":"animal", "ewe":"animal", "collie":"animal", "byre":"structure"}
theme=["rural","pasture"]
title="Fellbeck   /   Hill pasture"
sides=(-1,1)


def oval(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(tau*i/n),y+d*r*sin(tau*i/n),z+h*t)
           for i in range(n)] for t,r in [(-1,.42),(-.48,.94),(.29,1),(.86,.67),(1,.38)]],c)


def feet(x,y,z,c,paw):
    for i in sides:
        for j in sides:
            a,b=i*x,j*y
            rod((a,b,.04),(a,b+j*.048,z),.051,c,6)
            box(a,b-.017,.046,.094,.121,.092,paw)


def ram():
    feet(.154,.289,.535,18,19)
    oval(0,.012,.616,.327,.57,.324,17,10)
    oval(0,-.359,.776,.279,.284,.277,16)
    oval(0,-.596,.811,.186,.159,.221,18)
    oval(0,-.728,.729,.127,.109,.106,19)
    oval(0,.562,.623,.081,.106,.164,16,6)
    for i in sides:
        oval(i*.098,-.72,.84,.033,.032,.031,5,6)
        box(i*.1,-.748,.849,.014,.011,.015,16)
        rings=[]
        for j,t in enumerate([2.1,1.45,.78,.12,-.62,-1.29,-2,-2.79,-3.34]):
            r=.084-.008*j
            ring=[]
            for k in range(7):
                a=k*tau/7
                rad=.195+r*sin(a)
                ring.append((i*(.159+.094*min(1,j/2)+.011*j)+r*cos(a),-.625+rad*cos(t),.833+rad*sin(t)))
            rings.append(list(reversed(ring)))
        loft(rings,3)
    oval(0,-.617,1.003,.157,.15,.064,16)


def ewe():
    feet(.127,.257,.414,17,18)
    oval(0,.05,.528,.277,.504,.268,16,10)
    oval(0,.514,.498,.079,.147,.123,17)
    rod((0,-.246,.559),(0,-.46,.33),.191,16,8)
    oval(0,-.522,.292,.163,.161,.191,20)
    oval(0,-.63,.145,.117,.105,.09,17)
    oval(0,-.684,.114,.063,.065,.048,18)
    oval(0,-.526,.459,.181,.177,.094,16)
    for i in sides:
        oval(.106*i,-.64,.29,.028,.024,.029,19,6)
        rod((i*.118,-.5,.399),(i*.279,-.509,.315),.049,20,6)
        oval(.174*i,-.245,.599,.112,.185,.153,16)


def collie():
    feet(.093,.205,.393,21,22)
    oval(0,0,.436,.181,.42,.162,21)
    rod((0,.318,.483),(.036,.637,.339),.083,21,6)
    rod((.036,.594,.358),(.068,.77,.456),.063,16,6)
    oval(0,-.25,.481,.185,.153,.201,22)
    oval(0,-.342,.668,.152,.142,.157,19)
    oval(0,-.475,.623,.087,.115,.067,16)
    oval(0,-.575,.644,.051,.042,.035,5,6)
    box(0,-.473,.724,.038,.035,.133,22)
    for i in sides:
        oval(i*.079,-.458,.708,.032,.021,.029,20,6)
        box(i*.079,-.478,.708,.031,.018,.036,19)
        loft([[(x+r*cos(j*tau/4),-.317+r*sin(j*tau/4),z)
               for j in range(4)] for x,r,z in [(i*.107,.081,.75),(i*.139,.016,.933)]],21)


def hurdle():
    for i in sides:
        box(i*.588,0,.381,.085,.136,.762,1)
        box(i*.588,0,.054,.136,.649,.108,2)
        box(0,i*.284,.71,1.327,.079,.088,2)
        for j in range(8):
            x=(j-3.5)*.151
            rod((x,.034*i,.239),(x,i*.284,.71),.036,1)
        rod((i*.59,-.276,.678),(i*.59,.276,.678),.044,1)
    box(0,0,.241,1.221,.117,.092,1)
    for j in range(4):
        oval((j-1.5)*.242,0,.611,.178,.188,.225,26,5)


def byre():
    for i in sides:
        x=1.083*i
        box(x,0,.76,.144,1.67,1.52,23)
        for j in range(5):
            box(x,-.687+j*.331,.762,.18,.304,1.465,24 if j%2 else 23)
        rod((0,-.842,2.03),(x,-.842,1.456),.084,1)
        for j in range(5):
            a,b=sorted((j*.257*i,(j+1)*.257*i))
            loft([[(x,y,2.082-.516*abs(x)+z) for x,y in
                   [(a,-.96),(b,-.96),(b,.991),(a,.991)]]
                  for z in (0,.139)],26 if j%2 else 3)
    box(0,.76,.762,2.174,.158,1.524,23)
    box(0,0,2.169,.136,2.02,.144,1)
    for i in range(5):
        z=1.5+.105*i
        box(0,.76,z,2.203-.419*i,.138,.11,2)


def drinker():
    box(0,0,.143,1.232,.61,.286,24)
    for i in sides:
        box(.552*i,0,.322,.143,.623,.272,23)
        box(0,.25*i,.336,.98,.109,.244,23)
    box(0,0,.361,.972,.399,.065,12)
    box(-.497,.19,.527,.217,.228,.249,24)
    rod((-.496,.117,.591),(-.296,.048,.591),.055,6,6)


items={
    ram:("Hill ram","sheep horn",(.692,.957,1.342),(-1.193,-.619,0,23)),
    ewe:("Grazing ewe","sheep wool",(.539,.734,1.221),(1.267,-.85,0,-32)),
    collie:("Sheepdog","collie dog",(.338,.712,.974),(2.26,-.517,0,-37)),
    byre:("Field shelter","stone thatch",None,(-1.608,1.134,0,0)),
    hurdle:("Hay hurdle","fodder rack",(1.284,.732,.587),(1.812,1.295,0,-15)),
    drinker:("Stone trough","livestock water",(1.218,.461,.605),(-2.594,-.394,0,9)),
}
proxies={"byre":[proxy(i*1.083,.769,0,.177,1.538,1.668) for i in sides]+
         [proxy(0,.784,-.76,2.039,1.568,.146),proxy(0,1.842,0,2.53,.671,1.952)]}
route=[(.088,2),(.088,-2)]
