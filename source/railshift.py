from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","city","tram"]



title="Retro Electric Streetcars"
category="vehicle"


def wheels(d):
    for y in (-d,d):
        rod((-.781,y,.287),( .781,y,.287),.096,31,8)
        for s in (-1,1):
            rod((.645*s,y,.287),(.855*s,y,.287),.287,16,10)
            rod((.85*s,y,.287),(.906*s,y,.287),.154,31,8)


def chassis(length,c):
    wheels(length*.31)
    box(0,0,.597,2.031,length,.278,c)
    box(0,0,.824,2.128,length+.041,.176,31)
    for s in (-1,1):
        box(0,s*length*.5,.551,1.351,.244,.124,16)
        for x in (-.716,.716):
            rod((x,s*(length*.5-.063),.812),(x,s*(length*.5+.073),.812),.086,26 if s<0 else 29,8)


def pole(z):
    box(0,0,z,1.216,1.081,.219,31)
    for s in (-1,1):
        rod((0,0,z+.087),(0,s*.824,z+.631),.051,27,6)
        rod((0,s*.824,z+.631),(0,0,z+1.177),.051,27,6)
    box(0,0,z+1.169,1.611,.136,.069,16)


def coach(length,c,n):
    chassis(length,c)
    box(0,0,1.219,2.078,length,.614,c)
    box(0,0,1.589,2.105,length+.018,.126,26)
    box(0,0,2.081,1.974,length-.103,.944,17)
    for s in (-1,1):
        for j in range(n):
            y=(j-(n-1)*.5)*(length-.117)/n
            box(s*.991,y,2.091,.062,(length-.117)/n-.094,.732,22+j%2)
        box(0,s*(length*.5-.045),2.094,1.713,.093,.732,22)
        box(0,s*(length*.5+.012),2.097,.074,.046,.759,c)
    box(0,0,2.611,2.192,length+.153,.199,c)


def local():
    coach(5.819,29,6)
    pole(2.761)
    for s in (-1,1):box(0,s*2.91,2.612,.998,.191,.238,26)


def double():
    coach(6.677,18,5)
    box(0,0,3.097,2.023,6.228,.807,22)
    for x in (-1.021,1.021):
        for j in range(7):box(x,(j-3)*.996,3.097,.095,.099,.869,18)
    box(0,0,3.573,2.19,6.379,.209,20)
    pole(3.713)


def openair():
    chassis(5.127,23)
    for j in range(5):
        y=(j-2)*.988
        box(0,y,1.097,1.621,.424,.373,28)
        box(0,y+.198,1.392,1.623,.121,.562,29)
        for x in (-.933,.933):box(x,y,1.709,.102,.12,1.659,27)
    box(0,0,2.603,2.183,5.32,.169,23)
    rod((0,.91,2.667),(0,-1.599,3.712),.066,31,6)


def post():
    coach(4.967,27,3)
    for s in (-1,1):
        box(s*1.043,.558,1.691,.087,2.787,1.486,19)
        box(s*1.09,.558,1.681,.021,1.823,.875,26)
        for j in (-1,1):
            rod((s*1.104,.558+j*.837,2.043),(s*1.104,.558,1.584),.036,29,4)
    pole(2.757)


def repair():
    chassis(5.642,28)
    box(0,-1.849,1.355,2.014,1.926,.918,28)
    box(0,-1.849,2.122,1.977,1.879,.808,22)
    box(0,-1.849,2.566,2.182,2.114,.15,27)
    for x in (-.531,.531):
        for s in (-1,1):rod((x,.998-.97*s,.892),(x,.998+.97*s,2.246),.102,31,6)
    box(0,.998,2.282,1.921,2.435,.182,27)
    for x in (-.863,.863):
        for y in (.043,1.918):box(x,y,2.781,.054,.061,.879,17)
        box(x,.98,3.206,.061,2.179,.065,27)


def plow():
    coach(4.136,24,3)
    box(0,-2.236,.524,1.573,.438,.307,31)
    blade=[(-1.319,-2.438),(0,-3.076),(1.319,-2.438),(1.319,-2.095),(0,-2.394),(-1.319,-2.095)]
    for z,h,c in ((.229,.091,31),(.32,.46,28)):
        for side in (0,1):
            loft([[(blade[i][0],blade[i][1],k) for i in (side,side+1,4-side,5-side)] for k in (z,z+h)],c)
    pole(2.744)
    for x in (-.811,.811):pot(x,-1.67,2.677,[(0,.144),(.224,.146)],27,7)


items={
    local:("Crosstown car","local",(2.115,2.679,5.947),(-3.527,4.336,0,0)),
    double:("Double deck express","express",(2.136,3.658,6.761),(0,4.336,0,0)),
    openair:("Open sightseeing tram","tour",(2.121,1.516,5.192),(3.527,4.336,0,0)),
    post:("Mail shuttle","parcel",(2.139,2.646,5.055),(-3.527,-4.336,0,0)),
    repair:("Overhead repair car","maintenance",(2.062,2.402,5.699),(0,-4.336,0,0)),
    plow:("Winter clearing car","snow",None,(3.527,-4.336,0,0)),
}
from source.collision import box as proxy
proxies={"plow":[proxy(0,1.3055,0,2.156,2.611,4.367),proxy(0,.51,2.571,2.593,.542,.782)]}
route=[(-5.53,0),(5.61,0)]
