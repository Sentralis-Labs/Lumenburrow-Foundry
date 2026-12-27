"""Arcane ink devices. Each pose illustrates one step of a color routing puzzle."""
from math import sin, cos, pi
from source.mesh import box, loft, palette, pot, rod

category = "structure"
theme = ["fantasy","archive","magic"]
D, O, H, B, G, W, V, L, J, A, R = range(len(palette),len(palette)+11)
palette.extend("2d1930 512535 864336 99602e d59240 fce8ac 512681 9161d5 d89ee9 46b9af c0395c".split())
sides = (-1,1)


def seal(x,y,z,r,c):
    rod((x,y,z),(x,y-.048,z),r,c,8)


def shard(x,y,z,r,h,c):
    pot(x,y,z,[(0,r*.214),(.29*h,r),(.612*h,r), (h,.141*r)],c,5)


def crest(x,y,z,r):
    seal(x,y,z,r,B)
    seal(x,y-.042,z,r*.73,V)
    rod((x,y-.081,z),(x,y-.122,z),r*.417,W,4)


title = "Ink Flow Combination Puzzles"


def drop(x,y,z,r,c):
    pot(x,y,z,[(0,.31*r),(.74*r,r),(1.39*r,.884*r),(2.8*r,.11*r)],c,6)


def pigment():
    # Three suspended pigment phials, tips upwards under the press bar.
    box(0,0,.133,1.521,.731,.266,D)
    for s in sides:
        box(.677*s,.194,.973,.117,.132,1.594,O)
        rod((s*.672,.19,1.679),(0,.19,2.053),.071,G)
    box(0,.19,1.66,1.409,.182,.151,B)
    for x,c in [(-.432,R),(0,V),(.432,A)]:
        box(x,.072,1.635,.103,.376,.086,G)
        pot(x,0,1.273,[(0,.086),(.394,.086)],G,8)
        drop(x,0,.863,.193,c)
        pot(x,0,.653,[(0,.029),(.269,.029)],B,6)
        pot(x,0,.221,[(0,.178),(.117,.178)],G,8)
        pot(x,0,.321,[(0,.146),(.049,.146)],c,8)
        rod((x,0,.341),(x,0,.71),.014,c)
        seal(x,-.349,.136,.086,c)
    crest(0,.186,1.919,.147)


def selector():
    # A diamond fork feeds either one chamber or the other.
    box(0,0,.068,1.366,.697,.136,O)
    box(0,.14,.842,.183,.153,1.454,D)
    for s in sides:
        x = s*.507
        rod((x,.137,.873),(0,.137,1.573),.116,B)
        rod((x,.137,.873),(0,.137,.173),.116,B)
        box(x,.045,.614,.093,.161,.602,H)
        pot(x,0,.128,[(0,.167),(.239,.167)],V if s<0 else A,8)
        rod((0,-.012,1.398),(x,.022,.933),.06,D)
        rod((x,.022,.933),(x,.022,.343),.047,V if s<0 else A,6)
    pot(0,.133,1.521,[(0,.197),(.277,.315)],G,8)
    pot(0,.133,1.782,[(0,.257),(.031,.257)],V,8)
    seal(0,.078,.866,.219,G)
    rod((0,.039,.867),(-.351,-.021,1.099),.051,W)
    seal(0,.034,.866,.102,V)


def measure():
    box(0,0,.107,1.734,.656,.214,O)
    for i,c in enumerate((V,A,R)):
        x = (i-1)*.558
        h = [.781,1.179,.468][i]
        pot(x,0,.183,[(0,.253),(.164,.253)],B,10)
        pot(x,0,.318,[(0,.202),(h,.182)],c,10)
        pot(x,0,.297+h,[(0,.216),(.078,.216)],G,10)
        drop(x,0,.343+h,.095,c)
        for j in range([2,3,1][i]):
            box(x,-.188,.537+.313*j,.167,.062,.042,W)
        box(x,-.311,.113,.196,.117,.083,G)


def coil():
    # A spiral delay line with six luminous junctions.
    pot(0,0,0,[(0,.492),(.121,.492),(.169,.326)],O,10)
    pot(0,0,.132,[(0,.11),(1.694,.11)],D,8)
    def node(j):
        a = pi*j/4
        return (.332*cos(a),.332*sin(a),.239+.064*j)
    for i in range(24):
        rod(node(i),node(i+1),.044,L if i%8<4 else V,6)
        if i%4==0:
            x,y,z = node(i)
            rod((0,0,z),(x,y,z),.029,G)
            pot(x,y,z-.053,[(0,.069),(.118,.069)],J,6)
    rod(node(24),(0,0,1.773),.054,B)
    pot(0,0,1.796,[(0,.176),(.16,.241)],G,8)
    drop(0,0,1.932,.177,A)



