from source.mesh import loft,pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


theme=["painted","tournament","archery"]
palette.extend("894735 ab6553 d89568 f6c6a8 cdd7e5 4771aa 443060 8f62a1".split())

title="Painted Archery Green"
category="structure"


def butt(x,z,r):
    for j,c in enumerate((22,31,16,37,29,27)):
        rod((x,.108-.046*j,z),(x,.024-.046*j,z),r*(1-j*.163),c,12)


def easel(x,w,z):
    for s in (-1,1):
        box(x+s*w,.109,.065,.191,.741,.13,20)
        rod((x+s*w,.109,.074),(x,.11,z),.068,21,6)
    box(x,.095,z*.561,w*1.849,.173,.119,20)


def roundel():
    easel(0,.484,1.62)
    butt(0,1.144,.654)


def double():
    for s in (-1,1):
        easel(s*.584,.363,1.42)
        butt(s*.584,1.045,.417)
    box(0,.135,.467,1.685,.187,.131,22)


def barrier():
    for x in (-1.273,1.273):
        pot(x,0,0,[(0,.191),(.122,.172),(.19,.091),(1.247,.081)],21,8)
        pot(x,0,1.166,[(0,.102),(.247,.013)],27,7)
    box(0,0,1.017,2.574,.119,.107,20)
    for j in range(7):
        x=.342*(j-3)
        loft([[(x-.161,y,1.033),(x,y,.556),(x+.161,y,1.033)] for y in (.026,-.026)],25 if j%2 else 29)


def score():
    for x in (-.687,.687):
        box(x,0,.099,.287,.783,.198,20)
        box(x,0,1.103,.111,.142,2.206,21)
    box(0,0,1.409,1.733,.173,1.247,24)
    for j in range(3):
        box(0,-.079,1.021+j*.391,1.39,.093,.036,27)
        for i in range(2+j):
            rod((-.518+i*.246,-.076,1.194+j*.319),(-.518+i*.246,-.157,1.194+j*.319),.087,31,7)


def shelter():
    for s in (-1,1):
        for x in (-1.217,1.217):
            box(x,.841*s,1.227,.143,.145,2.454,20)
        box(0,.841*s,2.363,2.63,.239,.255,22)
    for j in range(8):
        x=(j-4)*.368
        loft([[(u,-1.107,2.416),(u,1.107,2.416),(u,0,3.177)] for u in (x,x+.368)],31 if j%2 else 29)


def bench():
    for j in range(3):
        y=(j-1)*.558
        h=.458+.279*j
        for x in (-.916,.916):
            box(x,y,h/2,.134,.56,h,20)
        for k in (-1,1):
            box(0,y+k*.121,h,2.453,.234,.084,21 if k==1 else 22)


items={
    roundel:("Straw target easel","target",(1.174,1.722,.443),(-3.162,2.669,0,0)),
    double:("Paired practice butts","paired",(1.963,1.417,.422),(0,2.669,0,0)),
    barrier:("Pennant shooting line","line",(2.61,1.164,.191),(3.162,2.669,0,0)),
    score:("Tournament bead board","score",(1.638,2.013,.344),(-3.162,-2.669,0,0)),
    shelter:("Striped judge shelter","tent",None,(0,-2.669,0,0)),
    bench:("Spectator tiers","stands",(2.416,1.006,1.616),(3.162,-2.669,0,0)),
}
from source.collision import box as proxy
proxies={"shelter":[proxy(x,1.167,y,.15,2.334,.15) for x in (-1.217,1.217) for y in (-.841,.841)]+[proxy(0,2.689,0,2.944,.612,2.214)]}
route=[(-5.425,0),(5.425,0)]
