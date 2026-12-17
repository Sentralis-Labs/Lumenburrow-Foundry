"""Bowhall. Pairs of curved timbers under a tied reed roof."""
title="Bowhall   /   Hazel hamlet"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("392832 593638 704032 975639 b77a49 c89c58 e4bb70 f9e1a3 657450 394d41 8d7567 c8af88 e7d6ad a14a3a 51515d".split())
category="structure"
theme=["medieval","rural"]


def frame():
    for s in [-1,1]:
        box(s*2.13,0,.127,.438,.412,.254,26)
        path=[(2.13,.212),(2.11,1.454),(1.847,2.277),(1.173,3.152),(.066,4.022)]
        for (a,b),(c,d) in zip(path,path[1:]):
            rod((s*a,0,b),(s*c,0,d),.198,18)
        rod((s*1.929,0,2.184),(s*1.09,0,2.751),.123,19)
        for y in [-.158,.158]:
            box(s*1.394,y,2.791,.278,.067,.265,17)
            rod((s*1.394,0,2.791),(s*1.394,y*1.43,2.791),.056,21,7)
    box(0,0,2.791,3.562,.189,.179,19)
    box(0,0,4.057,.302,.292,.181,17)


def ridge():
    box(0,0,.106,.269,2,.212,18)
    for y in [-.746,.746]:
        rod((-.236,y,.107),(.236,y,.107),.062,21,8)
    box(0,0,.241,.176,2,.058,19)


def slope(s,a,b,y0,y1,t,c,offset=0):
    loft([[(s*x,y,2.274-x*.862+h+offset) for x,h in [(a,0),(b,0),(b,t),(a,t)][::s]]
          for y in [y1,y0]],c)


def roof():
    for s in [-1,1]:
        slope(s,0,2.625,-1,1,.221,21)
        for j in range(6):
            slope(s,.436*j,.436*(j+1),-1,1,.065,22-j%2,.22)
        for y in [-.688,.688]:
            slope(s,0,2.625,y-.046,y+.046,.078,18,.263)
        box(2.377*s,0,.127,.148,2,.254,19)
    box(0,0,2.544,.224,2,.142,20)


def vent():
    for s in [-1,1]:
        for a,b in [(-1,-.477),(.477,1)]:slope(s,0,2.625,a,b,.288,21)
        slope(s,.531,2.625,-.477,.477,.288,22)
        box(s*2.377,0,.127,.148,2,.254,19)
        for y in [-.447,.447]:
            box(s*.544,y,2.227,.099,.092,.846,18)
            slope(s,0,2.625,y-.039,y+.039,.056,17,.271)
        slope(s,0,.753,-.627,.627,.174,20,.877)
    box(0,0,3.158,.189,1.322,.141,18)


def gable():
    loft([[(x,y,z) for x,z in [(-2.242,.351),(2.242,.351),(0,2.297)]]
          for y in [.074,-.074]],20)
    for s in [-1,1]:
        loft([[(s*x,y,1.9445-.862*x+h+.351) for x,h in [(0,-.052),(2.2435/.862,-.052),(2.2435/.862,.218),(0,.218)][::s]]
              for y in [.321,-.178]],19)
    for j in range(9):
        box(0,-.073,.447+.198*j,4.207-.447*j,.049,.115,21)
    for i in range(-4,5):
        h=1.894-abs(i)*.377
        box(i*.444,-.109,.351+h/2,.066,.06,h,18)


def entrance():
    for s in [-1,1]:
        box(s*1.562,0,1.197,1.383,.214,2.394,28)
        box(s*.818,0,1.187,.172,.284,2.374,18)
        box(s*1.58,-.093,.161,1.363,.137,.322,26)
        rod((s*1.113,-.136,.355),(s*2.082,-.136,2.276),.084,19)
    box(0,0,2.285,1.662,.234,.226,17)
    box(0,0,2.411,4.523,.265,.123,18)


items={
    frame:("Cruck pair","bowed timber",None,[(0,y,0,0) for y in [-2,0,2]]),
    ridge:("Pegged ridge","joining beam",None,[(0,y,4.1475,0) for y in [-1,1]]),
    roof:("Reed roof","bound straw",None,(0,-1,2.143,0)),
    vent:("Smoke hood","open flue",None,(0,1,2.143,0)),
    gable:("Woven gable","hazel infill",None,[(0,-2.32,2.1215,0),(0,2.32,2.1215,180)]),
    entrance:("Cottage entry","plaster walls",None,[(0,-2.32,0,0),(0,2.32,0,180)]),
}
proxies={
    "frame":[proxy(s*2.012,1.201,0,.491,2.402,.314) for s in [-1,1]]+[proxy(0,2.786,0,3.482,.207,.201)],
    "entrance":[proxy(s*1.49,1.214,0,1.516,2.428,.236) for s in [-1,1]]+[proxy(0,2.32,0,1.456,.295,.241)],
}
route=[(0,4),(0,-4)]
