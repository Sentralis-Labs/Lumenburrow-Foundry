from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","coral","reef"]


palette.extend("12204b 183774 235ba0 269fc4 4dd8d6 befff0 9f55bd 5f387c".split())


def shade(x,y,z,layers,tones,n=8):
    start=len(faces)
    pot(x,y,z,layers,tones[0],n)
    faces[start+1]=(faces[start+1][0],tones[-1])
    for j,c in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],c)


title="Stylized Pearl Diving Outpost"
category="structure"


def pod(x,y,z,r,c):
    shade(x,y,z,[(0,.62*r),(.22*r,.95*r),(.4*r,r),(.74*r,.943*r),(.87*r,.78*r),(1.164*r,.62*r),(1.28*r,.35*r)],[32,33,c,22,35,36],12)
    for i in range(6):
        a=i*pi/3
        def pt(k,h):
            return (x+cos(a)*k*r,y+sin(a)*k*r,z+h*r)
        rod(pt(.97,.36),pt(.992,.751),r*.059,21,6)
        rod(pt(.992,.731),pt(.663,1.176),r*.061,22,6)
        rod(pt(.668,1.161),pt(.362,1.291),r*.052,22,6)
    rod((x,y-.85*r,z+.586*r),(x,y-1.02*r,z+.586*r),r*.253,32,12)
    rod((x,y-1.01*r,z+.586*r),(x,y-1.056*r,z+.586*r),r*.183,36,12)


def nursery():
    pod(0,0,0,.801,38)
    for i in range(5):
        x,y=.451*cos(i*.4*pi),.451*sin(i*.4*pi)
        rod((x*.828,y*.828,.866),(x,y,1.16),.042,29,7)
        pot(x,y,1.092,[(0,.091),(.093,.154),(.203,.093)],31,8)


def airlock():
    pod(0,.227,0,.807,34)
    for i in range(4):
        y=-.98+i*.156
        rod((0,y,.369),(0,y+.171,.369),.352,32+i%2*2,12)
    rod((0,-1.015,.369),(0,-.929,.369),.359,22,12)
    rod((0,-1.04,.369),(0,-1.006,.369),.293,24,12)
    rod((0,-1.062,.369),(0,-1.033,.369),.081,20,8)
    for j in range(5):
        a=j*2*pi/5
        rod((0,-1.052,.369),(.243*cos(a),-1.052,.369+.243*sin(a)),.024,21,6)


def relay():
    pod(0,0,0,.673,19)
    shade(0,0,.831,[(0,.176),(.589,.079),(.692,.291),(.794,.276)],[33,21,34],9)
    for s in (-1,1):
        rod((s*.189,0,1.614),(s*.364,0,1.953),.041,22,6)
        pot(s*.363,0,1.887,[(0,.071),(.083,.114),(.179,.039)],30,7)
    pot(0,0,1.598,[(0,.074),(.57,.023)],36,7)


def hatchery():
    pod(-.514,0,0,.517,26)
    pod(.517,0,0,.496,30)
    rod((-.489,.023,.371),(.49,.023,.371),.217,32,10)
    for i in range(4):
        x=(i-1.5)*.101
        rod((x-.026,.023,.371),(x+.026,.023,.371),.234,21,10)


def ballast():
    pod(0,0,0,.642,29)
    for s in (-1,1):
        shade(s*.604,0,.04,[(0,.19),(.121,.248),(.851,.248),(.963,.147),(1.048,.076)],[33,20,21,22],9)
        for z in (.244,.772):
            pot(s*.604,0,z,[(0,.259),(.057,.259)],32,9)


def command():
    pod(0,0,0,.933,39)
    pod(0,.089,1.093,.522,34)
    pot(0,.089,1.713,[(0,.111),(.262,.063),(.387,.096)],21,8)
    for s in (-1,1):
        pot(.92*s,.147,.091,[(0,.133),(.238,.119),(.593,.066)],38,7)
        pot(.92*s,.147,.639,[(0,.104),(.111,.15),(.19,.052)],31,8)


items={
    nursery:("Pearl seed nursery","pearls",(1.488,1.045,1.461),(-2.772,2.164,0,0)),
    airlock:("Diver pressure lock","lock",(1.429,1.004,1.701),(0,2.164,0,0)),
    relay:("Hydrophone relay","relay",(1.162,1.722,1.16),(2.772,2.164,0,0)),
    hatchery:("Twin research pods","research",(1.945,.63,.921),(-2.772,-2.164,0,0)),
    ballast:("Oxygen bank","oxygen",(1.588,.883,1.136),(0,-2.164,0,0)),
    command:("Dome command station","command",(1.826,1.728,1.729),(2.772,-2.164,0,0)),
}
route=[(-4.446,0),(4.446,0)]
