from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("3d2930 5d3731 875340 ad704a c59151 f1d48a 49482a 697036 8c9954 b4b969 306562 527e6b".split())
theme = ["marsh","wetland","reeds"]
category = "structure"


title = "Thatching Reed Storage and Loading"


def bundle(x,y,z,r=.143):
    rod((x-.707,y,z),(x+.658,y,z),r,20,8)
    rod((x+.642,y,z),(x+.739,y,z),r*1.12,21,8)
    for a in (-.377,.391):
        rod((x+a-.032,y,z),(x+a+.032,y,z),r*1.07,17,8)


def stack():
    box(0,0,.118,1.524,1.043,.236,22)
    for i in range(3):
        for j in range(3-i):
            bundle(0,(j-1+i*.5)*.308,.379+i*.257,.159)


def sled():
    for y in (-.416,.416):
        box(-.041,y,.086,1.612,.109,.172,17)
        rod((.723,y,.091),(.918,y,.342),.079,18)
    for x in (-.557,0,.557):
        box(x,0,.196,.154,1.047,.106,19)
    for i in (-1,0,1):
        bundle(-.079,i*.314,.386,.153)
    for x in (-.504,.377):
        for y in (-.476,.476):
            box(x,y,.417,.094,.071,.431,17)
        box(x,0,.579,.094,1.02,.131,17)


def rest():
    for x in (-.59,.59):
        for y in (-.384,.384):
            box(x,y,.831,.114,.107,1.662,17)
        for z in (.346,1.063):
            box(x,0,z,.138,.931,.142,18)
    for z in (.551,1.269):
        for y in (-.162,.162):
            bundle(0,y,z,.151)


def ring():
    pot(0,0,0,[(0,.474),(.211,.474)],18,10)
    for i in range(7):
        from math import cos,sin,tau
        a=tau*i/7
        x,y=cos(a),sin(a)
        rod((x*.317,y*.317,.101),(x*.204,y*.204,1.123),.14,19+i%3,6)
        rod((x*.201,y*.201,1.107),(x*.428,y*.428,1.497+.11*(i%2)),.107,21,6)
    pot(0,0,1.019,[(0,.35),(.102,.35)],17,10)


def cover():
    for s in (-1,1):
        for t in (-1,1):
            box(s*.671,t*.353,.674,.109,.118,1.348,17)
    box(0,0,.249,1.552,.811,.146,18)
    for y in (-.18,.18):
        bundle(0,y,.48,.178)
    bundle(0,0,.768,.171)
    for i in range(7):
        y=(i-3)*.167
        box(0,y,1.499-abs(y)*.37,1.809,.194,.119,26+i%2)


def sling():
    for s in (-1,1):
        box(s*.814,0,.084,.207,.928,.168,18)
        box(s*.814,0,.997,.132,.186,1.974,17)
    box(0,0,1.982,1.876,.219,.178,18)
    bundle(0,0,.699,.251)
    for s in (-1,1):
        for t in (-1,1):
            rod((s*.381,t*.223,.604),(0,0,1.982),.026,16,6)


def chute():
    for x,h in ((-.572,.619),(.572,1.542)):
        for y in (-.344,.344):
            box(x,y,h/2,.12,.137,h,17)
    for y in (-.323,0,.323):
        rod((-.791,y,.393),(.789,y,1.668),.127,18)
    for y in (-.149,.149):
        rod((-.687,y,.677),(.596,y,1.708),.162,21,8)


def bale():
    box(0,0,.144,1.581,.949,.288,17)
    for i in range(5):
        z=.351+.141*i
        box(0,0,z,1.504,.828,.152,20+i%2)
        box(.739,0,z,.131,.853,.082,19)
    for x in (-.503,0,.503):
        for y in (-.409,.409):
            box(x,y,.621,.096,.067,.941,26)
        box(x,0,1.047,.096,.857,.123,26)



items = {
    stack: ("Pyramidal sheaf pile","bundle",(1.53,1.07,1.04),(-3,2.18,0,0)),
    sled: ("Reed loading skid","haul",(1.71,0.65,1.03),(-1,2.18,0,0)),
    rest: ("Two tier sheaf rack","rack",(1.47,1.66,0.91),(1,2.18,0,0)),
    ring: ("Upright reed stook","straw",(1,1.64,1),(3,2.18,0,0)),
    cover: ("Covered reed bay","shelter",(1.65,1.56,1.09),(-3,-2.18,0,0)),
    sling: ("Sheaf lifting sling","lift",(1.82,2.08,0.72),(-1,-2.18,0,0)),
    chute: ("Sloping thatch loader","chute",(1.62,1.83,0.87),(1,-2.18,0,0)),
    bale: ("Pressed thatch blocks","store",(1.61,1.11,0.95),(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
