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
palette.extend("a62b51 d44766 f7767f ffaca1 ffd1b5 a07161 b98e6d dbb885".split())
theme=["painted","flamingo","lagoon"]


def pool(r,h):
    paint(0,0,0,[(0,.89*r),(.77*h,r),(h,.778*r)],[[37,38,37],[39,38,39]],9)


title="Painted Flamingo Lagoon"
category="vegetation"


def nest():
    pool(.453,.374)
    pot(0,0,.362,[(0,.268),(.016,.257)],37,8)
    paint(0,0,.371,[(0,.067),(.085,.109),(.162,.088),(.241,.024)],[[36],[31,36,31],[31]],8)


def hummock():
    pool(.689,.172)
    for j in range(8):
        a=pi*j/4
        pot(.34*cos(a),.34*sin(a),.113,[(0,.135),(.16+j%3*.103,.037)],24+j%3,5)
    pot(0,0,.139,[(0,.212),(.521,.046)],26,6)


def reeds():
    pool(.514,.159)
    for j in range(5):
        a=j*pi*.4
        x,y=.246*cos(a),.246*sin(a)
        h=.71+.174*(j%3)
        rod((x,y,.133),(x,y,h),.029,25,5)
        pot(x,y,h-.034,[(0,.062),(.202,.047),(.239,.018)],34,5)


def plankton():
    pool(.822,.126)
    paint(0,0,.089,[(0,.692),(.061,.571)],[[25,24]],9)
    for j in range(8):
        a=j*2.4
        pot(.047*j*cos(a),.047*j*sin(a),.133,[(0,.105),(.056,.077)],32+j%4,6)


def saltbush():
    pool(.604,.183)
    for j in range(7):
        a=j*2*pi/7
        p=(.411*cos(a),.411*sin(a),.41+.113*(j%3))
        rod((.1*cos(a),.1*sin(a),.149),p,.058,24,5)
        pot(p[0],p[1],p[2]-.084,[(0,.135),(.155,.068)],25+j%2,5)


def blooms():
    pool(.489,.147)
    for j in range(3):
        a=j*2*pi/3
        x,y=.238*cos(a),.238*sin(a)
        h=.445+j*.174
        rod((x,y,.128),(x,y,h),.033,25,5)
        paint(x,y,h-.051,[(0,.062),(.133,.165),(.181,.115)],[[33,34],[35,36]],7)
        pot(x,y,h+.117,[(0,.077),(.081,.038)],27,5)


items={
    nest:("Mud cone nest","nest",(.673,.601,.673),(-2.21,1.935,0,0)),
    hummock:("Glasswort hummock","glasswort",(.908,.626,.908),(0,1.935,0,0)),
    reeds:("Rose reed heads","reed",(.62,1.237,.62),(2.21,1.935,0,0)),
    plankton:("Algae feeding pool","algae",(1.229,.167,1.229),(-2.21,-1.935,0,0)),
    saltbush:("Lagoon saltbush","saltbush",(.842,.681,.842),(0,-1.935,0,0)),
    blooms:("Sea lavender","flower",(.637,.984,.637),(2.21,-1.935,0,0)),
}
route=[(-3.843,0),(3.843,0)]
