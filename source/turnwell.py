"""Turnwell. Timber supply channel and a brass waterworks."""
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
from math import tau,cos,sin
category="structure"
theme=["fantasy","medieval"]
title="Turnwell   /   Waterworks"
palette.extend("2d2936 453141 684438 91543d ba7c48 ecaf53 f3d178 245869 328896 72cec2 4b4758 777583".split())
sides=(-1,1)


def pump():
    box(0,0,.156,1.484,.996,.312,26)
    for s in sides:
        box(0,.312*s,1.129,.259,.189,1.89,18)
        box(0,.312*s,1.976,.319,.266,.234,17)
    rod((0,-.597,1.681),(0,.501,1.681),.097,20,10)
    rod((0,-.132,1.681),(0,.139,1.681),.32,21,12)
    for s in sides:
        box(s*.296,0,1.019,.051,.061,1.381,17)
        for j in range(5):
            pot(s*.296,0,.411+.257*j,[(0,.131),(.119,.143)],19,8)
    rod((0,-.531,1.681),(.394,-.531,1.977),.064,20)
    rod((.394,-.5,1.977),(.394,-.806,1.977),.056,17,8)


def wheel():
    for s in sides:
        box(0,s*.431,.117,1.432,.242,.234,27)
        box(0,s*.431,.738,.221,.191,1.431,18)
        for t in sides:
            rod((.54*t,.431*s,.211),(0,.431*s,.946),.086,19)
    rod((0,-.616,1.177),(0,.616,1.177),.132,21,10)
    def point(j,r,y):
        return (r*cos(tau*j/12),y,1.177+r*sin(tau*j/12))
    for j in range(12):
        for s in sides:
            y=s*.209
            rod(point(j,.924,y),point(j+1,.924,y),.078,19,5)
            if j%2==0:
                rod((0,y,1.177),point(j,.924,y),.061,18)
        rod(point(j,.97,-.218),point(j,.97,.218),.126,20,6)
        rod(point(j,.97,-.232),point(j,.97,-.217),.084,17,6)


def gate():
    for s in sides:
        box(s*.594,0,1.022,.172,.366,2.044,18)
        box(s*.594,0,.211,.294,.609,.422,27)
    for j in range(6):
        box(0,0,.104+j*.209,1.062,.168,.208,19)
    box(0,0,1.764,1.427,.282,.18,17)
    pot(0,0,1.229,[(0,.054),(.904,.054)],26,8)
    for i in range(5):
        a=i*tau/5
        rod((0,0,2.086),(.384*cos(a),.384*sin(a),2.086),.041,21,6)
        rod((.384*cos(a),.384*sin(a),2.086),(.384*cos(a),.384*sin(a),2.233),.051,22,6)


def basin():
    box(0,0,.131,1.776,1.268,.262,26)
    for s in sides:
        box(.776*s,0,.499,.224,1.241,.514,27)
        box(0,.551*s,.453,1.402,.166,.466,27)
    box(0,0,.343,1.358,.962,.205,24)
    for j in range(3):
        box(j*.309-.434,.281-.19*j,.447,.434,.036,.011,25)


def flume():
    for s in sides:
        for t in sides:
            box(.773*s,.271*t,.704,.138,.129,1.408,18)
            rod((.774*s,.271*t,.663),(.199*s,.271*t,1.367),.077,19)
        box(0,.359*s,1.579,2.4,.123,.452,19)
        box(.775*s,0,1.203,.154,.921,.191,17)
    box(0,0,1.374,2.4,.666,.146,18)
    box(0,0,1.51,2.4,.608,.153,24)
    box(1.225,0,1.011,.069,.541,1.151,25)


def trough():
    for s in sides:
        box(.804*s,0,.112,.257,.658,.224,27)
        box(0,.229*s,.346,2.112,.1,.299,20)
        box(.924*s,0,.344,.069,.617,.306,17)
    box(0,0,.241,2.112,.417,.083,19)
    for j in range(6):
        box(.206*j-.548,0,.361,.058,.418,.18,18)


items={
    pump:("Chain pump","chain paddles",(1.38,2.061,.937),(-3.146,-.793,0,0)),
    wheel:("Bucket lift","water wheel",(2.109,2.216,1.08),(3.644,1.418,0,0)),
    gate:("Valve gate","sluice boards",(1.371,1.989,.426),(1.315,-.977,0,-4)),
    basin:("Outlet basin","stone cistern",(1.762,.731,1.244),(-1.522,1.418,0,0)),
    flume:("Raised flume","water channel",(2.394,1.79,.832),(-3.371,1.418,0,0)),
    trough:("Return trough","timber baffles",(2.107,.478,.54),(3.416,-1.449,0,4)),
}
route=[(0,2.44),(0,-2.216)]
