"""Vanilla grove display, Z up in meters. All meshes show static poses."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

palette.extend("41282b 6a3a29 975734 c68142 e0ae60 244939 32734c 59954a 90b753 eddf9b fff6d7 ffc453 d87831 213d45 419e9c a4d7bf d76246".split())
title = "Vanilla Orchid Supports and Tools"
theme = ["classic", "vanilla", "orchid", "grove"]
category = "furniture"


def blade(x,y,z,dx,dz,width,color,thick=.023):
    # A pointed, fleshy leaf or petal in front elevation.
    d = (dx*dx + dz*dz)**.5
    u,v = -dz/d*width,dx/d*width
    outline = [(-.033,0),(.29,-.81),(.69,-1),(1,0),(.52,.976)]
    loft([[(x+t*dx+k*u, y+h, z+t*dz+k*v) for t,k in outline]
          for h in (thick/2,-thick/2)],color)


def bloom(x,y,z,r):
    for i in range(5):
        angle = tau*(.25+i/5)
        blade(x,y,z,cos(angle)*r,sin(angle)*r,.292*r,25+i%2,.092*r)
    rod((x,y+.031,z),(x,y-.044,z),r*.31,26,8)
    rod((x,y-.033,z),(x,y-.067,z-.029),r*.213,27,6)


def blossom():
    # Two flowering nodes on a rough coir support.
    pot(0,0,0,[(0,.194),(.27,.147),(1.751,.103)],18,8)
    for z in (.291,1.58):
        pot(0,0,z,[(0,.156),(.068,.156)],20,6)
    rod((0,-.109,.133),(0,-.136,1.663),.034,22,6)
    for i,side in enumerate([-1,1,-1,1,-1,1,-1]):
        blade(0,-.154,.331+i*.204,side*(.314+.09*(i%3)),.197 if i%3 else -.089,.099,22+i%3)
    for x,z in [(-.212,.956),(.19,1.419)]:
        rod((0,-.138,z-.097),(x,-.219,z),.027,23)
        bloom(x,-.221,z,.162)


def loop():
    # Suspended racemes under a returning vine.
    for side in (-1,1):
        box(side*.721,0,.852,.116,.139,1.704,18)
        box(side*.721,0,.123,.191,.232,.246,16)
        rod((side*.721,0,1.197),(side*.371,0,1.626),.061,19)
    box(0,0,1.642,1.711,.174,.125,17)
    nodes=[(-.724,-.092,.163),(-.665,-.093,1.48),(-.413,-.136,1.624),
           (.36,-.136,1.624),(.704,-.092,1.517),(.741,-.092,.468)]
    for a,b in zip(nodes,nodes[1:]):
        rod(a,b,.034,22)
    for side in (-1,1):
        for z in (.647,1.011):
            blade(side*.706,-.104,z,-side*.32,.164,.094,23 if z<1 else 22)
        blade(side*.248,-.145,1.632,side*.31,.217,.086,24)
    for i,x in enumerate([-.361,.016,.366]):
        for j in (-1,0,1):
            rod((x,-.144,1.63),(x+j*.083,-.174,1.221+.042*((i+j)%3)),.026,21+(i+j)%3,5)


def roots():
    # A leaning bark ladder with visible cream aerial roots.
    for side in (-1,1):
        box(side*.528,0,.047,.178,.641,.094,16)
        rod((side*.528,-.226,.064),(side*.528,.168,1.511),.074,18)
        rod((side*.528,.266,.068),(side*.528,.168,1.489),.056,17)
    for i in range(5):
        box(0,-.163+.079*i,.328+.282*i,1.189,.113,.13,19)
    path=[(-.348,-.221,.338),(.267,-.148,.608),(-.262,-.073,.888),
          (.263,.005,1.177),(-.218,.089,1.458)]
    for i,(a,b) in enumerate(zip(path,path[1:])):
        rod(a,b,.042,21,6)
        x,y,z=b
        side = 1 if x>0 else -1
        blade(x,y-.026,z,side*.305,.177,.085,23)
        blade(x,y-.028,z,-side*.225,.092,.077,24)
        rod((x,y,z),(x+.04,y-.187,z-.314),.016,25)


def lowering():
    # A hand windlass with slack tie loops for lowering long vines.
    for x in (-.681,.681):
        box(x,0,.643,.139,.163,1.286,18)
        box(x,0,.065,.217,.603,.13,17)
        rod((x,-.243,.104),(x,0,.608),.054,19)
    box(0,0,.351,1.337,.083,.109,17)
    rod((-.83,0,1.112),(.934,0,1.112),.076,20,8)
    for x in (-.385,0,.385):
        rod((x-.096,0,1.112),(x+.096,0,1.112),.12,22,8)
        for s in [-1,1]:
            rod((x+s*.067,-.073,1.114),(x+s*.045,-.098,.611),.018,25)
        box(x,-.098,.602,.157,.067,.057,19)
        box(x,-.121,.552,.08,.032,.088,32)
    box(.885,0,.967,.058,.068,.371,29)
    rod((.869,0,.794),(1.078,0,.794),.042,28,8)


def tally():
    # Pollination ledger with an attached sliding bead rail.
    for x in (-1.159,1.159):
        for y in (-.318,.318):
            box(x,y,.451,.131,.128,.902,17)
            box(x,y,.067,.152,.158,.134,16)
        box(x,0,.235,.106,.693,.092,18)
    box(0,.296,.36,2.299,.078,.138,18)
    box(0,0,.904,2.609,.902,.088,19)
    for x in (-.566,.566):
        box(x,.368,1.121,.069,.071,.38,17)
    for i in range(2):
        z=1.054+i*.173
        rod((-.568,.368,z),(.568,.368,z),.018,29)
        for j in range(5):
            x=-.439+.108*j+(.439 if j>i+1 else 0)
            rod((x-.039,.368,z),(x+.039,.368,z),.066,27 if i else 30,6)


def splints():
    # Open kit with fine picks tucked behind individual leather loops.
    box(0,0,.012,.487,.333,.024,17)
    box(0,.004,.024,.45,.278,.012,19)
    for i in range(5):
        x = (i-2)*.081
        rod((x,-.117,.048),(x,.017,.048),.019,29 if i%2 else 22,6)
        rod((x,-.007,.048),(x,.12,.048),.009,25)
        box(x,-.039,.048,.065,.039,.047,18)
        box(x,-.039,.072,.04,.025,.008,27)
    rod((-.239,.156,.035),(.239,.156,.035),.033,18,8)
    box(-.239,0,.022,.058,.092,.014,28)


def loupe():
    pot(0,0,0,[(0,.134),(.036,.134),(.062,.098)],29,10)
    rod((0,0,.042),(-.135,0,.226),.022,19,8)
    rod((-.135,0,.216),(-.123,0,.363),.019,29,8)
    rod((-.137,.044,.334),(-.137,-.044,.334),.041,27,8)
    rod((0,.021,.339),(0,-.021,.339),.147,19,16)
    rod((0,-.018,.339),(0,-.026,.339),.122,30,16)
    rod((0,-.023,.339),(0,-.032,.339),.103,31,12)
    rod((-.043,-.029,.378),(-.043,-.037,.378),.028,26,8)


def cradle():
    box(0,0,.022,.413,.209,.044,18)
    for x in (-.149,.149):
        box(x,0,.119,.042,.076,.211,17)
        rod((x,.043,.218),(x,-.041,.218),.035,27,8)
    rod((-.167,0,.218),(.167,0,.218),.022,21,8)
    for x in (-.091,.091):
        rod((x,0,.218),(x,-.043,.203),.031,23,6)
    bloom(0,-.048,.232,.146)
    box(0,-.106,.029,.203,.019,.037,25)


items = {
    blossom: ("Flowering coir post", "bloom orchid coir", (.32,1.752,.32), (-2.389,1.092,0,0)),
    loop: ("Hanging pod loop", "bean vanilla vine", (1.53,1.701,.257), (-.923,1.19,0,0)),
    roots: ("Aerial root ladder", "root trellis climbing", (1.196,1.497,.492), (.872,1.073,0,0)),
    lowering: ("Vine lowering windlass", "tie crank support", (1.518,1.266,.338), (2.663,1.148,0,0)),
    tally: ("Pollination tally bench", "beads records pollination", (2.601,.948,.899), (.147,-1.268,0,0)),
    splints: ("Bamboo pollination picks", "flower hand tool", None, (-.646,-1.374,.948,0)),
    loupe: ("Orchid inspection lens", "magnify bloom", None, (.113,-1.372,.948,0)),
    cradle: ("Blossom teaching cradle", "orchid sample", None, (.841,-1.363,.948,0)),
}
route = [(-3.601,0),(3.821,0)]
