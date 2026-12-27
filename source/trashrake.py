"""Debris machinery on 2 m bolted sills, author Z up in meters."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

palette.extend("222537 34374b 4c5261 707982 9ca7a1 cbd1bb 14515a 26757b 439f97 b06134 d78b3b f5be63 8e3d2e c35735 322726 553732".split())
title = "Waterworks Debris Machinery"
theme = ["dungeon", "waterworks", "machinery"]
category = "structure"


def sill():
    box(0,0,.071,2,1.5,.142,17)
    box(0,0,.163,1.897,1.393,.079,18)
    for side in (-1,1):
        box(0, side*.661, .159, 2, .121, .114, 16)
        for x in (-.871,.871):
            pot(x,side*.661,.195,[(0,.054),(.059,.054)],26,6)


def axle(x,y,z,length,radius,color,n=10):
    rod((x-length/2,y,z),(x+length/2,y,z),radius,color,n)


def rake():
    sill()
    # Rake head captured halfway along a pair of inclined runners.
    for side in (-1,1):
        x = side*.712
        box(x,.381,1.138,.123,.189,1.943,22)
        rod((x,-.532,.184),(x,.394,2.108),.097,23)
        box(x,.346,2.017,.243,.318,.229,17)
        axle(side*.767,.327,2.031,.219,.152,25)
        rod((x,.227,2.029),(x,-.32,1.013),.027,16,6)
    axle(0,.326,2.029,1.571,.093,19)
    for i in range(9):
        x = (i-4)*.145
        rod((x,-.513,.196),(x,.366,1.998),.041,18)
        rod((x,-.313,.994),(x,-.592,.847),.046,26)
    box(0,-.299,1.018,1.553,.173,.144,25)
    for side in (-1,1):
        box(side*.687,-.211,1.045,.161,.353,.271,16)


def trommel():
    sill()
    # Longitudinal slats leave clear openings between three circular hoops.
    for x in (-.724,.724):
        box(x,0,.648,.142,.268,.949,22)
        for side in (-1,1):
            rod((x,side*.477,.162),(x,0,.936),.081,23)
        axle(x,0,1.047,.236,.163,25,12)
    axle(0,0,1.047,1.795,.085,17)
    for i in range(12):
        y,z = .552*cos(i*tau/12), .552*sin(i*tau/12)
        axle(0,y,1.047+z,1.247,.064,19,6)
        if i%3==0:
            for x in (-.571,.571):
                rod((x,0,1.047),(x,y,1.047+z),.053,18)
    for x in (-.562,0,.562):
        def edge(i):
            a=i*tau/12
            return [(x+dx,r*cos(a),1.047+r*sin(a))
                    for dx,r in ((-.047,.506),(.047,.506),(.047,.628),(-.047,.628))]
        for i in range(12):
            loft([edge(i),edge(i+1)],26 if x else 22)


def cyclone():
    sill()
    # Narrow grit discharge under a high tangential intake.
    for i in range(3):
        a = tau*i/3
        x,y = cos(a),sin(a)
        rod((.618*x,.618*y,.172),(.436*x,.436*y,1.58),.081,17,6)
        pot(.618*x,.618*y,.167,[(0,.11),(.111,.11)],19,8)
    pot(0,0,.433,[(0,.116),(.218,.121),(1.097,.508),(1.717,.508)],23,12)
    for z in (1.517,2.094):
        pot(0,0,z,[(0,.552),(.123,.552)],25,12)
    pot(0,0,2.148,[(0,.251),(.326,.251),(.357,.294),(.439,.294)],17,12)
    pot(0,0,2.558,[(0,.197),(.039,.197)],16,12)
    pot(0,0,.33,[(0,.149),(.155,.149)],26,8)
    box(-.547,-.273,1.814,.664,.283,.311,22)
    box(-.873,-.273,1.814,.094,.392,.413,18)
    box(-.923,-.273,1.814,.013,.249,.251,16)


def jaws():
    sill()
    # Interleaved teeth on the two breaker shafts below the hopper.
    for x in (-.711,.711):
        box(x,0,.849,.149,1.144,1.348,22)
        for y in (-.297,.297):
            axle(x,y,1.077,.271,.154,26,8)
            axle(x,y,1.077,.329,.064,16,8)
    for side in (-1,1):
        y = side*.295
        axle(0,y,1.077,1.412,.129,16)
        for i in range(5):
            x = (i-2)*.24 + side*.057
            axle(x,y,1.077,.109,.321,19,7)
            box(x,y,1.351,.098,.147,.157,20)
        rod((-.743,side*.581,1.416),(.743,side*.581,1.416),.074,25)
    box(0,0,.406,1.38,.913,.241,17)
    box(0,-.494,.474,1.233,.21,.074,25)
    box(0,.511,.773,1.381,.062,.513,18)


def rinse():
    sill()
    for side in (-1,1):
        box(side*.718,0,.724,.133,.178,1.089,22)
        rod((side*.718,-.489,.187),(side*.718,0,1.063),.073,18)
    axle(0,0,1.235,1.653,.101,23)
    for i in range(5):
        x = (i-2)*.291
        pot(x,0,.932,[(0,.095),(.074,.061),(.218,.061)],26,8)
        for j in (-1,1):
            rod((x,0,.951),(x+.068*j,-.124,.539),.017,24)
    box(0,0,.341,1.379,1.018,.305,17)
    for i in range(9):
        box((i-4)*.143,0,.51,.071,.951,.089,19)
    box(0,-.482,.501,1.438,.083,.126,25)
    axle(.794,0,1.235,.154,.144,25)


def discs():
    sill()
    # Offset paddles lift floating weed onto a stripping comb.
    for x in (-.798,.798):
        box(x,0,.533,.113,.173,.687,17)
        for y in (-.381,.381):
            rod((x,y,.155),(x,0,.797),.075,22)
        axle(x,0,.806,.202,.129,26)
    axle(0,0,.806,1.831,.079,18)
    for i in range(6):
        x = (i-2.5)*.219
        axle(x,0,.806,.071,.319,22 if i%2 else 23,10)
        for k in range(4):
            a = tau*(k/4+i/19)
            rod((x,.252*cos(a),.806+.252*sin(a)),
                (x,.511*cos(a),.806+.511*sin(a)),.084,26)
    for x in (-.605,.605):
        box(x,-.553,.355,.091,.091,.391,17)
    box(0,-.557,.573,1.384,.118,.122,19)
    for i in range(5):
        box((i-2)*.219,-.405,.6,.067,.355,.067,20)


def wringer():
    sill()
    for x in (-.719,.719):
        box(x,.065,.846,.163,.248,1.347,22)
        box(x,0,.252,.241,.849,.165,17)
        box(x,.065,1.493,.251,.331,.083,19)
        pot(x,.065,1.492,[(0,.051),(.224,.051),(.263,.104),(.329,.104)],26,8)
    for z,color in [(.692,18),(1.119,27)]:
        axle(0,.063,z,1.748,.117,17)
        axle(0,.063,z,1.225,.216,color,12)
        for x in (-.556,.556):
            axle(x,.063,z,.069,.228,25,12)
    for side in (-1,1):
        rod((side*.547,-.377,.196),(side*.547,-.345,.793),.047,17)
    box(0,-.393,.796,1.293,.457,.086,19)
    for x in (-.614,.614):
        box(x,-.397,.873,.059,.463,.16,22)


def ram():
    sill()
    # Horizontal compression chamber with a sliding jaw and slotted outlet.
    box(.23,0,.469,1.362,.916,.548,17)
    for y in (-.408,.408):
        box(.376,y,.961,1.074,.091,.551,22)
        for i in range(5):
            box(.041+i*.166,y*1.119,.973,.061,.047,.316,16)
    box(.872,0,.976,.102,.967,.589,18)
    for z in (.816,1.081):
        box(.938,0,z,.076,.531,.064,25)
    box(-.652,0,.621,.151,.813,.874,22)
    axle(-.591,0,.955,.611,.224,25)
    axle(-.139,0,.955,.433,.087,20)
    box(.076,0,.963,.095,.721,.429,26)
    for i in range(3):
        axle(-.752+i*.181,0,.955,.049,.243,17,12)


items = {
    rake: ("Traveling rake head", "bar screen comb", (1.901,2.153,1.23), (-3,2,0,0)),
    trommel: ("Slotted drum screen", "trommel rotary sieve", (1.931,1.675,1.253), (-1,2,0,0)),
    cyclone: ("Grit separator cone", "hydrocyclone sediment", (1.856,2.582,1.25), (1,2,0,0)),
    jaws: ("Twin shaft breaker", "teeth shredder debris", (1.919,1.493,1.18), (3,2,0,0)),
    rinse: ("Spray bar wash deck", "nozzle sorting wash", (1.896,1.371,1.2), (-3,-2,0,0)),
    discs: ("Weed stripping rotor", "comb plant paddle", (1.922,1.349,1.217), (-1,-2,0,0)),
    wringer: ("Dewatering roller press", "compression rollers", (1.891,1.804,1.269), (1,-2,0,0)),
    ram: ("Screenings compactor", "plunger ram waste", (1.954,1.251,1.18), (3,-2,0,0)),
}
sockets = {"left": (-1,.071,0), "right": (1,.071,0)}
route = [(-4.611,0),(4.611,0)]
