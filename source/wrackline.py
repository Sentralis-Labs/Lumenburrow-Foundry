from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("25303a 36484c 536467 748281 94a59b dfc79e 674233 a26b42 e5a84e 155a5c 39948e 85503f".split())
theme = ["coastal","expedition","caves"]
category = "structure"


title = "High Tide Cave Debris"


def sand(w,d):
    from source.mesh import loft
    from math import tau, cos, sin
    loft([[(r*w*cos(tau*i/9),r*d*sin(tau*i/9),h) for i in range(9)]
          for r,h in ((1,0),(.84,.094))],21)


def spar():
    sand(.753,.418)
    rod((-.792,-.128,.169),(.631,.132,.247),.111,23,8)
    for i in range(3):
        x=-.21+i*.089
        rod((x,.182*x,.199),(x+.052,.182*x+.012,.201),.139,22,8)
    for i in range(4):
        rod((.511,.119,.239),(.823,.013+.049*i,.163+.077*i),.041,24)


def floats():
    sand(.706,.447)
    for i in range(5):
        x=(i-2)*.273
        y=.157*(1-i%2*2)
        pot(x,y,.073,[(0,.081),(.124,.162),(.218,.124),(.251,.061)],25+i%2,8)
        pot(x,y,.299,[(0,.052),(.081,.052)],23,8)
        if i:
            rod((x-.273,-y,.341),(x,y,.341),.027,22,6)


def ribs():
    sand(.82,.543)
    box(0,0,.152,1.541,.139,.178,22)
    for i in range(5):
        x=(i-2)*.295
        for s in (-1,1):
            rod((x,0,.133),(x,s*.327,.289),.067,23)
            rod((x,s*.299,.271),(x,s*.457,.491+.089*((i*s)%4)),.059,23)
    rod((-.631,.369,.397),(.689,.369,.397),.071,27)


def net():
    sand(.838,.516)
    for i in range(7):
        x=(i-3)*.202
        rod((x,-.337,.111),(x,.337,.111),.029,25)
    for i in range(5):
        y=(i-2)*.163
        rod((-.679,y,.123),(.672,y,.123),.023,26)
    for i in range(4):
        x=(i-1.5)*.369
        pot(x,-.314,.087,[(0,.067),(.093,.082),(.142,.052)],24,8)
    rod((-.634,.293,.128),(.783,.401,.311),.064,23)


def cask():
    sand(.642,.481)
    pot(0,0,.071,[(0,.32),(.176,.382),(.211,.382)],22,10)
    from math import tau,cos,sin
    for i in range(9):
        x,y=cos(i*tau/10),sin(i*tau/10)
        rod((x*.308,y*.133,.172),(x*.52,y*.42,.346+.097*(i%4)),.103,23+i%2)
    pot(0,0,.233,[(0,.36),(.091,.36)],17,10)


def roots():
    sand(.784,.535)
    rod((-.512,.172,.102),(.131,.031,.321),.168,22,8)
    for i in range(6):
        a=.173+.063*i
        b=.169*(i-2.5)
        rod((.081,.051,.296),(a,b,.536-.044*i),.071,23,6)
        rod((a,b,.536-.044*i),(.738-.051*i,b-.071,.123+.073*(i%3)),.041,23,6)


def shingle():
    sand(.887,.362)
    for i in range(13):
        x=(i-6)*.115
        y=.069*((i*5)%6-2.5)
        pot(x,y,.058,[(0,.112),(.071,.157),(.127+.043*(i%3),.061)],17+i%4,7)
    for i in range(6):
        x=(i-2.5)*.196
        rod((x,-.126,.096),(x+.129,.116,.338),.053,21,6)


def mat():
    sand(.716,.475)
    for i in range(8):
        y=(i-3.5)*.091
        rod((-.573+.038*(i%3),y,.121),(.609-.061*(i%4),y,.158),.052,23+i%2,6)
    for x in (-.369,.268):
        rod((x,-.389,.161),(x,.392,.161),.046,22,6)
    for i in range(4):
        y=(i-1.5)*.14
        rod((-.456,y,.129),(-.689,y+.087,.422+i*.043),.047,24,6)



items = {
    spar: ("Shattered mast tip","splinter",(1.57,0.35,0.46),(-3,2.18,0,0)),
    floats: ("Stranded float string","buoy",(1.31,0.38,0.58),(-1,2.18,0,0)),
    ribs: ("Beached hull ribs","wreck",(1.49,0.78,0.89),(1,2.18,0,0)),
    net: ("Snagged seine remnant","fishing",(1.33,0.24,0.68),(3,2.18,0,0)),
    cask: ("Burst barrel staves","drift",(1.01,0.61,0.83),(-3,-2.18,0,0)),
    roots: ("Storm torn root fan","driftwood",(1.31,0.55,0.81),(-1,-2.18,0,0)),
    shingle: ("Shell and shingle ridge","shells",(1.54,0.32,0.51),(1,-2.18,0,0)),
    mat: ("Frayed reed matting","reeds",(1.25,0.34,0.75),(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
