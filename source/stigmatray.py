from source.mesh import loft,pot,rod,box,faces,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8 4b3275 7650a1 ad76ce d8a3ef 6b973f a9ba52 d65b39 f6a55d".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


theme=["painted","crocus","saffron"]

title="Painted Saffron Processing Room"
category="structure"


def legs(w,d,h):
    for x in (-w,w):
        for y in (-d,d):
            box(x,y,h/2,.106,.111,h,20)
            box(x,y,.117,.142,.141,.087,22)
    box(0,0,h,w*2+.261,d*2+.267,.104,21)


def tray(x,y,z,w,d,c):
    box(x,y,z+.042,w,d,.084,20)
    box(x,y,z+.093,w-.052,d-.053,.032,c)
    for s in (-1,1):
        box(x+s*(w/2-.021),y,z+.086,.042,d,.164,22)
        box(x,y+s*(d/2-.021),z+.086,w-.084,.042,.164,21)


def petals():
    legs(.823,.391,.854)
    tray(0,0,.903,1.671,.768,32)
    for j in range(32):
        a,b=j%8,j//8
        x,y=(a-3.5)*.191,(b-1.5)*.152
        paint(x,y,.986,[(0,.059),(.117,.081),(.169+.057*cos(j),.048)],[(32,33),(34,35)],5)


def separate():
    legs(.734,.35,.914)
    for x,c in ((-.499,34),(.499,29)):tray(x,.014,.961,.494,.629,c)
    box(0,0,.988,.399,.581,.046,23)
    for i in range(5):
        rod((-.133,-.201+i*.093,1.019),(.132,-.174+i*.093,1.024),.013,30,4)
    for x in (-.179,.179):box(x,.36,1.172,.064,.065,.457,20)
    rod((-.179,.362,1.351),(.179,.362,1.351),.041,27,6)
    for x in (-.075,.075):box(x,.361,1.224,.021,.035,.254,18)


def dryer():
    for x in (-.657,.657):
        for y in (-.407,.407):box(x,y,.932,.114,.115,1.864,20)
    box(0,0,1.842,1.548,1.124,.135,24)
    for i in range(5):
        z=.127+i*.337
        box(0,0,z,1.341,.863,.065,21)
        y=-.244 if i==2 else 0
        tray(0,y,z+.027,1.169,.867,28 if i<3 else 30)
        box(0,y-.472,z+.132,.315,.127,.067,27)
        for x in (-.336,0,.336):box(x,y,z+.144,.021,.744,.031,39)


def grind():
    paint(0,0,0,[(0,.443),(.136,.471),(.264,.177),(.512,.241)],[(18,19),(17,18),(24,25)],10)
    pot(0,0,.491,[(0,.241),(.231,.517),(.304,.537)],18,12)
    pot(0,0,.781,[(0,.482),(.047,.414)],38,12)
    for s in (-1,1):
        box(s*.397,0,1.033,.089,.135,.537,21)
        box(s*.397,0,1.317,.168,.179,.083,20)
    rod((-.437,0,1.25),(.496,0,1.25),.072,27,7)
    rod((0,-.143,1.221),(0,.143,1.221),.412,19,12)
    rod((0,-.188,1.221),(0,-.139,1.221),.168,20,8)
    box(.525,0,1.127,.084,.084,.307,22)
    rod((.51,0,.991),(.769,0,.991),.068,20,6)


def vials():
    legs(.587,.291,.751)
    for j in range(3):
        y=(j-1)*.21
        box(0,y,.843+.091*j,1.213,.21,.091+j*.182,21)
        for i in range(5):
            x=(i-2)*.218
            z=.88+j*.182
            paint(x,y,z,[(0,.074),(.237,.079),(.274,.058)],[(28,29),(27,39)],7)
            pot(x,y,z+.263,[(0,.069),(.056,.068)],23,7)
            box(x,y-.074,z+.139,.093,.012,.072,31)


def parcels():
    legs(.782,.344,.807)
    for j in range(8):
        x,y=(j%4-1.5)*.37,(-.213 if j<4 else .213)
        h=.162 if j<4 else .299
        box(x,y,.854+h*.5,.32,.361,h,23)
        box(x,y,.855+h*.5,.047,.37,h+.011,29)
        box(x,y,.861+h,.324,.049,.017,24)
    for x in (-.742,.742):box(x,.409,1.171,.079,.078,.673,20)
    box(0,.409,1.467,1.548,.113,.166,22)


items={
    petals:("Petal sorting bench","petals",(1.813,1.049,.997),(-2.873,1.862,0,0)),
    separate:("Thread separation desk","threads",(1.671,1.117,.934),(0,1.862,0,0)),
    dryer:("Saffron drying drawers","drying",(1.432,1.867,1.074),(2.873,1.862,0,0)),
    grind:("Crimson grinding wheel","grind",(1.039,1.455,.964),(-2.873,-1.862,0,0)),
    vials:("Spice vial tiers","vials",(1.389,1.343,.737),(0,-1.862,0,0)),
    parcels:("Parcel tying table","pack",(1.751,1.104,.959),(2.873,-1.862,0,0)),
}
route=[(-4.281,0),(4.282,0)]
