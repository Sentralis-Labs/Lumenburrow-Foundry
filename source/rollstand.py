from source.mesh import box, rod, pot, palette

title = "Marble Run Trestles and Supports"
theme = ["modern", "toy", "marble run"]
category = "structure"
palette.extend("30334a 98532d c57e42 e3a158 f2c889 ffe6b3 e95038 187678 238986 d8942a".split())


def saddle(x,z,w=.075):
    box(x,0,z-.007,w,.108,.014,23)
    for s in (-1,1):
        box(x,s*.048,z+.002,w,.011,.016,24)


def pier():
    pot(0,0,0,[(0,.063),(.016,.063),(.028,.039),(.082,.033),(.091,.042)],20,8)
    saddle(0,.1)


def trestle():
    for s in (-1,1):
        box(s*.052,0,.008,.042,.126,.016,18)
        for d in (-1,1):
            rod((s*.052,d*.047,.012),(s*.019,d*.034,.188),.012,20)
        box(s*.037,0,.09,.019,.113,.015,22)
    saddle(0,.2)


def truss():
    for s in (-1,1):
        for d in (-1,1):
            y=.041*d
            box(s*.106,y,.046,.028,.023,.092,18)
            rod((s*.106,y,.029),(0,y,.087),.011,19)
        saddle(s*.106,.1)
    for d in (-1,1):
        box(0,d*.041,.081,.222,.016,.018,20)


def cantilever():
    box(-.031,0,.009,.201,.117,.018,18)
    box(-.108,0,.104,.026,.096,.192,19)
    box(-.053,0,.174,.134,.085,.026,20)
    for s in (-1,1):
        rod((-.108,s*.034,.048),(.013,s*.034,.175),.009,22)
    saddle(0,.2)


def riser():
    for i in range(3):
        x=(i-1)*.118
        z=.1*(i+1)
        box(x,0,(z-.011)/2,.087,.082,z-.011,20)
        saddle(x,z,.09)
        for j in range(i+1):
            box(x,-.043,.039+j*.091,.034,.011,.034,22)
    box(0,0,.012,.346,.114,.024,18)


def arch():
    for s in (-1,1):
        box(s*.106,0,.074,.047,.094,.148,20)
        box(s*.106,0,.014,.07,.115,.028,18)
        for d in (-1,1):
            rod((s*.106,d*.039,.116),(s*.045,d*.039,.175),.012,22)
    box(0,0,.165,.262,.085,.049,19)
    saddle(0,.2,.25)


def tripod():
    for x,y in ((0,.073),(-.062,-.048),(.062,-.048)):
        pot(x,y,0,[(0,.027),(.019,.027)],17,8)
        rod((x,y,.014),(0,0,.289),.016,19,6)
    pot(0,0,.253,[(0,.028),(.039,.036)],22,8)
    saddle(0,.3)


def tower():
    for s in (-1,1):
        for d in (-1,1):
            box(.042*s,.042*d,.146,.021,.021,.292,18)
        for i in range(3):
            rod((-.042,.042*s,i*.091+.011),(.042,.042*s,i*.091+.102),.008,20)
        box(.042*s,0,.012,.036,.144,.024,17)
    for z in (.095,.187):
        box(0,0,z,.108,.108,.016,22)
    saddle(0,.3,.111)


items = {
    pier: ("Round pedestal","pier",None,(-.579,.591,0,0)),
    trestle: ("Splayed trestle","legs",None,(-.217,.591,0,0)),
    truss: ("Low truss span","span",None,(.203,.591,0,0)),
    cantilever: ("Offset support","cantilever",None,(.659,.591,0,0)),
    riser: ("Tiered stand","riser",None,(-.642,-.594,0,0)),
    arch: ("Overpass portal","arch",None,(-.162,-.594,0,0)),
    tripod: ("Tripod stand","tripod",None,(.277,-.594,0,0)),
    tower: ("Lattice tower","bracing",None,(.666,-.594,0,0)),
}
route = [(-1.473,0),(1.473,0)]
