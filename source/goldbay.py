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



from source.collision import box as proxy
theme=["painted","medieval","exchange"]


def coin(x,y,z,r):
    rod((x,y+.051,z),(x,y-.061,z),r,27,12)
    rod((x,y-.055,z),(x,y-.075,z),r*.813,23,12)
    rod((x,y-.067,z),(x,y-.088,z),r*.545,27,4)

title="Painted Medieval Counting House"
category="structure"


def frame():
    for x in (-1.35,1.35):
        box(x,0,1.53,.3,.438,3.06,20)
        box(x,0,.231,.298,.56,.462,18)
        box(x,0,2.691,.292,.522,.232,22)
        box(x,-.218,1.491,.137,.036,1.992,21)
        for z in (.525,2.456):box(x,-.221,z,.242,.064,.073,27)
    box(0,0,2.871,2.486,.354,.378,21)
    box(0,-.217,2.94,3,.12,.108,22)
    box(0,-.209,2.77,2.451,.085,.069,27)


def portal():
    frame()
    for s in (-1,1):
        box(s*1.114,0,1.361,.254,.361,2.722,24)
        for k in range(4):
            w=.137*(k+1)
            box(s*(1.004-w*.5),0,2.296+k*.113,w,.371,.121,25+k%2)
    box(0,0,2.659,1.067,.339,.088,25)
    coin(0,-.26,2.791,.246)


def teller():
    frame()
    box(0,0,.498,2.462,.312,.996,24)
    box(0,0,1.044,2.581,.742,.119,22)
    for j in range(9):
        x=(j-4)*.261
        rod((x,0,1.317),(x,0,2.694),.031,27,6)
    for z in (1.368,2.377):
        box(0,0,z,2.497,.111,.088,20)
    for s in (-1,1):
        box(s*.893,0,1.211,.651,.186,.266,21)
        coin(s*.735,-.163,.501,.254)


def treasury():
    frame()
    box(0,0,1.363,2.46,.312,2.726,18)
    box(0,-.166,1.284,1.987,.128,2.568,16)
    for j in range(7):box((j-3)*.265,-.25,1.221,.249,.123,2.442,24+j%2)
    for v in (.323,1.998):
        box(0,-.326,v,1.963,.072,.161,20)
        for x in range(-3,4):box(x*.257,-.362,v,.05,.038,.053,27)
    coin(0,-.346,1.219,.383)
    box(0,-.429,1.172,.068,.027,.173,16)


def mural():
    frame()
    box(0,0,1.359,2.427,.232,2.718,31)
    for s in (-1,1):
        box(s*.944,-.133,1.57,.137,.076,2.147,24)
        rod((s*.749,-.157,1.937),(s*.749,-.157,1.126),.026,20,6)
        pot(s*.749,-.169,1.014,[(0,.075),(.161,.274)],27,9)
    box(0,-.134,1.174,.126,.106,1.542,20)
    box(0,-.146,1.977,1.822,.116,.123,21)
    coin(0,-.23,2.077,.249)
    box(0,-.122,.269,2.462,.117,.529,24)


def floor():
    box(0,0,.051,3,3,.102,16)
    for j in range(7):
        for k in range(7):box((j-3)*3/7,(k-3)*3/7,.106,.421,.421,.028,18 if (j+k)%2 else 31)
    for s in (-1,1):
        box(0,1.332*s,.119,2.688,.041,.008,27)
        box(1.332*s,0,.119,.041,2.688,.008,27)


def ceiling():
    box(0,0,.241,3,3,.094,20)
    for k in range(12):
        box(0,-1.375+.25*k,.298,3,.244,.024,21 if k%3 else 22)
        for s in (-1,1):box(s*1.358,-1.375+.25*k,.307,.041,.041,.012,17)
    for x in (-1.382,0,1.382):box(x,0,.113,.236,3,.226,20)
    for y in (-1.421,-.691,.691,1.421):box(0,y,.154,3,.158,.141,22)
    for x in (-.691,.691):
        for y in (-1,0,1):paint(x,y,.056,[(0,.118),(.091,.193),(.161,.173)],[[27,23],[24,25]],8)


items={
    portal:("Gilt entrance arch","arch",None,(-3,2.52,0,0)),
    teller:("Brass teller grille","grille",(3,3.06,.54),(0,2.52,0,0)),
    treasury:("Closed treasury door","vault",(3,3.06,.731),(3,2.52,0,0)),
    mural:("Balance scale relief","mural",(3,3.06,.721),(-3,-2.52,0,0)),
    floor:("Money changer marble","floor",(3,.12,3),(0,-2.52,0,0)),
    ceiling:("Painted coffer ceiling","ceiling",(3,.31,3),(3,-2.52,0,0)),
}
proxies={"portal":[proxy(s*1.242,1.116,0,.516,2.232,.484) for s in (-1,1)]+[proxy(0,2.647,0,3,.83,.481)]}
route=[(-5.228,0),(5.228,0)]
