"""Barterhall. Three metre covered market bays."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
palette.extend("46313c 623338 813d3b 9c4942 b95e41 d88850 eec276 ffe4a7 267171 409389 5b422f 856044".split())
category="structure"
theme=["medieval","market"]
title="Barterhall   /   Market arcade"
sides=(-1,1)


def posts():
    for s in sides:
        for t in sides:
            x,y=1.343*s,1.343*t
            box(x,y,.171,.287,.287,.342,16)
            box(x,y,1.549,.157,.157,2.672,17)
            rod((x,y,2.044),(.687*s,y,2.733),.083,18)
            box(x,y,2.591,.214,.216,.143,21)
        box(0,s*1.343,2.703,3,.173,.156,17)


def straight():
    posts()
    for s in sides:
        for j in range(6):
            y=j*.25
            loft([[(x*s,t*s,3.62-.521*t+h) for x,t in
                   [(-1.5,y),(1.5,y),(1.5,y+.25),(-1.5,y+.25)]]
                  for h in (0,.148)],19+j%2)
    for s in sides:
        loft([[(x,y,z) for x,y in [(1.437*s,-d*s),(1.499*s,-d*s),(1.499*s,d*s),(1.437*s,d*s)]]
              for d,z in [(1.492,2.789),(.043,3.643)]],21)
    box(0,0,3.752,3,.193,.103,18)


def corner():
    posts()
    loft([[(s*w,t*w,z) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for w,z in [(1.5,2.84),(1.5,2.989),(.183,3.978)]],19)
    for s in sides:
        for t in sides:
            rod((1.431*s,1.431*t,2.984),(.11*s,.11*t,4.011),.069,21,5)
    pot(0,0,3.942,[(0,.194),(.146,.187),(.431,.021)],22,8)


def truss():
    box(0,0,.104,.176,2.664,.208,17)
    for s in sides:
        rod((0,0,.938),(0,1.308*s,.106),.086,18)
    box(0,0,.512,.141,.146,1.024,17)
    box(0,0,.203,.227,.371,.331,21)


def shutter():
    for s in sides:
        box(s*1.071,0,1.211,.139,.17,2.422,17)
    for j in range(12):
        box((j-5.5)*.167,0,1.236,.161,.092,2.289,27-j%2)
    for z in (.392,1.19,2.049):
        box(0,-.043,z,2.1,.103,.131,18)
    box(0,-.121,1.189,.212,.078,.27,16)
    pot(0,-.148,1.074,[(0,.069),(.133,.069)],22,6)


def desk():
    box(0,0,.493,1.987,.628,.986,18)
    for j in range(7):
        box((j-3)*.269,-.331,.512,.251,.083,.777,24+j%2)
    box(0,0,1.029,2.156,.824,.127,20)
    for x in (-.533,-.36,-.187):
        for j in range(4+int(abs(x)*9)):
            pot(x,-.103,1.092+.022*j,[(0,.071),(.021,.071)],22,7)
    box(.437,0,1.119,.499,.376,.056,27)
    box(.437,0,1.152,.463,.342,.031,23)


def endwall():
    box(0,0,1.363,.134,2.524,2.726,23)
    for j in range(5):
        box(0,(j-2)*.604,1.347,.176,.101,2.694,18)
    for h in (.11,1.182,2.583):
        box(0,0,h,.194,2.531,.133,17)
    for s in sides:
        rod((0,0,1.214),(0,1.231*s,2.581),.129,19)


items={
    straight:("Gabled stall","roof posts",None,(-1.5,0,0,0)),
    corner:("Hipped bay","corner roof",None,(1.5,0,0,0)),
    truss:("Tie truss","king post",None,(-1.59,0,2.62,0)),
    shutter:("Plank shutter","latch boards",(2.196,2.421,.186),(-1.5,1.342,0,0)),
    desk:("Counting counter","ledger coins",(2.062,1.089,.768),(1.507,.893,0,0)),
    endwall:("End partition","timber infill",(.186,2.703,2.495),(-2.843,0,0,0)),
}
def supports():
    return [proxy(s*1.343,1.392,t*1.343,.237,2.784,.237) for s in sides for t in sides]+[proxy(0,3.091,0,3,.516,3)]
proxies={"straight":supports(),"corner":supports()}
route=[(-2.269,.192),(2.728,.192)]
