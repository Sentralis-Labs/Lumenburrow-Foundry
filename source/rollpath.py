from source.mesh import box, loft, palette
from math import sin, cos, pi

title = "Wooden Marble Run Tracks"
category = "structure"
theme = ["modern", "toy", "marble run"]
palette.extend("30334a 98532d c57e42 e3a158 f2c889 ffe6b3 e95038 187678 238986 d8942a".split())

# A station gives the track center, tangent angle and height below the bed.
# All endpoints share an 80 mm outer width and 56 mm clear width.
def track(stations):
    for j,(a,b) in enumerate(zip(stations,stations[1:])):
        def panel(l,r,low,high,c):
            def point(station,d,h):
                x,y,t,z=station
                return x-sin(t)*d,y+cos(t)*d,z+h
            loft([[point(a,l,h),point(b,l,h),point(b,r,h),point(a,r,h)] for h in (low,high)],c)
        panel(-.04,.04,0,.017,20 if j%4 else 19)
        for s in (-1,1):
            l,r=sorted((s*.028,s*.04))
            panel(l,r,.016,.049,23 if j%4 else 24)


def straight():
    track([(-.1+i*.05,0,0,0) for i in range(5)])


def elbow():
    track([(.1*sin(t),.1*(1-cos(t)),t,0) for t in (i*pi/24 for i in range(13))])


def returnbend():
    track([(.1*sin(t),-.1*cos(t),t,0) for t in (i*pi/24 for i in range(25))])


def chicane():
    a=[(-.1+.1*sin(t),-.1*cos(t),t,0) for t in (i*pi/24 for i in range(13))]
    b=[(.1-.1*sin(t),.1*cos(t),t,0) for t in (i*pi/24 for i in range(11,-1,-1))]
    track(a+b)


def bank():
    track([(-.2+i*.05,0,0,.05*(1+cos(i*pi/8))) for i in range(9)])
    box(-.176,0,.05,.036,.072,.1,18)
    box(-.078,0,.0435,.029,.067,.087,19)


def valley():
    track([(-.2+i*.025,0,0,.05*(1+cos(i*pi/8))) for i in range(17)])
    for s in (-1,1):
        box(.184*s,0,.0505,.031,.074,.101,18)
        box(.133*s,0,.041,.027,.069,.082,19)


def bridge():
    track([(-.2+i*.025,0,0,.05*(1-cos(i*pi/8))) for i in range(17)])
    for s in (-1,1):
        box(.067*s,0,.041,.027,.07,.082,18)
        box(.067*s,0,.011,.036,.089,.022,17)


def helix():
    track([(.125*sin(t),-.125*cos(t),t,.1*(1-i/30))
           for i,t in enumerate(j*pi/20 for j in range(31))])
    for i in (1,8,15,22):
        t=i*pi/20
        h=.1*(1-i/30)
        box(.125*sin(t),-.125*cos(t),h/2+.001,.032,.032,h+.002,18)


items = {
    straight: ("Straight link","level",None,[(-.65,.573,0,0),(-.45,.773,0,90)]),
    elbow: ("Quarter curve","corner",None,[(-.55,.573,0,0),(-.45,.873,0,90)]),
    returnbend: ("Hairpin bend","return",None,(.037,.691,0,0)),
    chicane: ("Offset chicane","shift",None,(.523,.594,0,0)),
    bank: ("Eased descent","drop",None,(-.806,-.602,0,0)),
    valley: ("Valley channel","valley",None,(-.283,-.602,0,0)),
    bridge: ("Flyover hump","bridge",None,(.259,-.602,0,0)),
    helix: ("Spiral descent","helix",None,(.771,-.602,0,0)),
}
route = [(-1.521,0),(1.521,0)]

ports = {
    straight: [(-.1,0,0,0),(.1,0,0,0)],
    elbow: [(0,0,0,0),(.1,.1,pi/2,0)],
    returnbend: [(0,-.1,0,0),(0,.1,pi,0)],
    chicane: [(-.1,-.1,0,0),(.1,.1,0,0)],
    bank: [(-.2,0,0,.1),(.2,0,0,0)],
    valley: [(-.2,0,0,.1),(.2,0,0,.1)],
    bridge: [(-.2,0,0,0),(.2,0,0,0)],
    helix: [(0,-.125,0,.1),(-.125,0,1.5*pi,0)],
}
