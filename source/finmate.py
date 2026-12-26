from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","pirate","fish"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)


title="Cartoon Pirate Fish Crew"
category="animal"


def deckhand(c,r,z,reach,tilt,hat):
    for s in (-1,1):
        box(s*.139,-.039,.067,.209,.34,.134,32)
        rod((s*.139,0,.12),(s*.116,0,z-.113),.085,28,6)
        loft([[(s*(r*.651+t*(reach-r*.651)),-.128*t+k,z+tilt*s*t+d) for k,d in [(0,-w),(.058,0),(0,w),(-.058,0)]][::s] for t,w in [(0,.051),(.737,.127),(1,.089)]],c)
    ball(0,0,z,r,c,10)
    pot(0,0,z-.192,[(0,r*.768),(.115,r*.989)],16,10)
    box(0,-r*.946,z-.137,.116,.048,.084,22)
    for s in (-1,1):
        if not hat and c==28:continue
        ball(s*r*.405,-r*.823,z+.045,.084,23)
        ball(s*r*.409,-r*.895-.035,z+.051,.041,16)
        rod((0,r*.71,z),(0,r+.201,z+.159*s),.084,c,6)
    rod((-.063,-r*.917,z-.037),(.063,-r*.917,z-.037),.024,17,6)
    h=z+r*(.871 if hat=='bandana' else .746)
    if hat=="captain":
        box(0,-.013,h,.681,.36,.097,16)
        pot(0,0,h,[(0,.234),(.186,.165)],16,8)
        ball(0,-.206,h+.078,.063,22)
    elif hat=="bandana":
        pot(0,0,h-.021,[(0,.265),(.099,.219),(.139,.109)],19,9)
        ball(.226,0,h,.073,19)
        rod((.215,0,h),(.388,0,h-.149),.057,19,6)
    elif hat=="sailor":
        pot(0,0,h-.023,[(0,.181),(.131,.231)],23,8)
        box(0,-.18,h+.016,.237,.049,.056,28)


def shark():
    deckhand(29,.374,.566,.593,.199,"captain")
    for x in (-.092,.092):pot(x,-.332,.472,[(0,.013),(.067,.041)],23,5)


def puffer():
    deckhand(21,.401,.538,.503,-.091,"bandana")
    for s in (-1,1):
        for i in (-1,0,1):
            rod((s*.227,-.107,.57+.163*i),(s*(.465-.046*i*i),-.161,.59+.241*i),.042,22,5)


def sword():
    deckhand(27,.287,.591,.47,.07,"sailor")
    loft([[(r*cos(i*pi/3),y,z+r*sin(i*pi/3)) for i in range(6)] for y,z,r in [(-.221,.593,.079),(-.732,.674,.009)]],24)


def hammer():
    deckhand(28,.296,.539,.547,-.191,"")
    box(0,-.193,.604,1.038,.228,.236,28)
    for s in (-1,1):
        ball(.443*s,-.309,.612,.086,23)
        ball(.443*s,-.378,.61,.041,16)
    pot(0,0,.756,[(0,.138),(.273,.02)],27,6)


def angel():
    deckhand(30,.319,.578,.573,.321,"bandana")
    rod((0,.147,.766),(0,.331,1.106),.079,17,6)
    for s in (-1,1):
        rod((s*.184,-.172,.522),(s*.213,-.136,.303),.047,23,6)


def angler():
    deckhand(17,.338,.517,.427,-.126,"")
    pts=[(0,0,.784),(0,-.075,1.092),(0,-.407,1.151),(0,-.502,.961)]
    for a,b in zip(pts,pts[1:]):rod(a,b,.029,29,6)
    ball(*pts[-1],.099,22)


items={
    shark:("Reef captain","gold crest",(.825,.979,.796),(-2.352,1.912,0,0)),
    puffer:("Puffer cook","spines",(.864,.966,.879),(0,1.912,0,0)),
    sword:("Swordfish lookout","long bill",(.632,.925,.696),(2.352,1.912,0,0)),
    hammer:("Hammerhead mate","wide brow",(1.036,.846,.689),(-2.352,-1.912,0,0)),
    angel:("Angelfish acrobat","dorsal",(.759,.898,.729),(0,-1.912,0,0)),
    angler:("Angler night watch","lure",(.724,.831,.784),(2.352,-1.912,0,0)),
}
route=[(-4.022,0),(4.028,0)]
