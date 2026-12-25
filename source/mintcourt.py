"""Mintcourt. Garden conservatory bays with stylized opaque glazing."""
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
category="structure"
theme=["fantasy","garden"]
title="Mintcourt   /   Conservatory"
palette.extend("293b42 235454 307667 589a78 7db2a1 b4d7ae d8f2cf e9e1b5 c59863 b35a43 d97e4d ffd988".split())
sides=(-1,1)


def frame():
    box(0,0,.232,2,.178,.464,17)
    for s in sides:
        box(.946*s,0,1.412,.108,.141,1.976,18)
    box(0,0,2.333,2,.172,.134,17)
    box(0,0,.471,2,.197,.094,24)
    for j in range(3):
        x=(j-1)*.601
        box(x,0,1.141,.588,.059,1.246,20)
        for s in sides:
            rod((x-.21,s*.037,1.169),(x+.129,s*.037,1.714),.026,22)
    for s in sides:
        box(.301*s,0,1.391,.06,.111,1.81,17)
    box(0,0,1.776,1.81,.134,.063,17)


def wall():
    frame()
    for j in range(3):
        box((j-1)*.601,0,2.012,.582,.061,.452,21)


def vent():
    frame()
    for j in range(4):
        z=1.838+j*.112
        loft([[(x,y,k+z) for y,k in [(-.124,-.067),(.049,.05),(.049,.091),(-.124,-.026)]]
              for x in (-.886,.886)],18+j%2)


def peak():
    for s in sides:
        rod((1.877*s,0,2.395),(0,0,3.194),.077,18)
        box(1.902*s,0,1.2,.212,.194,2.4,17)
    box(0,0,.237,3.78,.169,.474,17)
    box(0,0,2.345,3.78,.152,.11,18)
    for j in range(6):
        x=(j-2.5)*.571
        box(x,0,1.386,.569,.077,1.819,20+j%2)
        box(x-.273,0,1.379,.047,.126,1.824,17)
        box(x,0,2.399+.145*(3-abs(j-2.5)),.049,.081,.294*(3-abs(j-2.5)),18)
    box(0,0,2.764,.079,.078,.847,18)
    rod((0,-.083,2.746),(0,.082,2.746),.267,24,10)
    rod((0,-.091,2.746),(0,.089,2.746),.199,17,10)


def door():
    for s in sides:
        box(1.496*s,0,1.2,.789,.097,2.4,20)
        box(1.106*s,0,1.2,.137,.174,2.4,17)
        box(1.902*s,0,1.2,.212,.194,2.4,17)
        box(1.491*s,0,.237,.788,.154,.474,17)
        rod((1.876*s,0,2.395),(0,0,3.194),.077,18)
        rod((s*.202,0,2.394),(s*.797,0,2.817),.048,24)
    box(0,0,2.299,3.78,.187,.202,17)
    pot(0,0,2.397,[(0,.151),(.266,.181),(.653,.036)],24,8)


def roof():
    for s in sides:
        for j in range(4):
            x=2*j/4
            y=x+.5
            loft([[(s*u,v,z) for u,z in [(x,.8-.4*x),(y,.8-.4*y),(y,.876-.4*y),(x,.876-.4*x)]]
                  for v in ((1,-1) if s>0 else (-1,1))],20+j%2)
        for v in (-.91,0,.91):
            rod((s*1.931,v,.103),(0,v,.871),.065,17)
    box(0,0,.869,.142,2,.132,24)


def bench():
    for s in sides:
        for t in sides:
            box(s*.726,t*.223,.42,.086,.084,.84,17)
    box(0,0,.823,1.64,.592,.103,24)
    for j in range(4):
        x=(j-1.5)*.38
        pot(x,0,.867,[(0,.106),(.237,.16),(.282,.17)],25+j%2,8)
        pot(x,0,1.132,[(0,.138),(.061,.086),(.188+j*.046,.031)],18+j%2,6)


items={
    wall:("Glass bay","fixed panel",(2,2.4,.174),[(-2,-1,0,90),(2,1,0,-90)]),
    vent:("Louver bay","vent slots",(2,2.4,.174),[(-2,1,0,90),(2,-1,0,-90)]),
    roof:("Roof span","ridge battens",(3.991,.883,1.992),[(0,y,2.4,0) for y in sides]),
    peak:("Gable end","medallion",(3.993,2.953,.147),(0,2,0,0)),
    door:("Open entrance","gable doorway",None,(0,-2,0,0)),
    bench:("Staging shelf","plant pots",(1.61,1.144,.573),(-1.478,.231,0,90)),
}
proxies={"door":[proxy(s*1.518,1.098,0,.96,2.196,.162) for s in sides]+[proxy(0,2.612,0,2.053,.826,.162)]}
route_height=.916
route=[(0,3.214),(0,-1.368)]
