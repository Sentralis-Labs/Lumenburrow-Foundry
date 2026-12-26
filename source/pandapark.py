"""Cozy Bamboo Panda Habitat. Climbing and foraging structures."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 d95241 f6a035 938391".split())
theme=["cozy","bamboo","panda"]


title="Cozy Bamboo Panda Habitat"
category="structure"


def cane(x,y,h,r):
    rod((x,y,0),(x,y,h),r,26,8)
    for i in range(1,5):
        z=i*h/5
        rod((x,y,z),(x,y,z+r*.45),r*1.136,28,8)


def grove():
    pot(0,0,0,[(0,.91),(.19,.936),(.301,.699)],25,11)
    for x,y,h in [(-.41,-.17,2.611),(.394,-.071,1.894),(.074,.286,3.236)]:
        cane(x,y,h,.092)
        for i in range(5):
            a=i*2.41
            z=h-.19*i-.1
            dx,dy=.621*cos(a),.621*sin(a)
            rod((x,y,z),(x+dx*.713,y+dy*.713,z+.214),.031,26,5)
            rod((x+dx*.546,y+dy*.546,z+.177),(x+dx,y+dy,z+.107),.096,27+i%2,5)


def tower():
    for x in (-.73,.73):
        for y in (-.555,.555):
            cane(x,y,2.161,.109)
    for y in (-.555,.555):
        rod((-.732,y,.491),(.732,y,.491),.089,18,7)
    for z,s in [(.677,-1),(1.632,1)]:
        for i in range(6):
            box(s*.451,(i-2.5)*.274,z,1.265,.278,.119,20+i%2)
        for y in (-.555,.555):
            rod((s*.733,y,z-.601),(-s*.072,y,z-.054),.067,18,7)


def swing():
    for s in (-1,1):
        cane(1.186*s,0,1.975,.124)
        for y in (-.444,.444):
            rod((1.156*s,0,1.607),(.816*s,y,.721),.034,21,6)
    rod((-1.22,0,1.801),(1.22,0,1.801),.104,18,8)
    for i in range(-4,5):
        z=.412+.019*i*i
        box(.202*i,0,z,.216,1.043,.161,25+i%2)


def feeder():
    pot(0,0,0,[(0,.459),(.132,.483),(.211,.324),(.873,.411)],19,10)
    for i in range(7):
        a=i*2*pi/7
        x,y=cos(a)*.264,sin(a)*.264
        rod((x,y,.813),(x*1.521,y*1.521,1.386+i*.066),.071,26+i%3,7)
    for z in (.26,.698):
        pot(0,0,z,[(0,.371+z*.087),(.077,.383+z*.087)],21,10)


def bridge():
    for x in (-1.26,1.26):
        for y in (-.516,.516):
            cane(x,y,1.463,.093)
    for i in range(-5,6):
        z=.391+.014*i*i
        box(i*.241,0,z,.255,1.214,.15,20+i%2)
        if i<5:
            for y in (-.516,.516):
                rod((i*.241,y,z+.561),((i+1)*.241,y,.952+.014*(i+1)**2),.044,18,7)


def shelter():
    for x in (-.848,.848):
        for y in (-.621,.621):
            rod((x,y,0),(x,y,1.579),.111,18,8)
    for i in range(7):
        box(0,(i-3)*.242,.286,2.009,.246,.126,20+i%2)
    for i in range(-6,7):
        x=i*.185
        rod((x,-.944,2.096-.097*abs(i)),(x,.944,2.096-.097*abs(i)),.113,25+abs(i)%3,8)
    for y in (-.621,.621):
        box(0,y,1.544,2.2,.167,.132,19)


items={
    grove:("Bamboo grove","three crowns",(1.72,.296,1.72),(-4.191,2.223,0,0)),
    tower:("Climbing shelves","staggered deck",(1.881,1.694,1.5),(.083,2.264,0,0)),
    swing:("Slung panda bed","woven sling",(2.379,.845,.943),(4.019,2.183,0,0)),
    feeder:("Bamboo forage barrel","cut stalks",(.887,1.25,.887),(-4.193,-2.013,0,0)),
    bridge:("Sagging play bridge","rope sides",(2.612,.61,1.13),(.063,-2.217,0,0)),
    shelter:("Panda shade hut","cane roof",(1.949,1.613,1.423),(4.062,-2.219,0,0)),
}
route=[(-6.041,0),(6.035,0)]
