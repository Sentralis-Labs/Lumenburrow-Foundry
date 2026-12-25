"""Cloudmedusa. Jellyfish ferry with a walk-in passenger well."""
title="Cloudmedusa   /   Sky ferry"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("392646 653d67 87549a d2679c ffad9e ffe0b7 193b59 206682 339fac 86e3cd b76144 ebb85e".split())
category="structure"


def envelope():
    pot(0,0,.286,[(0,2.639),(.491,3.075),(1.264,2.815),(1.967,2.122),(2.378,1.117),(2.461,.404)],18,12)
    for i in range(12):
        a=i*pi/6
        x,y=cos(a),sin(a)
        pot(2.56*x,2.56*y,0,[(0,.216),(.371,.756),(.762,.752),(.995,.279)],19+i%2,6)
        path=[(3.041,.739),(2.809,1.534),(2.106,2.24),(1.114,2.648),(.373,2.747)]
        for (r,h),(s,k) in zip(path,path[1:]):
            rod((x*r,y*r,h),(x*s,y*s,k),.083,20,4)
    pot(0,0,2.671,[(0,.441),(.296,.342),(.566,.072)],25,10)


def tendrils():
    for i in range(8):
        a=i*pi/4+pi/8
        def position(j):
            r=1.601+j*.106+.289*sin(j*pi/4)
            t=a+.169*sin(j*pi/4)
            return r*cos(t),r*sin(t),.102+.431*j
        for j in range(8):
            rod(position(j),position(j+1),.101,24 if i%2 else 19,4)
        x,y,z=position(0)
        pot(x,y,0,[(0,.082),(.211,.144),(.336,.068)],25,6)
    for s in [-1,1]:
        for t in [-1,1]:
            rod((s*1.636,t*1.087,.089),(s*1.789,t*1.631,3.571),.079,27,6)


def basket():
    box(0,0,.161,3.661,2.561,.322,22)
    for i in range(11):
        box((i-5)*.326,0,.326,.319,2.454,.068,26)
    for s in [-1,1]:
        x=1.731*s
        box(x,0,.681,.166,2.471,.888,23)
        box(x,0,1.124,.214,2.575,.164,27)
        box(1.162*s,-1.17,.671,1.128,.157,.909,23)
        box(1.162*s,-1.17,1.124,1.146,.197,.126,27)
        for j in range(3):
            x=s*(.797+j*.371)
            rod((x,-1.215,.748),(x,-1.309,.748),.134,25,8)
    box(0,1.176,.671,3.31,.161,.944,23)
    box(0,1.176,1.124,3.618,.213,.144,27)


def cabin():
    box(0,0,.48,1.37,.981,.96,22)
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.638,t*.431,1.401,.112,.121,1.103,27)
        box(s*.633,0,1.421,.076,.824,.806,24)
    box(0,-.43,1.419,1.19,.098,.806,25)
    box(0,-.502,1.432,.085,.092,.986,27)
    box(0,0,1.957,1.52,1.138,.188,17)
    pot(0,0,2.042,[(0,.216),(.199,.154),(.259,.074)],20,8)


def fan():
    rod((0,-.511,.973),(0,.421,.973),.219,22,10)
    for i in range(12):
        a,b=i*pi/6,(i+1)*pi/6
        rod((.913*cos(a),0,.973+.913*sin(a)),(.913*cos(b),0,.973+.913*sin(b)),.061,27,5)
        if i%2==0:
            loft([[(r*cos(a+t),y,.973+r*sin(a+t)) for r,t in [(.118,0),(.756,.096),(.879,.428),(.341,.293)]] for y in [-.046,.046]][::-1],24 if i%4 else 25)
            rod((0,.162,.973),(.914*cos(a),0,.973+.914*sin(a)),.031,16,5)
    box(0,0,.051,.441,.194,.102,22)


def skids():
    for s in [-1,1]:
        box(s*1.422,0,.114,.342,2.696,.228,16)
        for t in [-1,1]:
            rod((s*1.426,t*.917,.152),(s*1.064,t*.741,.791),.137,27,8)
            box(s*1.072,t*.746,.757,.381,.421,.206,22)
            rod((s*1.422,t*1.264,.122),(s*1.422,t*1.628,.381),.113,26,7)


items={
    skids:("Landing skids","gold struts",None,(0,0,0,0)),
    basket:("Boarding basket","passenger well",None,(0,0,.86,0)),
    tendrils:("Trailing ribbons","rigging",None,(0,0,1.716,0)),
    envelope:("Medusa bell","air bladder",None,(0,0,4.846,0)),
    cabin:("Pilot house","window pod",(1.39,1.976,.847),(0,1.695,1.076,0)),
    fan:("Steering fan","ring propeller",None,(0,2.635,1.087,0)),
}
proxies={"basket":[proxy(0,.18,0,3.66,.36,2.56),proxy(0,.75,-1.177,3.312,.763,.171)]
    +[proxy(1.735*s,.753,0,.181,.766,2.526) for s in [-1,1]]
    +[proxy(1.125*s,.753,1.172,1.052,.766,.153) for s in [-1,1]]}
route_height=2.144
route=[(0,2.491),(0,-.642)]
