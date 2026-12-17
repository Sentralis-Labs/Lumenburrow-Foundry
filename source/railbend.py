"""Railbend. Static skate fixtures, curved concrete and riding surfaces."""
from math import sqrt
from source.mesh import box,pot,rod,palette,loft
from source.collision import box as proxy
category="structure"
theme=["urban","modern"]
title="Railbend   /   Riverside skate park"
palette.extend("202635 384157 59697c 8396a3 b4bbb6 e6e3ca 165875 189eac 6bd1c4 e65930 ffaf3d".split())


def grind():
    box(0,0,.176,2.497,.656,.352,19)
    box(0,0,.372,2.507,.699,.086,20)
    for s in (-1,1):
        box(0,.332*s,.397,2.518,.064,.069,16)
        box(0,.329*s,.213,2.473,.009,.071,23)
        for j in range(3):
            box(s*(.741+.161*j),s*.337,.217,.057,.019,.119,26)


def curve(v):
    return .018+1.52-sqrt(max(0,1.52**2-v**2))


def slab(a,b,h,k,w,c):
    def ring(y,z):
        return [(-w,y,0),(-w,y,z),(w,y,z),(w,y,0)]
    loft([ring(a,h),ring(b,k)],c)


def quarter():
    for i in range(19):
        a=i*.08
        slab(a-1.115,a-1.035,curve(a),curve(a+.08),1.347,19 if i==5 else 20)
    box(0,.76,.769,2.694,.71,1.538,19)
    rod((-1.348,.412,1.542),(1.348,.412,1.542),.043,17,10)
    for s in (-1,1):
        box(s*1.349,.764,.713,.017,.593,1.329,22)
        for j in range(3):
            box(s*1.365,.613+j*.153,.715,.029,.073,.968-.186*j,23)
        box(s*1.246,1.026,1.944,.064,.064,.833,17)
    rod((-1.263,1.025,2.34),(1.263,1.025,2.34),.052,25,8)


def rail():
    for j in range(5):
        h=.135*(j+1)
        y=.337*(j-2)
        box(0,y,h/2,1.878,.337,h,19)
        box(0,y-.129,h-.019,1.874,.073,.04,21)
    for j in (-2,0,2):
        h=.135*(j+3)
        pot(0,j*.337,h-.009,[(0,.078),(.046,.073),(.052,.038),(.629,.038)],16,8)
    rod((0,-.925,.663),(0,.925,1.404),.049,25,10)


def wedge():
    slab(-1.27,.79,.022,.607,1.066,20)
    box(0,1.03,.3035,2.132,.48,.607,19)
    for s in (-1,1):
        rod((s*1.024,-1.242,.021),(s*1.024,.791,.601),.021,23,6)
        box(1.069*s,.984,.303,.011,.426,.551,25)


def helmets():
    for s in (-1,1):
        box(s*.842,0,.836,.064,.531,1.672,17)
        box(s*.842,0,.058,.148,.733,.116,16)
    for j in range(3):
        z=.223+j*.484
        box(0,0,z,1.711,.468,.061,22)
        for i in range(4):
            x=(i-1.5)*.403
            pot(x,0,z+.029,[(0,.169),(.092,.175),(.177,.122),(.22,.071)],23+(i+2*j)%4,8)
            box(x,-.167,z+.073,.187,.094,.043,16)
            for s in (-1,1):
                box(x+.049*s,-.139,z+.158,.027,.041,.061,17)


def tools():
    box(0,0,.054,.726,.594,.108,17)
    box(0,0,.765,.28,.214,1.435,23)
    box(0,0,1.397,.927,.247,.337,22)
    for i in range(4):
        x=(i-1.5)*.217
        h=.644+.101*(i%3)
        rod((x,-.155,1.34),(x,-.188,h),.018,16,6)
        rod((x,-.194,h+.066),(x,-.194,h-.178),.044,25+i%2,8)
        rod((x-.079,-.194,h-.163),(x+.079,-.194,h-.163),.023,20,6)
    box(0,-.131,1.464,.674,.047,.08,24)


items={
    grind:("Capped grind box","ledge skate",(2.511,.432,.683),(-2.293,-1.822,0,0)),
    quarter:("Quarter pipe","curved concrete",None,(-2.274,1.714,0,0)),
    rail:("Five stair rail","stair handrail",None,(1.941,1.671,0,0)),
    wedge:("Launch wedge","inclined bank",None,(2.093,-1.444,0,0)),
    helmets:("Helmet station","safety shelf",(1.716,1.594,.468),(-4.817,1.768,0,0)),
    tools:("Board service","skate tools",(.679,1.451,.334),(-4.41,-.733,0,0)),
}
def block(y,d,w,h):
    return proxy(0,h/2,-y,w,h,d)
proxies={
    "quarter":[block((j+.5)*.08-1.115,.08,2.694,curve((j+.5)*.08)) for j in range(19)]+[block(.76,.71,2.694,1.538)],
    "rail":[block(.337*(j-2),.337,1.878,.135*(j+1)) for j in range(5)],
    "wedge":[block((j+.5)*.206-1.27,.206,2.132,.022+.0585*(j+.5)) for j in range(10)]+[block(1.03,.48,2.132,.607)],
}
route=[(0,3.12),(0,-2.746)]
