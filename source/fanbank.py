from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","coral","reef"]


palette.extend("12204b 183774 235ba0 269fc4 4dd8d6 befff0 9f55bd 5f387c".split())


def shade(x,y,z,layers,tones,n=8):
    start=len(faces)
    pot(x,y,z,layers,tones[0],n)
    for j,c in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],c)


title="Stylized Coral Fan Gardens"
category="vegetation"


def root():
    shade(0,0,0,[(0,.217),(.103,.298),(.185,.122)],[32,34],7)


def tine(a,b,r,c):
    rod(a,b,r,c,4)


def antler():
    root()
    tine((0,0,.132),(0,0,.793),.074,29)
    for s in (-1,1):
        for j in range(2):
            x,z=s*(.391-j*.152),.583+j*.281
            tine((0,0,.273+.268*j),(x,0,z),.049,30)
            tine((x,0,z-.034),(x+s*.046,.01,z+.237),.041,31)
            tine((x*.64,0,z-.116),(x*.59,-.069,z+.13),.034,20)
    tine((0,0,.732),(.049,0,1.082),.053,31)


def spiral():
    root()
    path=[(0,0,.131),(.333,0,.432),(.421,0,.867),(.103,0,1.132),(-.291,0,.891),(-.282,0,.564),(-.041,0,.499),(.112,0,.706)]
    for i,(a,b) in enumerate(zip(path,path[1:])):
        rod(a,b,.077-i*.005,19+i%3,5)
        pot(*b[:2],b[2]-.061,[(0,.069),(.124,.072)],21,5)
    for s in (-1,1):
        tine((-.26,0,.884),(-.419,.043,.943+s*.133),.033,22)


def plate():
    root()
    for i in range(4):
        x=(-1)**i*.142
        z=.231+i*.163
        tine((0,0,.146),(x,0,z),.057,39)
        shade(x,0,z-.034,[(0,.084),(.084,.261),(.133,.299),(.147,.243)],[39,38,31],7)


def pipes():
    root()
    for x,y,h in [(-.196,0,.557),(.193,.023,.83),(.01,-.107,.414),(-.043,.115,.993)]:
        shade(x,y,.105,[(0,.073),(.76*h,.082),(.94*h,.123),(h,.107)],[33,34,36],6)
        pot(x,y,.104+h,[(0,.071),(.016,.071)],32,6)


def fan():
    root()
    for i in range(-3,4):
        a=(i+.18)*.357
        end=(.682*sin(a),.051*cos(a*4),.18+.862*cos(a))
        rod((0,0,.121),end,.052,29 if i%2 else 20,5)
        tine((end[0]*.89,end[1]*.9,.166+.75*cos(a)),(end[0]+.047,end[1],end[2]+.099),.029,31)
        if i>-3:tine(old,end,.026,30)
        old=end


def blooms():
    root()
    for x,y,z in [(-.223,.043,.523),(.019,-.135,.723),(.248,.082,.401)]:
        tine((0,0,.119),(x,y,z),.061,25)
        for i in range(5):
            a=i*2*pi/5
            tine((x,y,z-.051),(x+.148*cos(a),y+.148*sin(a),z+.095),.044,30)
        pot(x,y,z-.048,[(0,.046),(.184,.039)],22,6)


items={
    antler:("Rose thorn antler","staghorn",(.477,.915,.341),(-1.743,1.451,0,0)),
    spiral:("Ember spiral","spiral",(.563,.94,.322),(0,1.451,0,0)),
    plate:("Orchid shelf coral","shelf",(.619,.773,.478),(1.743,1.451,0,0)),
    pipes:("Azure pipe colony","tube",(.489,.879,.378),(-1.743,-1.451,0,0)),
    fan:("Sunrise sea fan","fan",(.756,.903,.316),(0,-1.451,0,0)),
    blooms:("Crown anemone cluster","anemone",(.535,.641,.412),(1.743,-1.451,0,0)),
}
route=[(-3.297,0),(3.297,0)]
