from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("18202a 273340 384451 505e69 667680 8d9ca2 aab8ba d7dede 143660 245790 2a81b6 65b9d0 6f1d2a 9d2934 d54132 f07547".split())
category="structure"
theme=["district","heat","network"]


title="District Heat Distribution"


def slab():
    box(0,0,.106,2.529,1.453,.212,18)
    for x in (-.928,.928):
        box(x,0,.426,.276,1.25,.506,19)


def trunk(y,c):
    rod((-1.382,y,.821),(1.382,y,.821),.213,21,10)
    for x in (-1.192,1.192):
        rod((x-.088,y,.821),(x+.088,y,.821),.251,c,10)


def pair():
    slab()
    trunk(-.332,30)
    trunk(.332,26)


def valves():
    pair()
    for y,c in ((-.332,30),(.332,26)):
        x=y*1.23
        pot(x,y,.714,[(0,.29),(.366,.281),(.476,.126),(.846,.112)],19,8)
        for i in range(6):
            def p(j):
                a=j*tau/6
                return (x+.319*cos(a),y+.319*sin(a),1.548)
            rod(p(i),p(i+1),.068,c,6)
            if i%2:
                rod((x,y,1.548),p(i),.053,c)


def expansion():
    slab()
    for y,c in ((-.332,30),(.332,26)):
        for s in (-1,1):
            rod((s*1.382,y,.821),(s*.641,y,.821),.213,21,10)
            pot(s*.643,y,.664,[(0,.196),(1.275,.196)],21,8)
            pot(s*.643,y,1.173,[(0,.237),(.167,.237)],c,8)
        rod((-.769,y,1.842),(.769,y,1.842),.213,21,10)


def branch():
    pair()
    for x in (-.649,0,.649):
        for y,c in ((-.332,30),(.332,26)):
            pot(x,y,.817,[(0,.133),(.828,.133)],21,8)
            pot(x,y,1.569,[(0,.198),(.142,.199)],c,8)
            pot(x,y,1.675,[(0,.131),(.056,.133)],17,8)


def lagging():
    pair()
    for y,c in ((-.332,30),(.332,26)):
        rod((-.816,y,.821),(.812,y,.821),.316,23,10)
        for x in (-.638,0,.638):
            rod((x-.051,y,.821),(x+.056,y,.821),.337,c,10)
    box(0,-.333,1.192,.813,.113,.16,17)


def anchor():
    pair()
    for x in (-.501,.501):
        for y in (-.663,.663):
            box(x,y,.713,.19,.128,1.031,17)
            rod((x,y,1.099),(x*1.934,y,.204),.092,20)
        box(x,0,1.131,.199,1.427,.217,19)
        for y in (-.567,.567):
            pot(x,y,1.218,[(0,.126),(.136,.126)],22,6)


def relief():
    pair()
    pot(-.267,0,.616,[(0,.327),(.624,.316),(.851,.163),(1.743,.166)],20,10)
    for z in (1.226,1.831):
        pot(-.267,0,z,[(0,.221),(.134,.214)],30,8)
    rod((-.385,0,2.247),(.492,0,2.247),.168,21,8)
    pot(.418,0,1.826,[(0,.217),(.391,.159)],18,8)


def bellows():
    pair()
    for y in (-.332,.332):
        for i in range(9):
            x=(i-4)*.143
            rod((x-.043,y,.821),(x+.043,y,.821),.298,19+i%2,8)
        for x in (-.729,.729):
            rod((x-.091,y,.821),(x+.091,y,.821),.328,17,8)
        rod((-.77,y,1.127),(.763,y,1.127),.047,22)


def booster():
    pair()
    for y,c in ((-.332,30),(.332,26)):
        x=y*.891
        pot(x,y,.518,[(0,.296),(.529,.289),(.628,.166),(.756,.172)],18,10)
        pot(x,y,1.209,[(0,.291),(.664,.291),(.769,.191)],c,10)
        for i in range(8):
            a=tau*i/8
            box(x+.28*cos(a),y+.28*sin(a),1.544,.092,.091,.488,19)


items={
    expansion:("Raised expansion loop","arch",(2.516,1.816,1.318),(-4.5,1.8,0,0)),
    anchor:("Pipe anchor frame","braces",(2.498,1.228,1.328),(-1.5,1.8,0,0)),
    valves:("Supply and return valves","handwheels",(2.523,1.417,1.339),(1.5,1.8,0,0)),
    branch:("Twin service manifold","branches",(2.534,1.641,1.321),(4.5,1.8,0,0)),
    lagging:("Insulated mains","bands",(2.557,1.131,1.353),(-4.5,-1.8,0,0)),
    bellows:("Bellows compensators","ribs",(2.549,1.118,1.346),(-1.5,-1.8,0,0)),
    booster:("Twin booster set","motors",(2.536,1.819,1.313),(1.5,-1.8,0,0)),
    relief:("Heat vent stack","outlet",(2.517,1.52,1.318),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
