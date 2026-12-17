"""Hartmere. Living root gateway and stag memorial."""
from math import sin,cos,tau
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
category="structure"
theme=["forest","fantasy"]
title="Hartmere   /   Stag grove"
palette.extend("2f3348 484c5b 73687a 988994 463034 6c4040 995542 255653 4a7754 91b155 ecc979 ff9b52 3d9591 7bf0be".split())
sides=(-1,1)


def bower():
    for s in sides:
        pot(s*1.289,0,0,[(0,.441),(.416,.269),(.879,.152)],20,8)
        for j in range(3):
            def point(i):
                a=j*tau/3+i*.997
                t=i/12
                return (s*(1.289*(1-t**4)+.133*sin(a)),.167*cos(a),.114+3.042*(1-(1-t)**1.26))
            for i in range(12):
                rod(point(i),point(i+1),.109,20+j,4)
        for k in range(4):
            pot(s*(.219+k*.337),0,2.976-.064*k*k,[(0,.099),(.139,.276),(.349,.126)],24+k%2,6)


def pool():
    pot(0,0,0,[(0,.971),(.214,1.078),(.372,.987)],17,10)
    pot(0,0,.368,[(0,.857),(.027,.826)],28,10)
    for i in range(10):
        a=i*tau/10
        pot(.93*cos(a),.93*sin(a),.322,[(0,.244),(.163,.221),(.213,.131)],18+i%2,6)
        rod((.433*cos(a),.433*sin(a),.398),(.433*cos(a+.54),.433*sin(a+.54),.398),.018,29)
    for s in sides:
        rod((.288*s,0,.396),(0,.244,.396),.027,29)
        rod((.288*s,0,.396),(0,-.244,.396),.027,29)


def hart():
    pot(0,0,0,[(0,.503),(.211,.448),(1.332,.261),(1.621,.176)],17,7)
    rod((0,-.121,1.294),(0,-.528,.97),.214,19,7)
    rod((0,-.511,.967),(0,-.611,.893),.136,16,6)
    for s in sides:
        rod((s*.086,-.217,1.314),(s*.422,-.217,1.566),.081,18,6)
        pot(s*.143,-.38,1.173,[(0,.047),(.082,.041)],29,6)
        rod((s*.139,0,1.464),(s*.654,0,1.993),.069,26,6)
        rod((s*.636,0,1.963),(s*.712,0,2.366),.051,26,5)
        for i in range(3):
            x=.213+.15*i
            rod((s*x,0,1.479+x-.135),(s*(x-.068),0,1.861+x-.127),.042,26,5)


def mound():
    pot(0,0,0,[(0,.693),(.171,.621),(.316,.392)],24,9)
    for i in range(15):
        x=.14*i**.5*cos(i*2.4)
        y=.14*i**.5*sin(i*2.4)
        h=.523+.084*(i%3)
        rod((x,y,.118),(x,y,h),.022,25)
        pot(x,y,h-.044,[(0,.043),(.082,.118),(.151,.084)],26+i%2,5)


def dais():
    pot(0,0,0,[(0,.442),(.188,.462),(.273,.294),(.758,.265),(.891,.528),(1.018,.547)],18,8)
    pot(0,0,1.012,[(0,.551),(.093,.478)],24,8)
    for i in range(9):
        x=.491*cos(i*tau/9)
        y=.491*sin(i*tau/9)
        pot(x,y,.759+.081*(i%3),[(0,.029),(.212-.082*(i%3),.108),(.321-.081*(i%3),.103)],25,6)


def seed():
    pot(0,0,0,[(0,.031),(.326,.216),(.566,.169),(.71,.052)],29,9)
    for i in range(6):
        x=.229*cos(i*tau/6)
        y=.229*sin(i*tau/6)
        rod((0,0,.032),(x,y,.387),.033,20,5)
        rod((x,y,.387),(0,0,.709),.033,21,5)
    pot(0,0,.702,[(0,.076),(.097,.068),(.114,.021),(.616,.023)],22,8)


items={
    bower:("Woven bower","roots arch",None,(0,-1.587,0,0)),
    pool:("Rune pool","water sigil",(1.72,.456,1.752),(2.09,.696,0,0)),
    hart:("Antler stone","stag guardian",(.804,1.601,.902),(-3.711,1.317,0,0)),
    mound:("Sunbell mound","wildflowers",None,(-2.864,-1.431,0,0)),
    dais:("Moss plinth","offering pedestal",(.827,1.089,.844),(-1.643,.466,0,0)),
    seed:("Seed lantern","glow pod",None,(.702,-1.694,1.572,0)),
}
proxies={"bower":[proxy(s*1.254,1.235,0,.533,2.47,.507) for s in sides]}
route=[(0,2.718),(0,-1.717)]
