from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","arena","laser"]


def globe(x,y,z,r,c,n=8):
    pot(x,y,z-r,[(0,r*.23),(.433*r,r*.829),(r,r),(r*1.673,r*.748),(2*r,r*.241)],c,n)



title="Retro Laser Tag Players"
category="animal"


def player(c,h,stride,spread,right,left,role):
    for s,arm in [(1,right),(-1,left)]:
        x,y=s*spread,s*stride
        box(x,y-.045,.089,.207,.349,.178,16)
        box(x,y-.148,.154,.212,.152,.067,c)
        knee=(s*.158,y*.623-.126,h*.537)
        rod((x,y,.136),knee,.089,18,7)
        rod(knee,(s*.094,0,h),.103,17,7)
        globe(*knee,.106,c,5)
        elbow=(s*.353,arm[1]*.542,h+.289)
        rod((s*.182,0,h+.391),elbow,.084,18,7)
        rod(elbow,arm,.071,c,7)
        globe(*arm,.088,17,6)
    pot(0,0,h-.073,[(0,.186),(.43,.249),(.558,.125)],18,8)
    box(0,-.186,h+.265,.32,.106,.327,16)
    for i in range(3):box(0,-.24,h+.18+i*.086,.218-.049*i,.023,.034,c)
    globe(0,0,h+.708,.241,19,9)
    box(0,-.19,h+.715,.41,.157,.155,16)
    box(0,-.264,h+.714,.32,.032,.067,c)
    if role in ("scout","pair","guard"):
        for x,y,z in ([right,left] if role=="pair" else [right]):
            box(x,y-.112,z+.053,.147,.353,.138,17)
            rod((x,y-.279,z+.053),(x,y-.374,z+.053),.069,c,8)
    if role=="guard":
        box(left[0],left[1]-.102,left[2],.508,.076,.771,22)
        for s in (-1,1):box(left[0]+s*.199,left[1]-.143,left[2],.034,.029,.684,c)
    if role=="relay":
        x,y,z=right
        rod((x,y,z-.212),(x,y,z+.834),.031,31,7)
        box(x+.188,y,z+.686,.388,.044,.31,c)
    if role=="ref":
        for s in (-1,1):
            box(s*.145,-.193,h+.281,.043,.113,.321,26)
        box(left[0],left[1]-.089,left[2]+.098,.137,.066,.204,27)
    if role=="tech":
        box(0,.215,h+.254,.422,.291,.453,22)
        rod((.149,.253,h+.446),(.149,.253,h+1.029),.021,c,6)
        box(right[0],right[1]-.105,right[2],.274,.078,.286,17)
        box(right[0],right[1]-.148,right[2],.237,.034,.214,c)


def scout():
    player(24,.831,-.253,.211,(.196,-.501,1.242),(-.418,.158,.879),"scout")


def pair():
    player(29,.791,.044,.294,(.383,-.393,1.284),(-.383,-.393,1.284),"pair")


def guard():
    player(27,.683,.173,.257,(.313,-.376,.888),(-.31,-.443,.982),"guard")


def relay():
    player(25,.916,-.138,.16,(.45,-.217,1.415),(-.413,-.23,1.172),"relay")


def ref():
    player(28,.943,.013,.183,(.632,-.042,1.289),(-.418,-.214,1.621),"ref")


def tech():
    player(21,.864,-.081,.163,(.273,-.392,1.202),(-.126,-.389,1.117),"tech")


items={
    scout:("Blue runner","scout",(.542,1.671,.633),(-2.171,1.941,0,0)),
    pair:("Twin tagger","duelist",(.722,1.604,.476),(0,1.941,0,0)),
    guard:("Amber shield","guard",(.696,1.507,.637),(2.171,1.941,0,0)),
    relay:("Relay carrier","flag",(.51,1.751,.549),(-2.171,-1.941,0,0)),
    ref:("Round official","referee",(.552,1.81,.413),(0,-1.941,0,0)),
    tech:("Field technician","tablet",(.499,1.72,.642),(2.171,-1.941,0,0)),
}
route=[(-3.619,0),(3.614,0)]
