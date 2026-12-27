from source.mesh import box, loft, rod, palette
from source.collision import box as proxy
from math import sin, cos, pi

title = "Stone Undercroft Vault Transitions"
theme = ["medieval","cellar","stone"]
category = "structure"
palette.extend("393840 565353 726964 887b6d 9f9280 b1a28a c5b396 8f593e d1914c 60684f".split())


def voussoirs(y,d,r=.717,outer=.963,z=1.486):
    for i in range(13):
        pts=[]
        for a,b in ((r,i),(outer,i),(outer,i+1),(r,i+1)):
            t=b*pi/13
            pts.append((a*cos(t),z+a*sin(t)))
        loft([[(x,h,k) for x,k in pts] for h in (y+d/2,y-d/2)],22 if i==6 else (19,21,20)[i%3])


def piers(y,d):
    for s in (-1,1):
        for i in range(6):
            box(s*.838,y,.124+i*.247,.31 if i%2 else .324,d,.248,18+(i%3))
        for z in (.114,1.401):
            box(s*.821,y,z,.352,d+.041,.164,21)


def arcade():
    piers(0,.439)
    voussoirs(0,.44)


def tunnel():
    for j in range(4):
        y=(j-1.5)*.5
        voussoirs(y,.5,.742,.941)
        for s in (-1,1):
            box(s*.859,y,.746,.282,.5,1.492,18+j%3)
    voussoirs(0,.151,.703,.961)


def niche():
    arcade()
    box(0,.241,1.045,1.621,.144,2.09,17)
    for i in range(5):
        box(0,.141,.204+i*.387,1.444,.094,.38,18+i%3)
    box(0,-.015,.716,1.413,.548,.144,21)
    for x in (-.474,.474):
        box(x,-.001,.322,.233,.431,.644,20)
    box(0,.2,2.097,.818,.144,.214,19)


def colonnade():
    for i in range(3):
        x=(i-1)*.684
        for z in (.1405,1.326):
            box(x,0,z,.319,.469,.281,19)
            box(x,0,z+.107,.384,.522,.069,22)
        box(x,0,.747,.236,.331,1.139,20)
    box(0,0,1.578,2,.438,.27,18)
    voussoirs(0,.43,.678,.882,1.699)


def portal():
    arcade()
    for s in (-1,1):
        box(s*.631,0,1.002,.123,.331,1.961,23)
    for i in range(7):
        x=(i-3)*.183
        box(x,0,.937,.039,.041,1.874,16)
    for z in (.312,1.247,1.765):
        box(0,-.021,z,1.316,.066,.079,17)
    box(0,-.052,1.157,.234,.118,.216,24)


def wedge():
    for i in range(3):
        y=(i-1)*2/3
        r=.742-.111*i
        voussoirs(y,2/3,r,r+.199)
        for s in (-1,1):
            box(s*(r+.119),y,.745,.278,2/3,1.49,19+i)
    for s in (-1,1):
        box(.839*s,.631,.474,.322,.724,.948,18)


def pier():
    for j in range(8):
        w=[.831,.672,.576,.57,.565,.561,.721,.854][j]
        box(0,0,(j+.5)*.23,w,w,.231 if j else .23,18+j%4)
    for s in (-1,1):
        box(s*.301,0,.931,.11,.185,1.117,21)
        box(0,s*.301,.931,.185,.11,1.117,21)
    box(0,0,1.961,.943,.943,.278,21)


def vent():
    arcade()
    box(0,0,.668,1.441,.431,1.336,18)
    for j in range(4):
        for i in range(3):
            box((i-1)*.461,-.196,.163+j*.329,.452,.072,.312,18+(i+j)%4)
    box(0,0,1.364,1.416,.467,.082,21)
    for i in range(9):
        x=(i-4)*.14
        h=.124+(.733**2-x*x)**.5
        box(x,0,1.386+h/2,.038,.045,h,16)


items = {
    arcade: ("Round arch portal","arch",None,(-3,2,0,0)),
    tunnel: ("Barrel vault bay","tunnel",None,(-1,2,0,0)),
    niche: ("Cellar wall recess","shelf",(1.991,2.141,.443),(1,2,0,0)),
    colonnade: ("Dwarf column screen","screen",(1.741,1.701,.455),(3,2,0,0)),
    portal: ("Iron grate arch","gate",(1.944,2.146,.435),(-3,-2,0,0)),
    wedge: ("Narrowing vault","transition",None,(-1,-2,0,0)),
    pier: ("Cruciform pier","column",(.799,2.073,.799),(1,-2,0,0)),
    vent: ("High barred opening","grille",(1.981,2.099,.45),(3,-2,0,0)),
}
proxies={}
for name,z,w,x in (("arcade",.44,.348,.822),("tunnel",2,.303,.847),("wedge",2,.43,.712)):
    proxies[name]=[proxy(s*x,.824,0,w,1.648,z) for s in (-1,1)]+[proxy(0,2.161,0,x*2,.374,z)]
sockets_m={"tunnel":[(0,0,1),(0,0,-1)],"wedge":[(0,0,1),(0,0,-1)]}
route = [(-4.412,0),(4.412,0)]
