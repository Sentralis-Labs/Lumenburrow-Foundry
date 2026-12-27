"""Signal Cabin Building Elements. Original Classic scenery."""
from source.collision import box as proxy
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["rail","signal","cabin"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("242735 483b3a 86584a c38c57 f1cf81 f5e3be 303950 47576a fac339 535764 83a3a5 aa4032".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)

title = "Signal Cabin Building Elements"

def posts():
    box(0,0,2.562,2.2,.214,.176,C)
    for s in sides:
        box(s*1.014,0,1.245,.152,.197,2.49,O)
        box(s*1.009,0,.122,.174,.223,.244,S)
        stud(s*1.009,-.094,2.389,.044)


def bay():
    posts()
    box(0,0,1.221,1.929,.13,2.442,W)
    box(0,-.219,1.759,1.782,.393,1.261,B)
    for i in range(-2,3):
        box(i*.438,-.419,1.745,.061,.069,1.311,W)
    for z in (1.098,2.403):
        box(0,-.244,z,1.941,.492,.132,C)
    for s in sides:
        rod((s*.661,-.045,.623),(s*.661,-.432,1.108),.085,O)


def door():
    posts()
    for s in sides:
        box(s*.834,0,1.238,.268,.144,2.476,W)
        box(s*.772,-.078,1.129,.081,.047,2.258,C)
        for i in range(3):
            box(s*.781,-.091,.242+i*.189,.148,.064,.099,G)
    box(0,0,2.371,1.519,.167,.242,S)
    box(0,-.083,2.366,.876,.043,.144,W)


def louver():
    posts()
    box(0,0,1.233,1.929,.129,2.466,W)
    for s in sides:
        x=.442*s
        box(x,-.078,1.428,.734,.089,1.713,D)
        for i in range(10):
            z=.711+i*.161
            box(x,-.126,z,.688,.1,.117,F)
            box(x,-.179,z-.048,.699,.048,.047,S)
        box(x,-.114,.467,.746,.174,.126,O)


def wires():
    posts()
    box(0,0,1.233,1.929,.134,2.466,C)
    box(0,-.068,1.843,1.877,.038,1.244,W)
    for i in range(-3,4):
        x=.247*i
        rod((x,-.093,.041),(x,-.093,1.544),.051,I,8)
        for z in (.203,.694,1.427):
            box(x,-.11,z,.128,.121,.079,D)
    box(0,-.137,1.733,1.829,.274,.461,S)
    for s in sides:
        stud(.811*s,-.252,1.714)
    box(0,-.276,1.734,.283,.028,.226,G)


def locking():
    for z in (.086,1.105):
        box(0,0,z,2.2,2.194,.172 if z<1 else .19,I)
    for x in sides:
        for y in sides:
            box(.907*x,.923*y,.612,.334,.316,.934,C)
            box(.907*x,.923*y,.258,.355,.335,.202,S)
        rod((.758*x,-.907,.171),(-.758*x,-.913,1.044),.057,S)
    box(0,0,.6,1.571,1.519,.922,O)


def floor():
    box(0,0,.063,2.2,2.2,.126,S)
    for i in range(11):
        box(0,(i-5)*.2,.149,2.194,.195,.062,T if i%2 else H)
    box(0,0,.177,1.192,.962,.019,D)
    for i in range(8):
        box((i-3.5)*.138,0,.189,.095,.877,.021,I)
    for s in sides:
        box(.521*s,0,.202,.062,.261,.021,G)


def roof():
    loft([[(x,y,z) for x,z in [(-1.1,0),(1.1,0),(1.1,.116),(0,.684),(-1.1,.116)]]
          for y in (.995,-.995)],F)
    box(0,0,.66,.195,1.997,.111,S)
    for s in sides:
        box(1.052*s,0,.093,.096,2.2,.101,D)
        for i in range(5):
            x=(i+.45)*.201
            box(x*s,0,.68-.516*x,.064,2.012,.057,S)
    box(-.447,.501,.628,.287,.354,.733,C)
    box(-.447,.501,.966,.339,.421,.09,I)


def gallery():
    box(0,0,.081,2.2,.972,.162,F)
    for i in range(5):
        x=.51*(i-2)
        box(x,-.391,.664,.1,.099,1.054,C)
        stud(x,-.421,.279)
    for z in (.529,1.162):
        box(0,-.391,z,2.197,.121,.092,G if z>1 else S)
    box(0,-.392,.23,2.186,.126,.161,W)


items = {
    bay: ("Projected lookout bay","window",(2.2,2.65,.328),(-3.3,2.312,0,0)),
    door: ("Open cabin entrance","door",(1,1,1),(-1.1,2.312,0,0)),
    louver: ("Twin louver panel","vent",(2.2,2.65,.287),(1.1,2.312,0,0)),
    wires: ("Rodding conduit wall","wire",(2.2,2.65,.326),(3.3,2.312,0,0)),
    locking: ("Locking room plinth","base",(2.2,1.2,2.194),(-3.3,-2.312,0,0)),
    floor: ("Cable hatch floor","grille",(2.2,.18,2.2),(-1.1,-2.312,0,0)),
    roof: ("Chimney roof section","ridge",(2.2,.492,1.991),(1.1,-2.312,0,0)),
    gallery: ("Inspection gallery","rail",(1,1,1),(3.3,-2.312,0,0)),
}
proxies = {
    "door":[proxy(.9*s,1.125,0,.4,2.25,.213) for s in sides]+[proxy(0,2.45,0,2.2,.4,.213)],
    "gallery":[proxy(0,.081,0,2.2,.162,.972),proxy(0,.683,.391,2.2,1.042,.123)],
}
route = [(-4.78,0),(4.78,0)]
