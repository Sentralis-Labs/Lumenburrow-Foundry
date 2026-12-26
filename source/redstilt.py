from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 b03632 e05437 9b899c".split())
theme=["cozy","nordic","fishing"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)


title="Cozy Nordic Fishing Cabins"
category="structure"


def deck():
    for x in (-1.285,1.285):
        for y in (-1.277,1.277):
            pot(x,y,0,[(0,.198),(.789,.177)],18,8)
            pot(x,y,.512,[(0,.205),(.145,.205)],17,8)
        box(x,0,.725,.255,3,.17,19)
    for j in range(12):box(0,(j-5.5)*.25,.85,3,.25,.1,20 if j%3 else 19)


def pier():
    deck()
    for s in (-1,1):
        for y in (-1.253,1.253):
            x=s*1.298
            box(x,y,1.149,.229,.226,.509,18)
            box(x,y,1.332,.266,.274,.087,22)
        rod((s*1.298,-1.25,1.169),(s*1.298,1.25,1.169),.046,21,6)


def front(opening=False):
    for i in range(18):
        if opening and 4<=i<=13:continue
        box((i-8.5)/6,0,1.3,1/6,.192,2.6,29+i%2)
    for s in (-1,1):box(s*1.411,-.108,1.3,.178,.083,2.6,22)
    box(0,-.107,2.509,3,.088,.182,23)


def entry():
    front(True)
    for s in (-1,1):
        box(s*.846,-.024,1.156,.149,.308,2.312,23)
        box(s*1.083,-.199,1.895,.189,.276,.091,17)
        box(s*1.083,-.267,1.773,.131,.141,.196,28)
    box(0,0,2.44,10/6,.192,.32,29)
    box(0,-.125,2.327,1.978,.164,.163,22)


def window():
    front()
    box(0,-.122,1.436,1.789,.084,1.302,22)
    for x in (-.414,.414):
        for z in (1.162,1.71):box(x,-.173,z,.754,.039,.491,24)
    box(0,-.217,.793,2.067,.333,.103,23)
    for s in (-1,1):
        box(s*1.085,-.136,1.439,.324,.118,1.16,25)
        for j in range(5):box(s*1.085,-.205,1.01+.207*j,.324,.049,.066,26)


def stair():
    for i in range(5):
        h=.18*(i+1)
        y=(i-2)*.436
        box(0,y,h-.046,3,.436,.092,20)
        for x in (-1.335,1.335):
            box(x,y,(h-.092)*.5,.212,.427,h-.092,18)
    for s in (-1,1):
        x=s*1.335
        box(x,0,.042,.187,2.163,.084,17)
        for j in (-1,1):box(x,j*.872,.897+j*.36,.148,.14,.753,29)
        rod((x,-.935,.863),(x,.935,1.635),.096,22,6)


def turf():
    for s in (-1,1):
        for j in range(10):
            x=s*(.075+.15*j)
            z=(9-j)*.116
            box(x,0,z+.109,.15,3,.218,18)
            if j<9:
                for y in (-1.422,1.422):box(x,y,z/2,.15,.156,z,29+j%2)
            box(x,0,z+.243,.15,2.818,.086,25+(j%3))
            for y in (-1.421,1.421):box(x,y,z+.187,.15,.155,.247,22)
    box(0,0,1.355,.334,3,.091,27)
    box(.779,.665,1.152,.351,.443,1.055,17)
    box(.779,.665,1.687,.428,.519,.16,31)


items={
    deck:("Piled foundation","deck",(3,.9,3),(-3.733,3.021,0,0)),
    pier:("Rope jetty","pier",None,(0,3.021,0,0)),
    entry:("Harbour lantern entry","doorway",None,(3.733,3.021,0,0)),
    window:("Shuttered cabin wall","shutters",(3,2.6,.291),(-3.733,-3.021,0,0)),
    stair:("White rail stairs","stairs",None,(0,-3.021,0,0)),
    turf:("Living sod roof","turf",(3,1.314,3),(3.733,-3.021,0,0)),
}
proxies={
    "pier":[proxy(0,.45,0,3,.9,3)]+[proxy(s*1.298,1.126,0,.207,.453,2.711) for s in (-1,1)],
    "entry":[proxy(s*1.135,1.125,0,.727,2.25,.316) for s in (-1,1)]+[proxy(0,2.423,0,3,.354,.317)],
    "stair":[proxy(0,.09*(i+1),(2-i)*.436,3,.18*(i+1),.436) for i in range(5)],
}
route=[(-5.916,0),(5.917,0)]
