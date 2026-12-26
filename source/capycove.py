from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","capybara","spa"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)




def citrus(x,y,z,r):
    ball(x,y,z,r,21,7)
    rod((x,y,z+r*.86),(x+r*.68,y,z+r*1.31),r*.251,25,5)


title="Cartoon Spa Capybaras"
category="animal"


def bather(h,tilt,c,rest=False):
    for s in (-1,1):
        for y in (-.217,.266):
            pot(s*.141,y,0,[(0,.083),(.076,.103),(h,.113)],33,6)
    ball(0,.128,h+.119,.332,c,9)
    ball(0,-.137,h+.116,.312,c,9)
    ball(tilt,-.364,h+.314,.281,c,9)
    box(tilt,-.592,h+.259,.384,.256,.247,33)
    for s in (-1,1):
        x=tilt+s*.178
        ball(x,-.291,h+.529,.082,32)
        ball(x,-.324,h+.548,.054,35)
        if rest:box(x,-.563,h+.395,.104,.036,.019,16)
        else:
            ball(x,-.561,h+.386,.044,16)
            ball(x+.009,-.595,h+.401,.014,23,5)
        ball(tilt+s*.083,-.716,h+.327,.029,16,5)


def yuzu():
    bather(.292,0,35)
    citrus(.015,-.361,.941,.119)


def towel():
    bather(.229,-.054,34,True)
    box(-.052,-.395,.824,.396,.321,.089,23)
    box(-.052,-.433,.886,.333,.216,.052,27)


def duck():
    bather(.244,.073,35)
    ball(0,.183,.711,.151,22)
    ball(.063,.083,.855,.105,22)
    box(.069,-.019,.84,.124,.092,.045,20)
    for s in (-1,1):ball(.067+s*.069,.016,.877,.019,16,5)


def cloak():
    bather(.323,-.083,34)
    box(0,.076,.742,.668,.473,.108,29)
    for s in (-1,1):
        box(s*.324,.076,.59,.066,.474,.391,29)
        box(s*.353,.076,.472,.032,.475,.049,31)


def petals():
    bather(.219,.014,35,True)
    for j in range(6):
        a=j*pi/3
        ball(.014+.118*cos(a),-.391+.118*sin(a),.784,.073,30,5)
    ball(.014,-.391,.814,.086,22)


def snack():
    bather(.273,.089,34)
    rod((.089,-.69,.48),(.38,-.773,.373),.026,25,6)
    for j in range(3):
        rod((.271,-.736,.416),(.433,-.706+.071*j,.553-.093*j),.057,26,6)


items={
    yuzu:("Yuzu balance","fruit",(.543,.817,1.037),(-1.468,1.823,0,0)),
    towel:("Warm compress","towel",(.56,.795,1.053),(0,1.823,0,0)),
    duck:("Duck passenger","duck",(.569,.794,1.073),(1.468,1.823,0,0)),
    cloak:("Bath cape","cape",(.674,.844,1.063),(-1.468,-1.823,0,0)),
    petals:("Flower soak","flower",(.541,.759,1.019),(0,-1.823,0,0)),
    snack:("Reed snack","reed",(.597,.808,1.067),(1.468,-1.823,0,0)),
}
route=[(-2.454,0),(2.454,0)]
