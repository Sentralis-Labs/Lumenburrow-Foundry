"""Runlet. Two meter urban drainage modules with a shared invert."""
from source.mesh import box, rod, palette
from source.collision import box as proxy

title = "Runlet   /   Street drainage"
theme = ["modern","urban","stormwater"]
category = "structure"
palette.extend("253443 3f5966 67838a 95a5a4 c1c7ba e0dbbe ed8b2a 166171 369ba4 f7cd5e".split())


def gutter():
    box(0,0,.06,2,1,.12,19)
    for s in (-1,1):
        box(0,s*.421,.16,2,.158,.08,20)
    box(0,0,.127,2,.684,.014,23)


def inlet():
    gutter()
    for x in (-.729,.729):
        box(x,.328,.314,.542,.332,.233,20)
    box(0,.338,.471,2,.324,.092,21)
    box(0,.438,.312,.932,.077,.232,16)
    for i in range(5):
        box(.18*i-.36,.218,.302,.041,.056,.252,17)
    for x in (-.686,.686):
        box(x,.157,.354,.232,.023,.062,22)
    for i in range(3):
        box(-.43+i*.274,-.111,.136,.161,.031,.005,24)


def grate():
    gutter()
    for s in (-1,1):
        box(s*.767,0,.164,.085,.732,.067,16)
    for i in range(13):
        box(-.686+i*.114,0,.161,.062,.753,.06,17 if i%2 else 18)
    for y in (-.241,.241):
        box(0,y,.19,1.57,.042,.02,16)


def portal():
    gutter()
    box(0,.267,.625,1.702,.431,1.025,19)
    box(0,.034,.658,1.567,.089,.818,20)
    for r,y,c in [(.508,-.11,18),(.443,-.121,21),(.379,-.133,16)]:
        rod((0,.022,.643),(0,y,.643),r,c,16)
    box(0,-.146,.355,.451,.041,.069,24)
    for x in (-.636,.636):
        box(x,-.027,.938,.148,.056,.098,22)


def headwall():
    gutter()
    for s in (-1,1):
        box(s*.618,.283,.542,.481,.407,.824,20)
        box(s*.771,-.08,.348,.198,.719,.431,19)
        box(s*.771,-.08,.568,.217,.744,.067,21)
    box(0,.303,1.026,1.728,.381,.159,19)
    box(0,.301,1.142,1.851,.396,.083,21)
    for i in (-1,0,1):
        box(.182*i,.217,.549,.043,.06,.849,17)


def flap():
    gutter()
    box(0,.253,.539,1.416,.393,.889,18)
    box(0,.036,.555,1.193,.08,.826,16)
    box(0,-.025,.547,1.074,.076,.731,17)
    for x in (-.44,0,.44):
        box(x,-.073,.539,.058,.05,.636,18)
    rod((-.699,-.063,.922),(.699,-.063,.922),.066,22,10)
    for s in (-1,1):
        box(s*.466,-.084,.871,.102,.113,.226,19)
        rod((s*.466,-.123,.807),(s*.466,-.162,.807),.034,16,8)


def screen():
    gutter()
    for i in range(13):
        x=(i-6)*.127
        rod((x,-.293,.134),(x,.304,1.203),.053 if abs(i-6)==6 else .028,17,6)
    for t in (.137,.609,.96):
        box(0,-.293+.597*t,.134+1.069*t,1.668,.087,.084,22 if t>.9 else 18)
    for x in (-.761,.761):
        box(x,.304,.619,.091,.092,.998,16)
        box(x,.304,1.153,.131,.132,.134,19)


items = {
    inlet: ("Curb inlet","gutter roadside",None,(-2,1.18,0,0)),
    grate: ("Cross grate","gutter drain",None,(0,1.18,0,0)),
    portal: ("Culvert mouth","pipe inlet",None,(2,1.18,0,0)),
    headwall: ("Wing headwall","channel abutment",None,(-2,-1.18,0,0)),
    flap: ("Tide flap","hinge outfall",None,(0,-1.18,0,0)),
    screen: ("Debris screen","rake filter",None,(2,-1.18,0,0)),
}
proxies = {fn.__name__:[proxy(0,.1,0,2,.2,1)] for fn in items}
for fn,h,d,y in [(inlet,.317,.332,-.328),(portal,.97,.607,-.175),
                 (headwall,.984,.921,-.024),(flap,.794,.602,-.141),(screen,1.02,.711,0)]:
    proxies[fn.__name__].append(proxy(0,.2+h/2,y,1.73,h,d))
route = [(-3,0),(3,0)]
