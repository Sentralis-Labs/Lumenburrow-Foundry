from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","masquerade","ballroom"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)


def lancet(x,y,z,r,h,c,d=.079):
    for s in (-1,1):
        for j in range(6):
            t,u=j*pi/18,(j+1)*pi/18
            def edge(a,k):
                return (x+s*(r*(2*cos(a)-1)+k*(1-a*3/pi)),z+h*sin(a)/sin(pi/3)+k*sin(a))
            points=[edge(t,0),edge(u,0),edge(u,.198*r),edge(t,.198*r)]
            loft([[(a,b,g) for a,g in points[::s]] for b in (y-d,y+d)],c+j%2)


title="Gothic Masquerade Ballroom"
category="structure"


def pillars():
    for s in (-1,1):
        x=1.319*s
        box(x,0,1.72,.362,.411,3.44,18)
        for z in (.168,3.265):box(x,0,z,.36,.557,.332,20)
        for z in (.372,3.043):box(x,0,z,.359,.599,.079,29)
        pot(x,-.201,.394,[(0,.133),(2.613,.133)],19,8)
    box(0,0,3.287,2.346,.356,.306,19)
    box(0,0,3.392,3,.474,.082,29)


def curtain():
    pillars()
    for s in (-1,1):
        for j in range(3):
            x=s*(1.246-.105*j)
            pot(x,-.339,.013,[(0,.135),(1.188,.06),(2.621,.141),(3.154,.131)],25+j,8)
        box(s*1.139,-.35,1.2,.398,.198,.081,29)
        rod((s*1.167,-.326,2.353),(s*.161,-.326,3.188),.173,26,8)
        rod((s*1.167,-.331,2.162),(s*.178,-.331,3.001),.037,29,6)
    rod((0,-.105,3.113),(0,-.572,3.113),.249,29,8)
    rod((0,-.568,3.113),(0,-.609,3.113),.167,31,6)


def mirror():
    pillars()
    box(0,0,1.6,2.342,.198,3.2,17)
    for j in (-1,0,1):
        x=j*.718
        h=2.218-.358*abs(j)
        box(x,-.112,1.54,.616,.099,h,29)
        box(x,-.17,1.54,.545,.04,h-.081,34)
        rod((x-.188,-.194,1.343),(x+.183,-.194,1.762),.036,22,5)
        rod((x-.118,-.194,1.244),(x+.181,-.194,1.567),.012,22,5)
        lancet(x,-.168,1.534+h*.5,.28,.403,28)


def balcony():
    for x in (-1.36,1.36):
        box(x,0,.619,.28,.379,1.238,19)
        pinnacle(x,0,1.218,.136,.385)
    box(0,0,.084,2.615,.349,.168,20)
    box(0,0,1.102,2.636,.39,.123,29)
    for j in range(9):
        pot((j-4)*.268,0,.15,[(0,.091),(.248,.064),(.367,.119),(.62,.051),(.92,.106)],19+j%2,7)


def parquet():
    box(0,0,.047,3,3,.094,17)
    for j in range(6):
        for k in range(6):
            for b in (-1,1):
                u,v=(.125*b,0) if (j+k)%2 else (0,.125*b)
                box(-1.25+.5*j+u,-1.25+.5*k+v,.106,.245 if u else .495,.245 if v else .495,.028,24 if b==1 else 25)


def mosaic():
    box(0,0,.06,3,3,.12,17)
    for j in range(8):
        a=j*pi/4
        rod((.146*cos(a),.146*sin(a),.115),(1.306*cos(a),1.306*sin(a),.115),.011,29,6)
        pot(1.205*cos(a),1.205*sin(a),.106,[(0,.124),(.02,.124)],31,4)
    pot(0,0,.108,[(0,.817),(.016,.817)],29,8)
    pot(0,0,.121,[(0,.766),(.005,.766)],30,8)
    for s in (-1,1):box(0,1.408*s,.118,2.848,.032,.016,29);box(1.408*s,0,.118,.032,2.848,.016,29)
    pot(0,0,.124,[(0,.571),(.004,.571)],29,4)


def niche():
    pillars()
    box(0,0,1.592,2.338,.186,3.184,18)
    lancet(0,-.143,1.578,.87,1.285,19)
    for x in (-.934,.934):box(x,-.149,.799,.175,.17,1.598,19)
    for j in range(-3,4):
        x=.244*j
        h=1.273-.22*abs(j)
        box(x,-.21,.811+h/2,.059,.285,h,29)
        pot(x,-.345,.811+h,[(0,.081),(.113,.081)],23,7)
        pot(x,-.345,.917+h,[(0,.037),(.058,.058),(.187,.012)],28,6)
    box(0,-.21,.746,1.859,.409,.141,29)


items={
    curtain:("Ruby curtain arch","entry",None,(-3,2.45,0,0)),
    mirror:("Gilt mirror gallery","mirror",(3,3.44,.523),(0,2.45,0,0)),
    niche:("Seven candle alcove","alcove",(3,3.44,.633),(3,2.45,0,0)),
    parquet:("Rosewood parquet","parquet",(3,.12,3),(-3,-2.45,0,0)),
    mosaic:("Midnight star mosaic","mosaic",(3,.12,3),(0,-2.45,0,0)),
    balcony:("Balcony balustrade","railing",(3,1.217,.38),(3,-2.45,0,0)),
}
proxies={"curtain":[proxy(s*1.194,1.072,.084,.612,2.144,.759) for s in (-1,1)]+[proxy(0,2.795,.118,3,1.302,.834)]}
route=[(-5.254,0),(5.254,0)]
