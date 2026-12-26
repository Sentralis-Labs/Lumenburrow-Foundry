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


title="Stylized Reef Rays and Skates"
category="animal"


def ray(r,span,tip,sweep,tail,tint,rim,pattern):
    shade(0,0,0,[(0,.114),(.076,r),(.122,r*1.024),(.191,.231),(.217,.092)],[37,rim,tint,tint],12)
    for s in (-1,1):
        stations=[(.104,-.016,.104,r*.863,.068),(.54*span,sweep*.34,.128,r*.614,.055),(.84*span,sweep*.79,.128+tip*.47,r*.274,.031),(span,sweep,.123+tip,.034,.014)]
        rings=[]
        for x,y,z,b,h in stations:
            rings.append([(x*s,y+v*b,z+w*h) for v,w in [(-1,-1),(1,-1),(1,1),(-1,1)]])
        if s<0:rings.reverse()
        start=len(faces)
        loft(rings,tint)
        for i in range(3):
            for edge,c in [(0,rim),(1,37),(2,rim)]:
                k=start+2+4*i+edge
                faces[k]=(faces[k][0],c)
        x,y=r*.41*s,-.72*r
        pot(x,y,.115,[(0,.066),(.083,.055),(.112,.038)],rim,8)
        rod((x,y-.019,.192),(x,y-.062,.192),.034,32,8)
        rod((x,y-.059,.203),(x,y-.067,.203),.012,37,6)
        if pattern in (0,2):
            rod((x,-.719*r,.102),(x*1.56,-r-.109,.159),.058,rim,7)
        if pattern in (1,4):
            for j in range(6):
                x=s*span*(.28+.042*j)
                y=(j%2-.5)*.174+sweep*.31
                pot(x,y,.138,[(0,.031),(.058,.022)],rim,6)
        if pattern in (0,3):
            for j in range(3):
                x=s*(.302+.089*j)
                rod((x,-.136+sweep*.31,.159),(x+.044*s,.115+sweep*.31,.169),.021,rim,6)
        if pattern==5:
            rod((s*.126,.163,.1),(s*.232,.614,.131),.066,rim,7)
    path=[(0,.219,.109),(.026,.46,.113),(tail*.31,.695,.144),(tail,.957,.159),(tail*1.61,1.197,.238)]
    for i,(a,b) in enumerate(zip(path,path[1:])):
        rod(a,b,[.084,.056,.038,.018][i],tint if i<3 else rim,8)
    if pattern in (2,5):
        for q in (-1,1):rod(path[-2],(tail*1.61+q*.107,1.162,.212),.046,rim,6)
    if pattern in (3,4):
        for j in range(3):
            pot(0,.097+j*.147,.116,[(0,.051),(.163-j*.023,.007)],rim,6)


def manta():
    ray(.437,1.137,.296,.256,.169,32,36,0)


def lagoon():
    ray(.401,.722,.037,.334,-.288,34,22,1)


def devil():
    ray(.378,1.049,.469,-.021,.228,39,30,2)


def zebra():
    ray(.415,.917,.101,.373,-.151,25,28,3)


def thorn():
    ray(.493,.814,.169,.108,.315,17,31,4)


def guitar():
    ray(.343,.686,-.081,.317,-.229,33,35,5)


items={
    manta:("Reef manta","manta",(.833,.212,.84),(-2.798,2.176,0,0)),
    lagoon:("Lagoon spot ray","lagoon",(.751,.213,.813),(0,2.176,0,0)),
    devil:("Violet devil ray","devil",(.814,.211,.759),(2.798,2.176,0,0)),
    zebra:("Stripe skate","stripe",(.842,.237,.798),(-2.798,-2.176,0,0)),
    thorn:("Thornback skate","thorn",(.894,.246,.891),(0,-2.176,0,0)),
    guitar:("Guitar ray","guitar",(.651,.208,.707),(2.798,-2.176,0,0)),
}
route=[(-4.237,0),(4.237,0)]
