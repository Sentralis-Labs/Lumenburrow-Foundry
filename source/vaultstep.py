"""Vaultstep. Urban obstacle course."""
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import cos,sin,pi
category="structure"
theme=["modern","urban"]
title="Vaultstep   /   Parkour yard"
palette.extend("242336 424357 657483 a8bcc2 e4e4d6 92574a c08054 eab875 f7daae 245361 3e8b89 dd604e".split())


def vault():
    for j in range(3):
        w,d=1.748-.084*j,.948-.087*j
        loft([[(s*(w-k*.042)/2,t*(d-k*.043)/2,.321*j+k*.317) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]] for k in [0,1]],18+j)
        for s in (-1,1):
            box(.517*s,-d*.495,.17+j*.321,.236,.036,.062,16)
    box(0,0,1.032,1.572,.797,.148,27)
    box(0,-.411,1.038,.723,.04,.046,20)


def stride():
    for j in range(5):
        h=.219+.111*(j%3)
        x,y=(j-2)*.752,.259*(-1)**j
        pot(x,y,0,[(0,.291),(.068,.304),(.113,.171),(h,.168)],17,8)
        pot(x,y,h,[(0,.243),(.087,.302),(.121,.294)],26,10)
        pot(x,y,h+.117,[(0,.237),(.018,.227)],23,10)


def bank():
    for s in [-1,1]:
        box(s*.864,0,.107,.206,1.472,.214,17)
        box(s*.864,.62,1.071,.131,.156,2.142,18)
    loft([[(s*.984,y+t*.067,h) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for y,h in [(-.672,0),(-.594,.582),(-.308,1.124),(.518,2.067)]],25)
    box(0,.547,2.086,2.067,.33,.115,27)
    for j in range(4):
        box((j-1.5)*.442,-.706,.324,.239,.051,.086,20)


def bars():
    for s in [-1,1]:
        for t in [-1,1]:
            box(.702*s,1.317*t,.078,.368,.368,.156,17)
            pot(.702*s,1.317*t,.154,[(0,.086),(2.247,.086)],25,8)
        rod((.702*s,-1.419,2.378),(.702*s,1.419,2.378),.091,18,8)
    for i in range(9):
        y=(i-4)*.326
        rod((-.707,y,2.387),(.707,y,2.387),.047,23 if i%2 else 27,8)


def beam():
    for j in [-1,0,1]:
        box(j*1.119,0,.068,.242,.692,.136,17)
        pot(j*1.119,0,.12,[(0,.102),(.433,.084)],18,8)
    box(0,0,.571,2.85,.181,.166,26)
    for j in [-1,1]:
        box(j*1.274,0,.663,.291,.182,.023,23)


def tunnel():
    for s in [-1,1]:
        box(.814*s,0,.554,.173,2.194,1.108,18)
        for t in [-1,1]:
            box(.814*s,1.061*t,.608,.201,.187,1.216,27)
    box(0,0,1.155,1.766,2.187,.15,25)
    for j in range(6):
        box(0,(j-2.5)*.328,1.243,1.543,.151,.038,26)


items={
    vault:("Vault box","stacked horse",(1.64,1.104,.864),(-2.156,-.051,0,0)),
    stride:("Stride posts","stepping pads",None,(-2.37,-1.98,0,0)),
    bank:("Launch bank","wall run",None,(-2.412,1.872,0,0)),
    bars:("Traverse bars","overhead rungs",None,(0,1.446,0,0)),
    beam:("Precision beam","balance strip",(2.842,.651,.183),(2.841,1.607,0,0)),
    tunnel:("Crawl tunnel","low passage",None,(2.881,-1.317,0,0)),
}
proxies={
    "stride":[proxy((i-2)*.752,(.354+.111*(i%3))/2,-.259*(-1)**i,.477,.354+.111*(i%3),.477) for i in range(5)],
    "bank":[proxy(0,.36*i+.18,[.648,.591,.419,.19,-.121,-.436][i],1.959,.359,.403) for i in range(6)],
    "bars":[proxy(.702*s,1.192,1.317*t,.184,2.384,.184) for s in [-1,1] for t in [-1,1]]+[proxy(0,2.382,0,1.594,.163,2.799)],
    "tunnel":[proxy(.814*s,.539,0,.173,1.078,2.194) for s in [-1,1]]+[proxy(0,1.155,0,1.766,.15,2.187)]
}
route=[(0,3.504),(0,-3.594)]