def balance():
    # Equal doses tip the mechanism back to horizontal.
    pot(0,0,0,[(0,.433),(.179,.302)],O,8)
    pot(0,0,.14,[(0,.184),(1.452,.068)],B,8)
    box(0,0,1.49,1.463,.123,.117,G)
    crest(0,-.053,1.48,.142)
    for s in sides:
        x = s*.604
        for t in sides:
            rod((x,0,1.497),(x,t*.222,.626),.027,G)
        pot(x,0,.534,[(0,.118),(.099,.276)],H,8)
        pot(x,0,.61,[(0,.227),(.059,.227)],B,8)
        drop(x,0,.647,.193,A if s>0 else R)


def clock():
    # Twin ink cones show the last seconds to enter a combination.
    for z in (0,1.626):
        pot(0,0,z,[(0,.527),(.134,.527)],O,8)
        pot(0,0,z+.094,[(0,.552),(.063,.552)],G,8)
    for s in sides:
        box(s*.446,0,.859,.103,.127,1.572,B)
        crest(s*.446,-.052,.901,.116)
    pot(0,0,.129,[(0,.342),(.719,.059)],L,10)
    pot(0,0,.829,[(0,.099),(.148,.099)],G,8)
    pot(0,0,.943,[(0,.049),(.703,.357)],V,10)
    pot(0,0,.237,[(0,.321),(.094,.296)],A,10)
    for z,r in [(.383,.268),(.519,.213),(.667,.158)]:
        pot(0,0,z,[(0,r),(.032,r)],W,10)


def path():
    # Three sliding bridge handles join illuminated ink channels.
    for s in sides:
        box(.626*s,0,.089,.231,.786,.178,D)
        box(.626*s,.131,.69,.149,.158,1.221,H)
    box(0,.084,1.205,1.641,.179,1.428,O)
    for z in (.532,1.893):
        box(0,.034,z,1.741,.215,.116,G)
    for i,c in enumerate((V,A,R)):
        x = (i-1)*.507
        z = [.99,1.284,.716][i]
        box(x,-.023,1.143,.35,.066,1.101,D)
        box(x,-.065,1.143,.056,.052,1.073,c)
        for j in range(3):
            seal(x-.1,-.045,.716+.284*j,.043,W)
        box(x,-.101,z,.276,.125,.138,B)
        seal(x,-.156,z,.081,c)
        drop(x,-.038,1.687,.066,c)


def vault():
    # Ink drops fill the triangular seal on a closed prize vault.
    box(0,0,.101,1.502,.946,.202,O)
    box(0,0,.622,1.268,.837,.889,D)
    box(0,0,1.073,1.357,.892,.111,H)
    box(0,0,1.169,1.234,.833,.142,V)
    for s in sides:
        box(.559*s,0,.632,.109,.887,.922,B)
        rod((s*.523,-.43,.242),(0,-.43,1.051),.051,G)
        rod((s*.491,0,1.201),(0,0,1.452),.063,B)
    rod((-.513,-.43,.242),(.513,-.43,.242),.049,G)
    crest(0,-.409,.532,.204)
    for x,z,c in [(-.478,.294,V),(0,1.038,A),(.478,.294,R)]:
        seal(x,-.462,z,.123,c)


items = {
    pigment: ("Pigment drip press","color supply",(1.511,2.013,.731),(-3,1.824,0,0)),
    selector: ("Diamond flow selector","fork",(1.32,1.792,.619),(-1,1.824,0,0)),
    measure: ("Three ink gauges","dose clue",(1.734,1.538,.636),(1,1.824,0,0)),
    coil: ("Ink delay spiral","timing",(.861,2.127,.861),(3,1.824,0,0)),
    balance: ("Drop counterbalance","comparison",(1.514,1.52,.749),(-3,-1.824,0,0)),
    clock: ("Ink countdown glass","timer",(.979,1.783,.979),(-1,-1.824,0,0)),
    path: ("Sliding channel bridges","combination",(1.641,1.928,.655),(1,-1.824,0,0)),
    vault: ("Tricolor seal vault","reward",(1.422,1.324,.942),(3,-1.824,0,0)),
}
route = [(-4.5,0),(4.5,0)]
