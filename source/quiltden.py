from source.mesh import box,pot,rod,loft,palette
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","hedgehog","quilting"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)



palette.extend("863646 c34560 f3949c 99cfc1 33787b 576790".split())


def spool(x,y,z,r,h,c):
    pot(x,y,z,[(0,r),(.112*h,r),(.145*h,r*.54),(.859*h,r*.54),(.901*h,r),(h,r)],21,7)
    pot(x,y,z+.11*h,[(0,r*.851),(.793*h,r*.851)],c,8)


title="Cozy Hedgehog Sewing Den"
category="furniture"


def frame():
    for s in (-1,1):
        box(s*.451,0,.057,.108,.549,.114,19)
        box(s*.451,0,.41,.092,.102,.82,20)
    for z in (.256,.751):rod((-.54,0,z),(.54,0,z),.057,19,7)
    for i in range(5):
        for j in range(3):
            box((i-2)*.151,0,.341+j*.163,.152,.051,.165,(33,35,22,37)[(i+j*3)%4])


def stool():
    for j in range(4):
        a=pi/4+j*pi/2
        pot(.191*cos(a),.191*sin(a),0,[(0,.048),(.197,.071)],19,6)
    pot(0,0,.173,[(0,.282),(.065,.31)],20,9)
    bun(0,0,.295,.324,.107,33,10)
    for j in range(6):
        a=pi*j/3
        rod((.281*cos(a),.281*sin(a),.246),(.27*cos(a),.27*sin(a),.336),.016,22,5)
    bun(0,0,.396,.054,.036,21)


def shelf():
    for s in (-1,1):box(s*.352,0,.349,.065,.298,.698,19)
    for j in range(2):
        z=.044+.319*j
        box(0,0,z,.697,.287,.074,20)
        for i in range(3):spool(.208*(i-1),0,z+.03,.089,.218,(33,36,37,34,25,30)[i+j*3])


def desk():
    for s in (-1,1):box(.381*s,0,.222,.118,.523,.444,19)
    box(0,0,.445,1.037,.611,.081,20)
    box(-.097,0,.508,.706,.434,.051,36)
    for j in range(9):
        box(.093*j-.381,-.173,.538,.014,.066+.051*(j%2),.012,22)
    spool(.379,.107,.477,.106,.217,33)


def basket():
    pot(0,0,0,[(0,.244),(.221,.331),(.281,.316)],20,10)
    pot(0,0,.207,[(0,.344),(.051,.346)],21,10)
    for i in range(4):
        a=pi*i/2
        bun(.155*cos(a),.155*sin(a),.293,.125,.114,33+i)
    for i in range(8):
        def p(j):return (.294*cos(pi*j/8),0,.237+.394*sin(pi*j/8))
        rod(p(i),p(i+1),.031,19,5)


def press():
    box(0,0,.063,.624,.563,.126,19)
    box(0,.224,.31,.211,.119,.62,20)
    box(0,0,.58,.211,.543,.103,20)
    pot(0,-.051,.125,[(0,.218),(.081,.209),(.119,.053),(.594,.052)],31,8)
    box(0,-.051,.683,.512,.06,.065,18)
    for s in (-1,1):bun(s*.234,-.051,.682,.058,.058,33)


items={
    frame:("Patchwork frame","frame",(1.01,.81,.325),(-1.56,1.377,0,0)),
    stool:("Pincushion stool","stool",(.55,.394,.55),(0,1.377,0,0)),
    shelf:("Thread library","shelf",(.766,.685,.293),(1.56,1.377,0,0)),
    desk:("Cutting mat table","desk",(1.019,.513,.596),(-1.56,-1.377,0,0)),
    basket:("Scrap yarn carrier","basket",(.585,.516,.58),(0,-1.377,0,0)),
    press:("Fabric press","press",(.609,.688,.539),(1.56,-1.377,0,0)),
}
route=[(-2.525,0),(2.525,0)]
