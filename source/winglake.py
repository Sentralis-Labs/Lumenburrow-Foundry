from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","seaplane","lake"]


from source.collision import box as proxy

title="Retro Floatplane Fleet"
category="vehicle"


def hull(x,z,sections,c):
    loft([[(x+r*cos(j*pi/4),y,z-r*sin(j*pi/4)) for j in range(8)] for y,r in sections],c)


def plane(r,h,l,w,c,m):
    hull(0,h,[(-l,.66*r),(-.62*l,r),(.121*l,r),(l,.27*r)],c)
    for s in (-1,1):
        x=s*.558
        hull(x,.149,[(-1.411,.069),(-.972,.149),(.615,.149),(1.071,.062)],17)
        box(x,-.191,.268,.184,1.925,.11,m)
        for y in (-.492,.534):
            rod((x,y,.231),(0,y,h),.048,31,6)
    box(0,l*.838,h+.073,w*.683,.421,.116,m)
    box(0,l*.856,h+.277,.121,.449,.654,c)
    box(0,-.501,h+r,.416,.619,.261,24)
    box(0,-.486,h+r+.14,.477,.609,.065,m)


def motor(x,y,z,r):
    rod((x,y+.112,z),(x,y-.153,z),.149,16,8)
    for s in (-1,1):
        rod((x,y-.114,z),(x+s*r*.51,y-.114,z+s*r*.859),.061,26,5)
    rod((x,y-.125,z),(x,y-.239,z),.091,28,7)


def mail():
    plane(.291,1.038,1.713,2.367,22,27)
    box(0,0,1.107,4.734,.726,.139,27)
    motor(0,-1.713,1.038,.747)
    for s in (-1,1):box(s*2.174,0,1.127,.277,.735,.127,28)


def biplane():
    plane(.324,1.096,1.815,2.216,28,26)
    for z in (.921,1.794):box(0,-.054,z,4.432,.718,.118,28)
    for s in (-1,1):
        for y in (-.29,.184):
            rod((s*1.699,y,.93),(s*1.879,y,1.798),.051,17,6)
    motor(0,-1.815,1.096,.825)


def twin():
    plane(.373,1.142,1.971,2.716,26,23)
    box(0,.086,1.361,5.432,.836,.151,23)
    for s in (-1,1):
        hull(s*.994,1.276,[(-.911,.219),(-.121,.24),(.611,.092)],26)
        motor(s*.994,-.911,1.276,.656)


def rescue():
    plane(.342,1.241,1.89,2.573,27,28)
    box(0,.115,1.485,5.146,.81,.143,27)
    for s in (-1,1):
        rod((s*.562,.097,.272),(s*1.817,.011,1.477),.048,17,6)
        hull(s*2.271,1.378,[(-.59,.105),(.324,.15),(.62,.109)],28)
    motor(0,-1.89,1.241,.946)


def racer():
    plane(.264,.879,1.595,2.18,29,20)
    for s in (-1,1):
        rod((0,-.334,.871),(s*1.977,.542,.99),.209,29,6)
        rod((0,-.177,.873),(s*1.842,.649,.99),.188,20,6)
    motor(0,-1.595,.879,.712)


def shuttle():
    plane(.419,1.298,2.294,2.873,19,25)
    box(0,.129,1.58,5.746,.963,.164,19)
    for s in (-1,1):
        for j in range(3):box(s*(.371-.054*j),.181+j*.314,1.329,.157,.189,.194,25)
        hull(s*1.352,1.566,[(-.847,.213),(.317,.227),(.777,.094)],20)
        motor(s*1.352,-.847,1.566,.701)


items={
    mail:("Lake mail courier","mail",(1.394,1.621,3.453),(-6.213,3.854,0,0)),
    biplane:("Island biplane","biplane",(1.425,1.831,3.686),(0,3.854,0,0)),
    twin:("Twin engine ranger","twin",(1.442,1.827,3.925),(6.213,3.854,0,0)),
    rescue:("Rescue tanker","rescue",(1.476,1.946,3.824),(-6.213,-3.854,0,0)),
    racer:("Delta lake racer","racer",(1.414,1.434,3.237),(0,-3.854,0,0)),
    shuttle:("Commuter ferry","passenger",(1.446,1.983,4.523),(6.213,-3.854,0,0)),
}
route=[(-9.415,0),(9.415,0)]
