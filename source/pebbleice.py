"""Antarctic Rookery Terrain. Layered marine ice and exposed stone."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("16233d 293750 435572 617a96 95b1c3 c6dde0 eff9f5 fff3d4 ffb93b f37b36 b24c40 684859 3183ad 58bcd1 8ee3e1 386077".split())
theme=["antarctic","wildlife","ocean"]
category="structure"
title="Antarctic Rookery Terrain"


def drift(x,y,z,w,d,h,c):
    loft([[(x+w*r*cos(i*pi/4),y+d*r*sin(i*pi/4),z+t*h) for i in range(8)] for r,t in [(.954,0),(1,.716),(.862,1)]],c)


def nest():
    drift(0,0,0,.658,.596,.063,18)
    for i in range(14):
        a=i*pi/7
        drift(.534*cos(a),.457*sin(a),.021,.148,.142,.116+.031*(i%3),17+i%4)
    for s in (-1,1):
        pot(.123*s,0,.059,[(0,.036),(.117,.104),(.219,.081),(.284,.036)],23,7)


def floe():
    drift(0,0,0,1.76,1.316,.349,28)
    drift(0,0,.297,1.729,1.319,.226,30)
    drift(0,0,.497,1.717,1.292,.131,22)


def ramp():
    for z,h,c in [(0,.377,28),(.37,.162,29),(.525,.091,22)]:
        loft([[(x,y,t) for x,y,t in [(-1.182,-1.808,k*.148),(1.182,-1.808,k*.148),(1.182,1.808,k),(-1.182,1.808,k)]] for k in (z,z+h)],c)


def ridge():
    drift(0,0,0,1.718,.651,.369,28)
    for i in range(5):
        x=.608*(i-2)
        h=(.967,1.811,1.459,2.166,.915)[i]
        loft([[(x+u*r+.126*t,v*r,.184+h*t) for u,v in [(-.353,-.358),(.322,-.437),(.416,.357),(-.333,.398)]] for r,t in [(1,0),(.84,.72),(.48,1)]],28+i%3)
        drift(x+.117,0,h+.172,.211,.236,.099,22)


def stack():
    for i,(w,d,h) in enumerate([(1.031,.871,.453),(.783,.727,.753),(.657,.548,1.048),(.481,.461,1.328)]):
        base=[0,.41,.729,1.029][i]
        drift(.069*(-1)**i,0,base,w,d,h-base,17+i)
    drift(-.042,0,1.31,.517,.472,.168,22)


def pool():
    drift(0,0,0,1.607,1.309,.156,31)
    for i in range(12):
        a=i*pi/6
        x,y=1.375*cos(a),1.036*sin(a)
        drift(x,y,.053,.492,.39,.243+.094*(i%2),29+i%2)
        drift(x,y,.269+.094*(i%2),.422,.357,.076,22)


items={
    nest:("Pebble nest","paired eggs",None,(-4.158,2.214,0,0)),
    floe:("Drifting floe","snow crust",(2.705,.628,1.979),(.092,2.542,0,0)),
    ramp:("Ice landing ramp","shore slope",None,(4.732,3.129,0,0)),
    ridge:("Pressure ridge","sheared blue ice",(3.034,1.451,.983),(-4.064,-2.371,0,0)),
    stack:("Basalt lookout","snow cap",(1.439,1.318,1.264),(.135,-2.611,0,0)),
    pool:("Brine pool","ice rim",None,(4.366,-2.856,0,0)),
}
proxies={"ramp":[proxy(0,h/2,-1.582+i*.452,2.364,h,.452) for i in range(8) for h in [.091+.525*(i+.5)/8]]}
route=[(-6.137,0),(6.291,0)]
