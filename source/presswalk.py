"""Presswalk. Street news in navy, vermilion and warm newsprint."""
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
category="structure"
theme=["modern","urban"]
title="Presswalk   /   City newsstand"
palette.extend("19273c 243853 385674 6593a7 8ab4c2 e8dcba fbf2da d65238 f17c46 efb842 4b867e 91b69d".split())
sides=(-1,1)


def paper(x,y,z,c):
    box(x,y,z,.303,.047,.378,22)
    box(x,y-.024,z+.121,.261,.011,.048,c)
    box(x-.054,y-.024,z-.027,.133,.012,.149,19)
    for j in range(4):
        box(x+.084,y-.025,z+.029-.038*j,.083,.013,.013,17)


def rack():
    box(0,0,.087,.782,.521,.174,16)
    box(0,.168,.711,.765,.11,1.328,18)
    for j in range(3):
        z=.197+j*.399
        y=-.174+j*.098
        box(0,(y+.153)/2,z,.791,.259-y,.063,17)
        for s in sides:
            paper(s*.174,y,z+.213,(23,17,26)[j])
        box(0,y-.053,z+.071,.783,.034,.104,23)
    box(0,.093,1.425,.841,.353,.1,23)


def canopy():
    for s in sides:
        box(1.151*s,0,1.101,.086,.112,2.202,17)
        box(1.151*s,0,.077,.264,.916,.154,16)
        rod((1.151*s,0,1.773),(1.151*s,-.575,2.059),.043,18)
    for i in range(9):
        x=(i-4)*.29
        c=22 if i%2 else 23
        loft([[(u,y,z) for y,z in [(-.709,2.012),(.479,2.304),(.479,2.373),(-.709,2.081)]]
              for u in (x-.145,x+.145)],c)
        box(x,-.694,1.943,.29,.042,.177,c)


def window():
    box(0,0,.477,1.913,.711,.954,17)
    for j in range(9):
        box((j-4)*.198,-.364,.493,.183,.029,.721,18)
    box(0,-.117,.986,2.036,1.073,.117,21)
    for s in sides:
        box(.911*s,.231,1.539,.101,.137,1.108,17)
        box(.686*s,-.221,1.119,.432,.439,.148,22)
        box(.686*s,-.221,1.197,.081,.442,.014,23)
    box(0,.226,2.057,1.997,.206,.231,23)
    for j in range(5):
        box((j-2)*.119,.117,2.061,.077,.022,.102,22 if j!=2 else 25)


def parcel():
    box(0,0,.091,.716,.496,.182,16)
    box(0,0,.878,.764,.557,1.452,26)
    for j in range(3):
        z=.413+j*.471
        box(0,-.286,z,.689,.039,.421,27)
        box(.222,-.321,z,.154,.034,.082,16)
        box(.247,-.341,z,.054,.017,.032,25)
        box(-.208,-.311,z+.117,.152,.022,.068,22)
    box(0,0,1.625,.834,.622,.077,17)


def folding():
    for s in sides:
        for t in sides:
            rod((.351*s,t*.348,.034),(.351*s,0,1.229),.04,18)
            box(.351*s,t*.348,.032,.116,.129,.064,16)
    box(0,0,1.199,.836,.154,.141,23)
    for j in range(2):
        y=-.299+.128*j
        z=.267+.424*j
        box(0,y,z,.801,.183,.059,18)
        for s in sides:
            paper(.161*s,y-.016,z+.213,26 if j else 23)
        box(0,y-.084,z+.081,.785,.043,.067,17)


def returns():
    box(0,0,.061,.822,.622,.122,16)
    box(0,0,.492,.779,.589,.797,18)
    box(0,0,.947,.836,.644,.142,25)
    box(0,0,1.068,.739,.499,.129,17)
    box(0,0,1.146,.859,.657,.073,25)
    box(0,-.304,.538,.506,.033,.263,21)
    for j in range(3):
        box(-.04,-.325,.476+.061*j,.298,.012,.019,17)
    for s in sides:
        box(.414*s,0,.736,.064,.295,.093,16)


items={
    rack:("Periodical rack","daily papers",(.781,1.468,.516),(-3.769,.852,0,16)),
    canopy:("Striped awning","rain canopy",None,(-1.891,1.063,0,0)),
    window:("Sales window","street counter",(1.912,1.039,.829),(-1.891,1.063,0,0)),
    parcel:("Parcel box","locker column",(.764,1.656,.566),(1.237,1.077,0,-5)),
    folding:("Folding rack","paper display",(.787,1.241,.699),(-1.409,-1.186,0,17)),
    returns:("Return bin","paper recycling",(.813,1.154,.61),(1.371,-1.072,0,-9)),
}
proxies={"canopy":[proxy(1.151*s,1.114,0,.105,2.228,.126) for s in sides]+
                    [proxy(0,2.111,.106,2.61,.469,1.19)]}
route=[(0,2.073),(0,-2.115)]
