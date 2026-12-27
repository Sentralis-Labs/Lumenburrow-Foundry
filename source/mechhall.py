"""Mechanical Science Exhibits. Geometry in meters with author Z up."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

palette.extend("16283b 2e4660 52748a 99b3b6 eee3c0 187e82 43b3ae e7a12b ffd561 c74935 f67947 854723".split())
title = "Mechanical Science Exhibits"
theme = ["museum", "science", "mechanics"]
category = "furniture"


def disk(x, y, z, radius, depth, color, n=10):
    rod((x, y+depth/2, z), (x, y-depth/2, z), radius, color, n)


def pedestal(width, depth, height):
    box(0, 0, .054, width, depth, .108, 16)
    box(0, 0, height/2, width*.83, depth*.81, height*.98, 21)
    box(0, 0, height, width*1.035, depth*1.06, .073, 17)
    box(0, -depth*.413, height*.63, width*.35, .033, .107, 20)
    box(-width*.105, -depth*.437, height*.63, width*.072, .025, .061, 25)


def gears():
    pedestal(1.304, .615, .661)
    box(0, .166, 1.147, 1.241, .108, .926, 18)
    for x, angle, color in [(-.277, 0, 23), (.277, tau/16, 26)]:
        disk(x, .029, 1.155, .234, .144, color, 8)
        for i in range(8):
            a = i*tau/8 + angle
            rod((x+.198*cos(a), .029, 1.155+.198*sin(a)),
                (x+.306*cos(a), .029, 1.155+.306*sin(a)), .068, color)
        disk(x, .009, 1.155, .081, .315, 16, 8)
        disk(x, -.146, 1.155, .038, .051, 20, 6)
    box(.366, -.109, 1.155, .202, .042, .069, 17)
    disk(.452, -.207, 1.155, .037, .217, 25, 8)


def wave():
    box(0, 0, .082, 1.673, .759, .164, 17)
    for x in (-.754,.754):
        for y in (-.268,.268):
            rod((x, y, .122), (x, 0, 1.674), .057, 21)
        box(x, 0, 1.649, .141, .153, .144, 23)
    box(0, 0, 1.666, 1.649, .092, .084, 16)
    for i in range(6):
        x = (i-2.5)*.227
        y = .254*sin(i*1.17)
        z = .389 + .082*i
        rod((x, 0, 1.657), (x, y, z), .015, 18)
        pot(x,y,z-.091,[(0,.039),(.091,.105),(.182,.039)], [25,26,23,24,22,21][i], 7)
        box(x, -.379, .089, .104, .025, .066, 20)


def flywheel():
    box(0, 0, .078, .991, .759, .156, 16)
    for side in (-1, 1):
        rod((side*.361,.165,.13),(0,.165,1.031),.101,21)
    disk(0, 0, 1.031, .116, .613, 17)
    disk(0, -.319, 1.031, .063, .063, 24)
    rim = [(.637*cos(i*tau/12), -.135, 1.031+.637*sin(i*tau/12)) for i in range(12)]
    # Shared radial end planes keep the twelve rim segments flush.
    def section(index):
        angle = index*tau/12
        return [(r*cos(angle), y, 1.031+r*sin(angle))
                for r,y in ((.567,-.201),(.707,-.201),(.707,-.069),(.567,-.069))]
    for i, point in enumerate(rim):
        loft([section(i-1),section(i)],25 if i else 23)
        if i%2 == 0:
            rod((0,-.135,1.031),point,.062,26)
    disk(.637, -.248, 1.031, .039, .255, 16, 8)
    disk(.637, -.354, 1.031, .054, .139, 23, 8)


def ramp():
    pedestal(1.724, .638, .534)
    box(-.704, 0, .919, .113, .538, .727, 18)
    for y in (-.178,.178):
        rod((-.789,y,1.292),(.77,y,.605),.053,23)
        box(.762,y,.659,.076,.09,.228,25)
    disk(-.193,0,1.208,.133,.493,16,12)
    for side in (-1,1):
        disk(-.193,side*.247,1.208,.149,.062,26,12)
        disk(-.193,side*.284,1.208,.045,.046,20,8)
    for i in range(8):
        x = -.705 + i*.2
        box(x,-.337,.527,.019,.021,.072 if i%2 else .048,20)


def pulley():
    box(0, 0, .066, 1.256, .729, .132, 17)
    for x in (-.535,.535):
        box(x, .102, 1.037, .109, .156, 1.94, 21)
    box(0, .102, 1.974, 1.234, .186, .133, 16)
    for x in (-.249,.249):
        box(x, .117, 1.792, .096, .115, .337, 18)
        disk(x, -.029, 1.681, .187, .105, 23, 12)
        disk(x, .013, 1.681, .052, .344, 16, 8)
    rod((-.249,-.029,1.854),(.249,-.029,1.854),.023,20)
    for x, z, color, count in [(-.418,.428,25,3),(.418,.964,22,2)]:
        rod((x,-.029,z),(x,-.029,1.685),.021,20)
        for i in range(count):
            pot(x,-.029,z+.106*i,[(0,.133),(.098,.133)],color,8)
        pot(x,-.029,z-.025,[(0,.15),(.046,.15)],16,8)


def balance():
    pot(0, 0, 0, [(0,.376),(.114,.376),(.209,.164)], 17, 10)
    box(0, 0, .71, .135, .23, 1.092, 21)
    box(0, -.071, 1.191, 1.584, .129, .079, 23)
    disk(0,-.155,1.191,.119,.116,16)
    disk(0,-.211,1.191,.068,.051,24)
    box(0, -.077, 1.375, .053, .05, .346, 25)
    for x in (-.654,.654):
        for i in range(3):
            a = i*tau/3
            rod((x,-.071,1.191),(x+.231*cos(a),-.071+.231*sin(a),.602),.017,18)
        pot(x,-.071,.538,[(0,.161),(.076,.269)],23,12)
    pot(-.654,-.071,.608,[(0,.124),(.146,.124)],25,8)
    for i in (-1,1):
        box(.654+.077*i,-.071,.685,.139,.144,.151,22)


def spring():
    box(0, 0, .054, .693, .53, .108, 16)
    box(0, .144, .959, .348, .145, 1.782, 18)
    box(0, .013, 1.801, .516, .426, .128, 21)
    for i in range(9):
        box(.112,.071,.601+i*.119,.098 if i%2 else .064,.026,.036,20)
    end = (0, -.064, 1.766)
    for i in range(22):
        a = i*tau/6
        point = (.117*cos(a), -.064+.117*sin(a), 1.698-i*.043)
        rod(end, point, .029, 23)
        end = point
    rod(end,(0,-.064,.693),.022,16)
    pot(0,-.064,.379,[(0,.158),(.232,.158),(.269,.069),(.344,.069)],25,10)


def bridge():
    for x in (-.836,.836):
        box(x,0,.291,.323,.71,.582,17)
        box(x,0,.561,.435,.813,.109,21)
    box(0,0,.644,2.197,.596,.096,18)
    for side in (-1,1):
        y = side*.302
        for i in range(6):
            x = -1.02 + i*.34
            rod((x,y,.674 if i%2==0 else 1.228),
                (x+.34,y,1.228 if i%2==0 else .674),.059,26)
        box(0,y,1.229,1.423,.103,.095,25)
    for x in (-.68,0,.68):
        box(x,0,1.23,.062,.645,.065,23)
    for x in (-.838,.838):
        for i in range(3):
            box(x,-.361,.159+.114*i,.221,.025,.04,20)


items = {
    gears: ("Hand crank gear pair", "ratio gears rotation", (1.304,1.586,.615), (-2.679,1.317,0,0)),
    wave: ("Pendulum wave frame", "oscillation period", (1.663,1.649,.711), (-.759,1.403,0,0)),
    pulley: ("Pulley weight display", "counterweight pulley", (1.193,2.004,.471), (1.081,1.408,0,0)),
    flywheel: ("Spoked inertia wheel", "momentum flywheel", (1.352,1.709,.642), (2.816,1.321,0,0)),
    ramp: ("Inclined roller track", "ramp gravity", (1.742,1.319,.648), (-2.78,-1.337,0,0)),
    spring: ("Spring extension gauge", "elasticity displacement", (.518,1.856,.42), (-1.168,-1.296,0,0)),
    balance: ("Hanging pan balance", "lever balance", (1.774,1.314,.471), (.364,-1.293,0,0)),
    bridge: ("Truss bridge demonstrator", "triangle beam load", (2.173,1.239,.72), (2.691,-1.304,0,0)),
}
route = [(-3.95,0),(3.95,0)]
