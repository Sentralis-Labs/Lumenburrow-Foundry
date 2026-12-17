"""Rosechapel. Abbey herb walk beside the arcade."""
from source.mesh import box,pot,rod,palette
from source.collision import box as proxy
from math import cos,sin,tau
category="structure"
theme=["medieval","garden"]
title="Rosechapel   /   Abbey garden"
palette.extend("44384a 6c5554 9b7d6b bc9880 d5b393 e6c9a6 73413e a25644 bf6c4c 47594c 62744b 99aa5f 7c5090 b277bc a63751 e56864".split())


def herb(x,y,z,n):
    for j in range(n):
        a=j*tau/n
        rod((x,y,z),(x+.125*cos(a),y+.125*sin(a),z+.176+.062*(j%2)),.059,25+j%3,5)


def bed():
    box(0,0,.219,1.993,.894,.438,17)
    for s in (-1,1):
        for i in range(5):
            box((i-2)*.426,s*.441,.265,.422,.132,.53,18+i%3)
        box(s*1.016,0,.266,.107,.792,.532,19)
        for i in range(4):
            herb((i-1.5)*.479,s*.201,.429,6)


def lavender():
    pot(0,0,0,[(0,.224),(.188,.299),(.329,.134)],25,7)
    for j in range(13):
        a=j*2.4
        x,y=.095*j**.5*cos(a),.095*j**.5*sin(a)
        h=.748-j*.023
        rod((0,0,.107),(x,y,h),.017,26,5)
        pot(x,y,h-.042,[(0,.037),(.111,.052),(.188,.009)],28+j%2,5)


def seedlings():
    box(0,0,.047,1.089,.693,.094,17)
    for j in range(6):
        x=(j%3-1)*.345
        y=(j//3-.5)*.341
        pot(x,y,.091,[(0,.096),(.187,.145),(.203,.159),(.248,.159)],23+j%2,8)
        pot(x,y,.336,[(0,.132),(.014,.131)],17,8)
        herb(x,y,.347,4)


def fountain():
    pot(0,0,0,[(0,.869),(.196,.822),(.421,.94)],18,12)
    pot(0,0,.418,[(0,.797),(.018,.799)],11,12)
    pot(0,0,.426,[(0,.253),(.339,.142),(.501,.543),(.582,.557)],20,10)
    pot(0,0,1.006,[(0,.458),(.014,.459)],12,10)
    pot(0,0,1.017,[(0,.142),(.32,.079),(.436,.163),(.572,.016)],19,8)
    for j in range(6):
        a=j*tau/6
        x,y=cos(a),sin(a)
        rod((x*.428,y*.428,1.017),(x*.579,y*.579,1.001),.037,12,6)
        rod((x*.579,y*.579,1.001),(x*.645,y*.645,.436),.025,12,6)


def roses():
    for s in (-1,1):
        box(.976*s,0,.151,.369,.455,.302,19)
        box(.976*s,0,1.212,.117,.133,2.294,25)
        rod((s*.976,0,2.301),(0,0,2.776),.111,25,5)
        for j in range(7):
            x=s*(.986+.121*sin(j*2))
            z=.436+j*.286
            rod((s*.976,0,z-.133),(x,-.128,z),.141,26,5)
            rod((x,-.112,z),(x,-.238,z),.115,30+j%2,6)
            rod((x,-.231,z),(x,-.279,z),.047,24,5)
        for k in range(4):
            x=s*(k+.5)*.243
            z=2.777-abs(x)*.477
            rod((x,0,z),(x,-.122,z),.158,27,6)
            rod((x,-.12,z),(x,-.223,z),.112,30,6)


def trough():
    box(0,0,.139,1.766,.691,.278,18)
    for s in (-1,1):
        box(.842*s,0,.386,.131,.683,.334,20)
        box(0,.289*s,.386,1.579,.115,.334,19)
    box(0,0,.349,1.571,.486,.148,11)
    for i in range(3):
        box(.472*i-.541,.076*(-1)**i,.426,.219,.035,.009,12)


items={
    bed:("Physic bed","garden herbs",(2.095,.601,.977),(-2.155,.476,0,0)),
    lavender:("Lavender bush","purple flowers",None,(-1.343,-.846,0,0)),
    seedlings:("Seedling flat","pots tray",(1.065,.495,.643),(-2.632,-.742,0,0)),
    fountain:("Cloister fountain","water tiers",(1.502,.73,1.512),(2.096,.791,0,0)),
    roses:("Rose arch","flower gate",None,(0,-1.785,0,0)),
    trough:("Water trough","stone basin",(1.798,.549,.685),(2.551,-.911,0,0)),
}
proxies={"roses":[proxy(s*.976,1.171,0,.376,2.342,.454) for s in (-1,1)]}
route=[(0,2.675),(0,-1.793)]
