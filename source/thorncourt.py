from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","thornwood","garden"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)


def lancet(x,y,z,r,h,c,d=.079):
    for s in (-1,1):
        for j in range(6):
            t,u=j*pi/18,(j+1)*pi/18
            def edge(a,k):
                return (x+s*(r*(2*cos(a)-1)+k*(1-a*3/pi)),z+h*sin(a)/sin(pi/3)+k*sin(a))
            points=[edge(t,0),edge(u,0),edge(u,.198*r),edge(t,.198*r)]
            loft([[(a,b,g) for a,g in points[::s]] for b in (y-d,y+d)],c+j%2)


title="Gothic Thornwood Ruins"
category="structure"


def briar(x,y,z,h,r=.126,k=6):
    old=(x,y,z)
    for j in range(k):
        s=(-1)**j
        p=(x+r*s,y-.045*(j%2),z+(j+1)*h/k)
        rod(old,p,.051,30,5)
        rod(p,(p[0]+s*.155,p[1]-.091,p[2]+.141),.041,31,4)
        if j%3==1:pot(*p,[(0,.059),(.082,.102),(.167,.047)],26,6)
        old=p


def gate():
    for s in (-1,1):
        x=s*1.316
        box(x,0,.155,.726,.861,.31,18)
        for j in range(6):
            box(x,0,.473+j*.326,.534,.612,.326,19+j%2)
        box(x,0,2.394,.673,.728,.256,21)
        pinnacle(x,0,2.522,.312,1.312 if s>0 else .711)
        briar(x,-.317,.29,2.034,.098)
    lancet(0,0,2.52,1.25,1.568,19,.261)
    box(0,0,4.114,.291,.648,.385,21)
    briar(-.22,-.263,4.025,.51,.153,3)


def stump():
    pot(0,0,0,[(0,.722),(.215,.722),(.321,.572)],19,8)
    for i in range(5):pot(0,0,.321+i*.276,[(0,.43),(.276,.431)],20-i%2,9)
    for i in range(4):
        a=i*pi/2
        x,y=.277*cos(a),.277*sin(a)
        pot(x,y,1.701,[(0,.145),(.117+i*.123,.102)],19,6)
    briar(0,-.419,.201,1.563)
    briar(.421,0,.27,1.651,.094,5)


def bench():
    for s in (-1,1):
        box(s*.831,0,.291,.337,.721,.582,18)
        box(s*.831,.247,.831,.325,.226,.566,20)
    box(0,0,.591,2.32,.873,.181,21)
    for j in range(5):box((j-2)*.39,.274,.887,.389,.174,.447,19+j%2)
    box(0,.283,1.104,2.201,.26,.137,20)
    briar(.851,-.381,.116,.973,.088,4)
    briar(-.69,.174,.773,.597,.142,3)


def well():
    pot(0,0,0,[(0,1.127),(.219,1.092)],18,12)
    pot(0,0,.211,[(0,.779),(.33,.758)],33,12)
    for i in range(12):
        a=i*pi/6
        x,y=.919*cos(a),.919*sin(a)
        h=.381 if i>=8 else .62
        pot(x,y,.192,[(0,.294),(h,.289)],19+i%2,6)
        pot(x,y,.19+h,[(0,.31),(.114,.318)],21,6)
    briar(.934,.082,.641,.779,.142,4)
    briar(-.107,-.961,.419,.381,.147,3)


def niche():
    box(0,0,.133,1.773,.98,.266,18)
    box(0,.175,1.171,1.38,.416,1.844,19)
    for x in (-.654,.654):
        box(x,0,1.116,.23,.449,1.742,20)
        pinnacle(x,0,1.972,.237,1.062)
    lancet(0,0,1.946,.632,1.007,21,.174)
    pot(0,-.116,.254,[(0,.412),(.179,.337),(.371,.134),(.523,.284)],21,8)
    pot(0,-.123,.775,[(0,.194),(.388,.33),(.61,.231),(.754,.106)],25,8)
    pinnacle(0,-.123,1.52,.172,.477)
    briar(-.64,-.244,.216,1.983)


def stair():
    for i in range(5):
        box(0,(i-2)*.431,.086*(i+1),2.391,.431,.172*(i+1),19+i%2)
        for s in (-1,1):
            box(s*1.278,(i-2)*.431,.086*(i+1)+.115,.261,.431,.172*(i+1)+.23,18)
    for x in (-1.275,1.275):
        pinnacle(x,.862,1.09,.178,.617)
        briar(x,.619,.532,.594,.069,3)


items={
    gate:("Thornwood arch","entrance",None,(-3.914,2.672,0,0)),
    stump:("Shattered pillar","pillar",(1.033,1.803,1.05),(0,2.672,0,0)),
    bench:("Briar seat","seat",(2.219,.713,.807),(3.914,2.672,0,0)),
    well:("Forgotten spring","fountain",(2.063,.796,2.065),(-3.914,-2.672,0,0)),
    niche:("Reliquary niche","shrine",(1.518,2.368,.692),(0,-2.672,0,0)),
    stair:("Processional steps","stairs",None,(3.914,-2.672,0,0)),
}
proxies={
    "gate":[proxy(s*1.316,1.26,0,.756,2.52,.897) for s in (-1,1)]+[proxy(0,3.375,0,3.112,1.71,.62)],
    "stair":[proxy(0,.086*(i+1),(.862-i*.431),2.391,.172*(i+1),.431) for i in range(5)]+[proxy(s*1.278,.545,0,.261,1.09,2.155) for s in (-1,1)],
}
route=[(-5.976,0),(5.879,0)]
