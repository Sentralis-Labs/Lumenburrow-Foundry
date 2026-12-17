"""Rookfield. Static medieval camp silhouettes."""
title="Rookfield   /   Outside the walls"
from source.mesh import pot,box,rod,palette,loft
from math import cos,pi
palette.extend("2a2331 45303a 57312e 824431 ac633a d79553 f6c67a 343540 62616a 949092 b73936 741f37".split())
category="structure"
theme=["medieval","fantasy"]


def wheels(x,y,r):
    h=r*cos(pi/12)
    for s in [-1,1]:
        for t in [-1,1]:
            p=x*s
            q=y*t
            for a,b,c in [(.105,r,23),(.117,r*.862,19),(.144,r*.377,21)]:
                rod((p-a,q,h),(p+a,q,h),b,c,12 if b==r else 8)
    box(0,0,h+.136,2*x-.144,2*y+.498,.213,18)
    return h+.226


def tower():
    h=wheels(1.046,.827,.341)
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.836,t*.825,h+1.894,.174,.176,3.812,19)
        for j in range(2):
            for t in [-1,1]:
                rod((s*.854,t*.796,h+j*1.784),(s*.854,-t*.796,h+(j+1)*1.784),.107,20)
        box(s*.943,0,h+3.955,.135,2.247,.866,20)
        for j in [-1,0,1]:
            box(s*.944,j*.883,h+4.536,.151,.449,.373,19)
    for z in [1.786,3.526]:
        box(0,0,h+z,2.133,2.24,.186,18)
    for j in range(13):
        box(0,-.932,h+.148+j*.263,1.785,.111,.251,19+j%2)
    box(0,-1.061,h+3.812,1.911,.088,.416,27)
    box(0,-1.104,h+3.819,.258,.062,.296,22)


def ram():
    h=wheels(.831,1.045,.284)
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.622,t*1.029,h+.667,.139,.171,1.347,19)
        rod((0,s*.806,h+.639),(0,s*.806,h+1.498),.062,23)
    rod((0,-1.618,h+.559),(0,1.132,h+.559),.246,20,9)
    rod((0,-1.808,h+.559),(0,-1.477,h+.559),.271,24,8)
    for i in range(3):
        y=i*.922-.924
        loft([[(x,y+d,z+h) for x,d in [(-w,-.466),(w,-.466),(w,.466),(-w,.466)]]
              for w,z in [(.921,1.195),(.164,1.764)]],18+i%2)


def mantlet():
    for s in [-1,1]:
        box(s*.687,0,.096,.178,1.289,.192,18)
        rod((s*.687,.538,.157),(s*.687,-.309,1.373),.088,19)
    for i in range(9):
        h=1.734+.265*(i%2)
        box(.202*(i-4),-.367,h/2,.198,.127,h,19+i%2)
    for h in [.32,1.469]:
        box(0,-.459,h,1.839,.091,.143,23)
        for s in range(-2,3):
            box(s*.387,-.524,h,.074,.055,.071,25)


def pavise():
    box(0,0,.079,1.727,.804,.158,18)
    for s in [-1,1]:
        x=.401*s
        box(x,.112,.716,.124,.169,1.244,19)
        box(x,-.031,.911,.734,.126,1.396,21)
        box(x,-.101,.911,.662,.046,1.307,27)
        box(x,-.148,.911,.111,.092,1.308,26)
        rod((x,-.261,1.094),(x,-.138,1.094),.161,25,8)
        for j in [-1,1]:
            rod((x,-.129,.418),(x+j*.286,-.129,.645),.052,22)


def pile():
    for i in range(3):
        for j in range(3-i):
            for k in range(3-i):
                x=(j-1+.5*i)*.484
                y=(k-1+.5*i)*.484
                pot(x,y,i*.336,[(0,.122),(.148,.248),(.321,.224),(.446,.097)],23+(j+k+i)%3,7)


def wagon():
    h=wheels(.847,.745,.316)
    for s in [-1,1]:
        for z in [.13,.366]:
            box(s*.7,0,h+z,.099,1.876,.213,20)
            box(0,s*.856,h+z,1.311,.109,.212,19)
        rod((s*.418,-.761,h),(s*.334,-1.689,h+.173),.073,18)
    for i in [-1,0,1]:
        for j in [-1,1]:
            pot(j*.279,i*.512,h,[(0,.187),(.224,.269),(.443,.166)],23+(i+j)%3,7)
    for j in [-1,1]:
        pot(0,j*.31,h+.361,[(0,.119),(.208,.261),(.443,.119)],25,7)


items={
    tower:("Siege tower","red banner",(2.084,4.735,2.151),(-3.585,2.717,0,0)),
    ram:("Hide canopy","covered ram",(1.746,2.041,2.766),(.091,2.931,0,0)),
    wagon:("Stone wagon","camp transport",(1.731,1.081,1.994),(3.494,2.814,0,0)),
    mantlet:("Plank mantlet","timber cover",(1.739,1.828,.777),(-3.511,-1.721,0,0)),
    pavise:("Pavise pair","shield stand",(1.584,1.543,.518),(.06,-1.735,0,0)),
    pile:("Shot stack","stone pyramid",(1.29,.875,1.271),(3.488,-1.757,0,0)),
}
route=[(-5,0),(5,0)]
