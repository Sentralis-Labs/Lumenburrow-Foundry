"""Painted Desert Caravan Animals. Hand-authored static pack and herd poses."""
from source.mesh import pot,rod,box,loft,faces,palette
from math import sin,cos,pi
palette.extend("211832 342965 4b409b 8084ca 0b485c 127580 37b49b b4d69c 743828 b5572d dc8746 fff3c9 85294a cf4253 f8bc48 ffd58a".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])



title="Painted Desert Caravan Animals"
category="animal"
theme=["painted","desert","caravan"]


def legs(w,d,h,c,r,step=0):
    for s in (-1,1):
        for t in (-1,1):
            x=s*w
            y=t*d
            foot=y+t*s*step
            knee=(x,foot*.53+y*.47-t*.066,h*.46)
            pot(x,foot-.024,0,[(0,r*1.28),(.073,r)],24,6)
            rod((x,foot,.033),knee,r*.66,c,6)
            rod(knee,(x*.81,y,h),r,c,6)
            rod((x,foot,.04),(x,foot,.15),r*.85,31,6)


def face(x,y,z,r,c,ear):
    paint(x,y,z-r,[(0,.58*r),(.8*r,r),(1.47*r,.96*r),(1.89*r,.57*r)],[[c],[c],[c,31,c]],8)
    rod((x,y-.49*r,z),(x,y-1.85*r,z-r*.28),r*.667,31,8)
    rod((x,y-1.79*r,z-r*.28),(x,y-2.01*r,z-r*.32),r*.494,24,8)
    for s in (-1,1):
        rod((x+s*r*.58,y-.435*r,z+r*.219),(x+s*r*.861,y-.616*r,z+r*.219),r*.174,16,6)
        rod((x+s*r*.49,y+.17*r,z+.39*r),(x+s*r*.838,y+.41*r,z+ear),r*.235,c,5)


def body(h,w,d,c):
    start=len(faces)
    loft([[(w*r*cos(i*pi/5),d*r*sin(i*pi/5),h-.332+z) for i in range(10)]
          for z,r in [(0,.61),(.311,1),(.602,.875),(.741,.482)]],c)
    for i in (2,6):
        k=start+22+i
        faces[k]=(faces[k][0],31)
    rod((0,d*.78,h+.142),(.087,d+.139,h-.339),.038,c,5)
    rod((.087,d+.139,h-.339),(.103,d+.19,h-.455),.067,24,5)


def camel(h,c,twin=False,rest=False):
    if rest:
        for s in (-1,1):
            box(.279*s,0,.107,.225,1.296,.214,c)
            box(.279*s,-.597,.096,.217,.266,.166,24)
    else:
        legs(.246,.476,h,c,.106,.074 if twin else 0)
    body(h,.414,.857,c)
    for y in ((-.305,.305) if twin else (0,)):
        paint(0,y,h+.264,[(0,.331),(.265,.235),(.395,.103)],[[c],[25,26,25]],8)
    rod((0,-.504,h),(0,-.949,h+.271),.211,c,8)
    rod((0,-.911,h+.18),(0,-1.062,h+.899),.149,c,8)
    rod((0,-.979,h+.487),(0,-.998,h+.58),.178,28,8)
    face(0,-1.146,h+.905,.201,c,.271)


def dromedary():
    camel(1.134,26)
    for s in (-1,1):
        rod((0,-.834,1.194),(.394*s,-.483,1.17),.055,21,6)
        for j in range(3):
            pot(s*.077,-1.123,1.531+j*.058,[(0,.044),(.066,.049)],30,6)


def bactrian():
    camel(1.209,25,True)
    box(0,0,1.644,.871,.346,.146,17)
    for s in (-1,1):
        paint(s*.442,0,1.039,[(0,.169),(.165,.239),(.487,.213),(.561,.164)],[[18],[17,18],[30]],8)
        box(s*.436,0,1.669,.086,.461,.082,28)


def rest():
    camel(.521,26,False,True)
    for s in (-1,1):
        for i in range(3):
            rod((s*.334,-.343+i*.021,.705+i*.157),(s*.334,.347-i*.021,.705+i*.157),.104,[28,29,30][i],8)


def calf():
    legs(.173,.321,.814,26,.072,.062)
    body(.814,.291,.616,26)
    paint(0,.099,1.118,[(0,.231),(.212,.117)],[[25,26]],7)
    rod((0,-.427,.815),(0,-.741,1.395),.13,26,7)
    face(0,-.796,1.418,.167,26,.223)


def donkey():
    legs(.199,.417,.912,24,.086,.093)
    body(.912,.316,.693,25)
    rod((0,-.402,.926),(0,-.742,1.385),.17,24,7)
    face(0,-.788,1.404,.196,25,.43)
    box(0,0,1.306,.832,.597,.128,21)
    for s in (-1,1):
        box(s*.371,0,1.072,.252,.545,.476,20)
        for j in (-1,1):
            box(s*.371,j*.173,1.078,.271,.076,.496,30)


def goat():
    legs(.147,.289,.617,25,.064)
    body(.617,.238,.491,31)
    rod((0,-.264,.719),(0,-.517,.967),.161,31,6)
    face(0,-.576,1.037,.155,25,.149)
    for s in (-1,1):
        a=(s*.137,-.482,1.338)
        rod((s*.057,-.559,1.109),a,.042,24,6)
        rod(a,(s*.153,-.334,1.425),.021,16,6)
    rod((0,-.746,1.004),(0,-.717,.814),.059,27,5)


items={
    dromedary:("Bell dromedary","lead camel",(.819,1.705,1.719),(-3.37,2.713,0,0)),
    bactrian:("Bactrian jar carrier","water camel",(1.32,1.812,1.78),(0,2.713,0,0)),
    rest:("Resting cloth camel","rolls kneeling",(.876,1.101,1.764),(3.37,2.713,0,0)),
    calf:("Camel calf","young herd",(.582,1.282,1.271),(-3.37,-2.713,0,0)),
    donkey:("Pack donkey","pannier trade",(.997,1.364,1.381),(0,-2.713,0,0)),
    goat:("Trail goat","horned herd",(.476,1.021,1.08),(3.37,-2.713,0,0)),
}
route=[(-4.704,0),(4.704,0)]
