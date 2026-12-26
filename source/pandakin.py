"""Cozy Panda Family. Six static poses for the bamboo refuge."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 d95241 f6a035 938391".split())
theme=["cozy","bamboo","panda"]


title="Cozy Panda Family"
category="animal"


def roundel(x,y,z,r,h,c):
    pot(x,y,z-h,[(0,.519*r),(.515*h,.933*r),(1.135*h,r),(1.754*h,.747*r),(2*h,.367*r)],c,9 if r>.24 else 6 if r>.06 else 5)


def face(y,z,r,sleep=False):
    roundel(0,y,z,r,.878*r,23)
    for s in (-1,1):
        roundel(s*.718*r,y,z+.617*r,.325*r,.331*r,16)
        rod((s*.321*r,y-.554*r,z+.113*r),(s*.472*r,y-.909*r,z-.031*r),.257*r,16,8)
        if sleep:
            box(s*.463*r,y-.966*r,z,.253*r,.092*r,.053*r,22)
        else:
            roundel(s*.437*r,y-.982*r,z+.04*r,.074*r,.078*r,23)
    roundel(0,y-.875*r,z-.217*r,.371*r,.267*r,22)
    roundel(0,y-1.17*r,z-.118*r,.131*r,.093*r,16)


def sit():
    roundel(0,0,.437,.473,.437,23)
    face(-.097,1.03,.455)
    for s in (-1,1):
        roundel(s*.346,-.316,.168,.198,.168,16)
        rod((s*.324,-.013,.691),(s*.209,-.566,.585),.151,16,9)
    rod((-.362,-.609,.317),(.462,-.573,1.065),.046,26,8)
    rod((.346,-.577,.954),(.653,-.526,1.01),.061,27,6)


def walk():
    roundel(0,.046,.623,.51,.359,23)
    for s in (-1,1):
        for y in (-.337,.355):
            dy=s*.151 if y<0 else -s*.151
            rod((s*.239,y,.691),(s*.239,y+dy,.151),.172,16,8)
            roundel(s*.239,y+dy-.04,.118,.184,.118,16)
    face(-.477,.746,.391)
    roundel(0,.53,.727,.113,.111,22)


def nap():
    roundel(0,.09,.254,.456,.254,23)
    for s in (-1,1):
        for y in (.364,-.301):
            roundel(s*.355,y,.117,.192,.117,16)
    face(-.399,.282,.311,True)


def climb():
    rod((0,-.183,0),(0,-.183,1.64),.13,19,9)
    rod((0,-.183,1.166),(.473,-.217,1.352),.083,20,7)
    roundel(0,.169,.643,.291,.348,23)
    for s in (-1,1):
        for z in (.432,.821):
            rod((s*.144,.138,z),(s*.137,-.257,z+s*.076),.093,16,8)
    face(-.066,1.093,.308)


def reach():
    roundel(0,0,.606,.368,.477,23)
    for s in (-1,1):
        roundel(s*.198,-.042,.158,.189,.158,16)
        rod((s*.258,0,.885),(s*.549,-.186,1.245+.297*s),.127,16,9)
    face(-.047,1.262,.369)


def play():
    roundel(0,.173,.234,.314,.234,23)
    face(-.045,.532,.278)
    roundel(0,-.472,.222,.221,.222,29)
    pot(0,-.472,.184,[(0,.226),(.074,.228)],30,10)
    for s in (-1,1):
        roundel(s*.235,.327,.113,.127,.113,16)
        rod((s*.222,.038,.353),(s*.176,-.437,.312),.107,16,8)


items={
    sit:("Bamboo eater","held shoot",(.944,1.326,.888),(-3.127,1.782,0,0)),
    walk:("Patrolling panda","long stride",(.941,.959,1.269),(.082,1.867,0,0)),
    nap:("Sleeping cub","eyes closed",(.947,.464,1.078),(3.182,1.725,0,0)),
    climb:("Tree climbing cub","forked trunk",(.61,1.51,.679),(-3.168,-1.628,0,0)),
    reach:("Reaching panda","raised paw",(.742,1.428,.689),(.107,-1.736,0,0)),
    play:("Ball chasing cub","striped ball",(.612,.738,.927),(3.112,-1.811,0,0)),
}
route=[(-5.115,0),(5.134,0)]
