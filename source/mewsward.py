"""Painted Castle Mews. Perch centres at 1.25 metres."""
from source.collision import box as proxy
from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


theme=["painted","falconry","castle"]
title="Painted Castle Mews"
category="structure"


def rest(w):
    box(0,0,1.185,w,.244,.13,20)
    for s in (-1,1):
        box(s*(w/2-.081),0,1.186,.089,.267,.137,27)


def block():
    paint(0,0,0,[(0,.444),(.113,.441),(.231,.244)],[(17,18),(27,)],10)
    paint(0,0,.222,[(0,.219),(.763,.106),(.902,.196)],[(24,25),(27,)],8)
    rest(.793)


def rail():
    for s in (-1,1):
        box(s*.739,0,.064,.321,.856,.128,20)
        box(s*.739,0,.628,.137,.161,1.092,21)
        for y in (-.32,.32):
            rod((s*.739,y,.101),(s*.739,0,.606),.073,22,5)
    rest(1.885)
    box(0,0,.515,1.448,.099,.124,25)


def shelter():
    box(0,.256,.099,2.646,1.884,.198,18)
    for s in (-1,1):
        box(s*1.17,.519,1.71,.138,.155,3.049,20)
        box(s*1.17,.224,1.059,.142,.681,.169,22)
        box(s*1.17,.519,2.598,.289,.307,.206,27)
    rest(2.458)
    for i in range(6):
        if i==5:
            box(0,.291,2.782+.116*i,2.753,.326,.164,24)
        for s in (-1,1):
            box(0,.291+s*(1.019-i*.182),2.782+.116*i,2.768,.244,.166,25 if i%2 else 24)
    box(0,.291,3.498,2.884,.192,.167,27)


def yard():
    paint(0,0,0,[(0,.984),(.223,1.116),(.345,1.095)],[(17,18),(22,)],12)
    pot(0,0,.337,[(0,.965),(.028,.965)],26,12)
    pot(0,0,.354,[(0,.199),(.781,.167)],18,8)
    rest(1.16)
    for i in range(8):
        a=i*pi/4
        pot(cos(a)*.977,sin(a)*.977,.317,[(0,.103),(.112,.107)],27,6)


def screen():
    box(0,.503,.088,2.358,1.443,.176,20)
    for s in (-1,1):
        box(s*.985,.897,1.404,.167,.144,2.613,21)
        box(s*.985,.418,1.069,.126,1.071,.143,21)
    rest(2.161)
    box(0,.901,2.656,2.361,.189,.144,27)
    for i in range(5):
        x=(i-2)*.356
        box(x,.903,1.662,.335,.059,1.961,28 if i%2 else 29)
        box(x,.866,.836,.336,.026,.112,27)
        rod((x,.885,2.103),(x,.823,2.103),.126,23,4)


def rack():
    box(0,0,.355,1.417,.748,.71,21)
    box(0,0,.736,1.465,.811,.094,22)
    for i in range(3):
        x=(i-1)*.43
        box(x,-.377,.408,.392,.04,.46,20)
        box(x,-.412,.483,.136,.046,.041,27)
        if i:
            box(x,0,.955,.147,.149,.399,24)
    rest(1.369)
    paint(0,0,.781,[(0,.146),(.115,.154),(.24,.086)],[(29,28),(29,)],8)
    pot(0,0,1.011,[(0,.044),(.058,.038)],27,6)


items={
    block:("Jade block perch","column rest",(.476,1.25,.463),(-3.363,2.261,0,0)),
    rail:("Braced flight rail","practice line",(1.673,1.25,.323),(0,2.261,0,0)),
    shelter:("Covered roost","roofed perch",None,(3.363,2.261,0,0)),
    yard:("Bathing court","pool perch",None,(-3.363,-2.261,0,0)),
    screen:("Banner station","cloth screen",None,(0,-2.261,0,0)),
    rack:("Hood locker","perch supplies",(1.413,1.25,.734),(3.363,-2.261,0,0)),
}
proxies={
    "shelter":[proxy(0,.099,-.256,2.646,.198,1.884),proxy(0,1.185,0,2.458,.13,.244),proxy(0,3.011,-.291,2.768,.615,2.161)]+[proxy(s*1.17,1.462,-.519,.138,2.556,.155) for s in (-1,1)],
    "yard":[proxy(0,.182,0,1.946,.364,1.946),proxy(0,.746,0,.384,.764,.384),proxy(0,1.185,0,1.16,.13,.244)],
    "screen":[proxy(0,.088,-.503,2.358,.176,1.443),proxy(0,1.185,0,2.161,.13,.244),proxy(0,1.466,-.897,2.173,2.522,.172)],
}
route=[(-5.429,0),(5.474,0)]
