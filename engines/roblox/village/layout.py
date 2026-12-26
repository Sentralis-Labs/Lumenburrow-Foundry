"""Metres in Roblox axes. Positive yaw turns the +Z facade toward +X."""
from source.lockhouse import items


def scene():
    rows = []

    def place(key, x, z, y=0, yaw=0, label="", building=""):
        if "." not in key:
            key = "village." + key
        rows.append([key, x, y, z, yaw, label, building])

    def room(x, z, sign, contents, facing=1):
        turn = 0 if facing == 1 else 180

        def local(key, a, b, height=.125, angle=0, label=""):
            place(key, x+facing*a, z+facing*b, height, turn+angle, label, sign.title())

        for recipe, (_, _, _, poses) in items.items():
            for a, depth, h, yaw in poses if isinstance(poses, list) else [poses]:
                if sign == "GARDEN SHED":
                    if abs(a) == 2.5:
                        continue
                    if abs(a) == 3.85:
                        a = 1.35 if a > 0 else -1.35
                local("lockhouse."+recipe.__name__, a, -depth, h, yaw)
        local("door", 0, 2.6)
        if sign == "GARDEN SHED":
            local("plaque", -1.4835, 1.25, 1.65, -90, sign)
        else:
            local("plaque", -2.48, 2.7335, 1.65, 0, sign)
        if sign in ("BAKERY","GENERAL STORE"):
            local("shade",2.5,2.72,1.96)
        if sign == "BAKERY":
            local("chimney",-2.6,-1.81,2.443)
        for row in contents:
            local(*row)

    room(-12,-9,"BAKERY",[
        ("oven",-2.6,-1.6), ("jamleaf.cooling",2.25,-1.83),
        ("jamleaf.roller",2.501,-1.83,1.025), ("jamleaf.sample",3.036,-1.83,1.025),
        ("jamleaf.kettle",-2.42,1.22), ("capnook.table",2.17,1.21),
        ("loaf",2.17,1.21,.945)])
    room(0,-9,"ORCHARD POST",[
        ("postroom.bench",-2,1.55), ("postroom.scale",-2.39,1.55,1.0425),
        ("postroom.cubbies",-2.6,-1.65), ("postroom.board",2.68,-1.8),
        ("postroom.frame",2.98,1.63), ("parcel",2.04,1.53)])
    room(12,-9,"GENERAL STORE",[
        ("jamleaf.cupboard",-2.47,-1.94), ("jamleaf.sink",2.65,-1.44),
        ("storage",-2.3,1.58), ("crate",2.91,1.75), ("barrel",1.74,1.73),
        ("basket",2.89,1.75,.925)])
    room(-12,9,"PEACH COTTAGE",[
        ("watchroom.bunk",-2.37,-1.59), ("watchroom.charts",2.65,-1.67),
        ("watchroom.desk",0,-1.72), ("capnook.seat",0,-.76,.125,180),
        ("watchroom.stand",-2.25,1.97,.125,180), ("watchroom.stove",3.16,1.45,.125,-90)],-1)
    room(0,9,"ROSE COTTAGE",[
        ("capnook.bed",-2.83,-1.14), ("capnook.table",2.36,-1.2),
        ("capnook.seat",2.36,.08,.125,180), ("storage",-2.57,1.74)],-1)
    room(12,9,"GARDEN SHED",[
        ("graftshop.bench",0,-1.88), ("graftshop.rack",-.91,.13,.125,90),
        ("graftshop.carrier",.92,-.83,.125,-90)],-1)
    place("blushrow.ladder",14.4,9)
    place("graftshop.trench",15.38,7.5)
    place("blushrow.tree",9,9)

    for x in range(-22,23,2):
        place("path",x,0)
    for x in (-12,0,12):
        for sign in (-1,1):
            for z in (2,4):
                place("path",x,sign*z)
            place("path",x,sign*5.65,0,0,"threshold")
            place("cupule.lamp",x+sign*2,sign*4)
    place("pearbell.kiosk",-6,-3.69)
    place("pearbell.letters",-6.347,-2.373,.8385)
    place("pearbell.drop",-3.7,-2.7)
    place("pearbell.trolley",-8.42,-3.2)
    place("pearbell.marker",3,-3)
    place("pearbell.bell",-9,3)
    place("petalshop.awning",6,-3.49)
    place("petalshop.counter",6,-3.502)
    place("petalshop.barrow",8.72,-3.28)
    place("petalshop.board",4.37,-2.37)
    place("petalshop.buckets",6,-2.13)
    place("petalshop.spool",9.48,-5.08)
    place("cupule.trough",6,3.35)
    place("capnook.bench",-6,3.58,0,180)
    place("briarwalk.arch",-18,0,0,90)
    place("gate",18,0,.08,90)
    for s in (-1,1):
        for z in (2,4,6,8,10,12):
            place("fence",18,s*z,0,90)
        for x in (-21,-18,-6,6,21):
            for z in (6,11):
                place("blushrow.tree",x,s*z)
                place("grass",x+.89,s*(z+1))
        place("briarwalk.bank",-6,s*13)
        place("briarwalk.espalier",6,s*13)
        place("briarwalk.obelisk",-18,3*s)
        place("briarwalk.planter",-14.6,4*s)
        place("briarwalk.standard",16.45,4*s)
        place("blushrow.potting",20,3*s)
    place("graftshop.trench",15,13)
    place("blushrow.sling",20,8)
    for x,z in [(-14.45,-5.59),(-2.42,-5.58),(2.52,-5.58),(9.53,-5.58),
                (-9.45,5.48),(-2.5,5.53),(2.51,5.53),(14.83,5.7)]:
        place("briarwalk.bank",x,z,0,180 if z>0 else 0)
    for x,z in [(-21,3),(-21,-3),(-7.3,3.6),(-4.76,3.6),(4.6,3.3),(7.37,3.3),
                (15.2,-4.5),(-15,4.7),(-4.68,-6.4),(16.82,8.7)]:
        place("grass",x,z)
        place("grass",x+.29,z+.34,0,90)
    place("petalshop.awning",14.72,-3.08)
    place("petalshop.counter",14.72,-3.092)
    place("briarwalk.arch",0,-4.17)
    place("briarwalk.standard",-3.45,3.95)
    place("briarwalk.standard",3.43,4.15)
    return rows

