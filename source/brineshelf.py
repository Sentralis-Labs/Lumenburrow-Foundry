"""Walkable shelves cut into layered sandstone. Author in meters with Z up."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

title = "Tidal Sandstone Walkways"
category = "structure"
theme = ["tidal","sea cave","sandstone"]
U, D, O, H, P, F, S, M, T, A, W = range(len(palette),len(palette)+11)
palette.extend("91513a b66540 d88750 efb875 f6dba0 223343 344959 496575 176673 259699 6cc6b5".split())
sides = (-1,1)


def rock(x,y,z,w,d,h,c,lean=0,n=7):
    # Tapered bedding planes, each slice sheared by its own erosion angle.
    loft([[(x+w*r*cos(tau*i/n+.19)+lean*t,y+d*r*sin(tau*i/n+.19),z+t*h) for i in range(n)]
          for t,r in [(0,.91),(.69,1),(1,.834)]],c)


def stratum(plan,z,h,c):
    loft([[(x,y,z+t) for x,y in plan] for t in (0,h)],c)


def walk(front, rear, color):
    plan = [(-2,-.7),*front,(2,-.7),(2,.7),*rear,(-2,.7)]
    stratum(plan,.517,.203,color)
    for s in sides:
        box(1.852*s,0,.099,.296,1.4,.198,F)
        box(1.852*s,0,.353,.296,1.4,.328,U)


def hollows():
    walk([(-1.14,-.973),(.837,-1.171)],[(1.3,1.32),(-1.12,1.584)],H)
    rock(0,0,0,1.876,.921,.557,S)
    for i,(x,w) in enumerate([(-.764,1.061),(.842,.91)]):
        rock(x,1.271,.084,w,.541,1.104,U,.084)
        rock(x,1.259,1.164,w*.907,.453,.811,O,-.092)
        rock(x,1.291,1.947,w,.615,.256,H)
        for j in range(4):
            u = x+(j-1.5)*.314
            r = (.11,.157,.093,.127)[j]
            rod((u,.758,1.594+.204*sin(j)),(u,1.119,1.594+.204*sin(j)),r,D,7)
            rod((u,.73,1.594+.204*sin(j)),(u,.779,1.594+.204*sin(j)),r*.702,F,7)
    for i in range(6):
        rock((i-2.5)*.478,-.779,.03,.283,.27,.498,S if i%2 else M)


def inlet():
    walk([(-1.673,-.868),(.727,-.99)],[(.395,.997)],O)
    # A low seam of opaque floodwater passing beneath a natural bridge.
    stratum([(-.621,-1.916),(.713,-1.682),(.583,1.827),(-.521,1.934)],0,.201,T)
    for s in sides:
        rock(1.262*s,0,0,.726,1.092,.527,S)
        for j in range(3):
            rock((.811+.207*j)*s,(-1.299+.388*j)*s,0,.398,.425,.297+j*.119,M)
            box(.157*s, (.912+.261*j)*s,.203,.26+.147*j,.034,.014,W)
        rock(.679*s,s*.681,0,.399,.32,.553,F)
    for i in range(5):
        rock(-1.172+.563*i,.859,.643,.273,.153,.154+.081*(i%3),D)


def steps():
    walk([(-.814,-1.019),(.817,-1.013)],[(1.423,1.238),(-1.684,1.223)],H)
    rock(0,0,0,1.935,.793,.542,U)
    for i in range(3):
        y = -1.139-.323*i
        h = .54-.18*i
        w = .721+i*.072
        stratum([(-w,y-.183),(w-.089,y-.183),(w,y+.068),(.651,y+.204),(-.631,y+.204),(-w+.014,y+.126)],0,h,[D,M,S][i])
    for s in sides:
        rock(s*1.167,-1.027,0,.387,.368,.619,D)
        rock(s*1.471,1.272,.433,.352,.551,.657,O)
        rock(s*1.402,1.251,1.038,.351,.428,.183,H)


def fork():
    walk([(-.611,-1.186),(.782,-1.16)],[],O)
    rock(0,0,0,1.946,1.027,.528,S)
    # The third exit meets a rotated bay exactly at depth +2.
    box(0,1.35,.099,1.4,1.3,.198,F)
    box(0,1.35,.353,1.4,1.3,.328,U)
    box(0,1.35,.6185,1.4,1.3,.203,H)
    for s in sides:
        rock(s*.972,1.206,.051,.411,.396,.823,D)
        rock(s*1.038,1.229,.863,.263,.271,.319,H)
    for i in range(4):
        rock((i-1.5)*.457,-.934,.29,.33,.291,.394,U)
    rock(0,-.982,.634,.254,.222,.124,P)


def fins():
    walk([(-1.671,-.89),(.955,-1.117)],[(1.025,1.385),(-1.567,1.105)],H)
    rock(0,-.014,0,1.922,.951,.547,S)
    for i in range(5):
        x = i*.563-1.276
        h = (.921,1.322,1.841,1.535,.747)[i]
        rock(x,1.197,.454,.281,.453,h,U if i%2 else D,.412)
        rock(x+.383,1.197,.421+h,.214,.366,.162,P,.057)
    for i in range(7):
        rock(.141+.367*(i-3),-.946,.039,.293,.235,.514-.046*(i%3),F if i%2 else M)


def seep():
    walk([(-.88,-1.078),(.155,-1.094)],[(.458,1.439),(-.667,1.269)],O)
    rock(0,0,0,1.957,.763,.531,F)
    for i in range(4):
        rock(-.369+.11*i,1.272,.507+.361*i,1.293-.096*i,.548,.392,[U,D,O,H][i],-.142)
    for j in range(3):
        x = -.677+j*.358
        z = (1.786,1.523,1.292)[j]
        box(x,.833,(z+.706)/2,.113+.057*j,.238,z-.706,A if j else T)
        rock(x,.906,.713,.241,.187,.064,W)
    for j in range(3):
        rock(.737+j*.36,-.351,0,.381,.522,.528,S)
    rock(-1.272,-.574,0,.486,.495,.556,M)


def lookout():
    walk([(-1.404,-1.496),(-.231,-1.931),(.962,-1.683)],[(.667,.828)],H)
    for i in range(3):
        rock(-.152,-.648,.175*i,1.688+.069*i,1.088+.061*i,.216,[F,S,D][i])
    for s in sides:
        rock(s*1.583,.169,0,.377,.664,.546,U)
    for i in range(5):
        rock(-.997+.063*sin(i),-1.032,.698+.154*i,.36-.053*i,.259-.032*i,.176,[S,O,M,F,P][i])
    for x in (-.368,.101,.413):
        rock(x,-1.566,.718,.15,.169,.076,P)


def ribbed():
    walk([(-1.643,-1.047),(.942,-1.181)],[(1.33,1.206),(-1.133,1.323)],D)
    # Shoulder ridges cover the sides of a low, wave-worn causeway.
    for i in range(7):
        x = (i-3)*.499
        rock(x,0,0,.371,1.079+.11*(i%2),.561,F if i%2 else S,.089)
        for s in sides:
            h = .156 + .059*((i+int(s))%4)
            rock(x,s*(.951+.033*(i%3)),.676,.184,.243,h,O if i%2 else H,.121)
            rock(x+.085,s*.968,.656+h,.137,.211,.072,P)


items = {
    hollows: ("Honeycomb notch shelf","erosion pockets",None,(-6,0,0,0)),
    inlet: ("Surge inlet span","channel bridge",None,(-2,0,0,0)),
    steps: ("Low tide descent","water steps",None,(2,0,0,0)),
    fork: ("Branch shelf junction","connection spur",None,(6,0,0,0)),
    fins: ("Leaning blade wall","fins sandstone",None,(-6,-4.58,0,0)),
    seep: ("Mineral seep ledge","freshwater trickle",None,(-2,-4.58,0,0)),
    lookout: ("Cairn lookout point","promontory marker",None,(2,-4.58,0,0)),
    ribbed: ("Ribbed reef causeway","parallel ribs",None,(6,-4.58,0,0)),
}
proxies = {fn.__name__:[proxy(0,.36,0,4,.72,1.4)] for fn in items}
proxies["hollows"].append(proxy(0,1.027,-1.251,3.368,2.054,1.021))
proxies["steps"] += [proxy(0,.36,.844,1.4,.72,.288)] + [
    proxy(0,(.54-.18*i)/2,1.149+i*.323,1.36,.54-.18*i,.323) for i in range(3)]
proxies["fork"].append(proxy(0,.36,-1.35,1.4,.72,1.3))
proxies["fins"].append(proxy(.061,1.056,-1.119,2.631,2.112,.727))
proxies["seep"].append(proxy(-.294,.963,-1.226,2.306,1.926,1.023))
proxies["lookout"] += [proxy(-.173,.36,1.09,2.185,.72,.78),
                       proxy(-.993,1.087,1.032,.393,.736,.389)]
route = [(-7.664,0),(7.664,0)]
route_height = 1.643
