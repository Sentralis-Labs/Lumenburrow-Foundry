"""Painted Scarab Vault. Three metre wall bays around a winged sun."""
from source.mesh import pot,rod,box,faces,palette
from source.collision import box as proxy
from math import sin,cos,pi
theme=['painted','scarab','vault']
palette.extend("17142e 262356 443694 7468c2 0d434e 107576 23af9c 87ebbb 93451c d88329 f8bd45 fff3ab 84284a dd4253 c77e60 f4d39a".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


title="Painted Scarab Vault"
category="structure"


def disk(y,z,r):
    for d,c,k in ((0,24,1),(.074,26,.88),(.101,29,.684),(.144,25,.452)):
        rod((0,y-d,z),(0,y-d-.083,z),r*k,c,12)


def wings(y,z):
    for s in (-1,1):
        for j in range(5):
            x=s*(.268+.211*j)
            box(x,y,z+.084*j,.192,.126,.562-.038*j,21+j%2)
            box(x,y-.067,z+.103*j-.214,.161,.051,.077,26)
            box(x,y-.067,z+.062*j+.219,.177,.047,.056,25)
    disk(y-.014,z+.098,.372)


def portal():
    for s in (-1,1):
        x=1.233*s
        box(x,0,1.274,.534,.881,2.548,30)
        for j in range(5):
            box(x,-.459,.292+j*.451,.419,.059,.394,31)
            box(x,-.498,.292+j*.451,.117,.036,.211,25 if j%2 else 21)
        box(x,0,.137,.531,1.042,.274,24)
    box(0,0,2.831,3,.933,1.092,17)
    box(0,0,3.379,3,1.012,.122,26)
    wings(-.496,2.691)


def frieze():
    box(0,0,1.659,3,.612,3.318,30)
    for j in range(3):
        for k in range(5):
            box(.991*(j-1),-.319,.228+k*.449,.964,.046,.414,31)
    for s in (-1,1):
        for j in range(4):
            x=s*(.298+.218*j)
            rod((x,-.358,.437),(x*1.28,-.358,1.529-j*.142),.059,21+j%2,6)
    disk(-.336,1.625,.429)
    box(0,-.346,2.801,3,.13,1.034,17)
    for j in range(9):
        x=(j-4)*.31
        box(x,-.429,2.831,.213,.047,.687,21+j%2)
        box(x,-.465,2.818,.121,.043,.258,26)
    box(0,0,3.379,3,1.012,.122,26)


def pier():
    box(0,0,.163,1.114,1.114,.326,24)
    paint(0,0,.309,[(0,.549),(.291,.438),(2.142,.387),(2.44,.562),(2.731,.665),(3.02,.616)],[[25],[30,31],[21,22],[20,21],[25,26]],12)
    for h,r in ((.701,.455),(2.389,.406),(2.984,.687)):
        pot(0,0,h,[(0,r),(.093,r)],26,12)
    box(0,0,3.379,1.422,1.422,.122,17)


def basin():
    paint(0,0,0,[(0,.521),(.129,.511),(.236,.287),(.534,.241),(.668,.45),(.967,.793),(1.014,.773)],[[24],[25,26],[17,18],[25],[20,21],[26]],12)
    pot(0,0,1.013,[(0,.683),(.008,.683)],22,12)
    for j in range(7):
        x,y=.384*cos(j*2*pi/7),.384*sin(j*2*pi/7)
        paint(x,y,1.014,[(0,.114),(.087,.128),(.22,.023)],[[28],[29,27]],6)


def seal():
    box(0,0,.114,1.877,1.344,.228,17)
    box(0,0,.294,1.556,1.167,.152,25)
    box(0,0,1.011,1.312,.916,1.304,20)
    disk(-.414,1.02,.461)
    for s in (-1,1):
        box(s*.573,-.461,.988,.117,.079,1.154,26)
    box(0,0,1.673,1.594,1.182,.182,24)
    paint(0,0,1.756,[(0,.429),(.302,.543),(.736,.368),(.981,.056)],[[17,18],[18,19],[19,23]],8)


def spire():
    for j in range(3):
        box(0,0,.114+j*.216,1.65-j*.19,1.65-j*.19,.228,24+j)
    paint(0,0,.64,[(0,.812),(2.849,.503),(3.624,.034)],[[17,18],[25,26]],4)
    for j in range(6):
        box(0,-.571+j*.052,1.001+j*.392,.172 if j%2 else .406,.129,.24,26 if j%2 else 22)


items={
    portal:("Winged sun portal","lintel entrance",None,(0,2.316,0,0)),
    frieze:("Solar relief wall","fan border",(3,3.44,.791),(-3,2.316,0,0)),
    pier:("Lotus column","pillar capital",(1.021,3.44,1.021),(3,2.316,0,0)),
    basin:("Offering pool","water petals",(1.211,1.012,1.211),(-3,-2.274,0,0)),
    seal:("Crystal altar","lock stone",(1.469,2.066,1.055),(0,-2.274,0,0)),
    spire:("Sun needle","obelisk point",(1.092,3.704,1.092),(3,-2.274,0,0)),
}
proxies={"portal":[proxy(s*1.233,1.1425,0,.534,2.285,1.042) for s in (-1,1)]+[proxy(0,2.8625,0,3,1.155,1.101)]}
route=[(-5.197,0),(5.218,0)]
