"""Bakehouse Chimneys and Hoods. Two-meter framing and replaceable chimney caps."""
from math import cos, pi, sin
from source.collision import box as proxy
from source.mesh import box, loft, palette, pot, rod

title = "Bakehouse Chimneys and Hoods"
theme = ["medieval", "bakehouse", "chimney"]
category = "structure"
palette.extend("432c27 6f3b24 a45c2f d58a49 f3ddb2 d2b993 363543 4d5362 6d7788 282331 883828 b54d2e da7347 ecab54 c38d55 796459".split())
sides = (-1, 1)


def rectangle(x, z, w, d):
    return [(x+i*w*.5, j*d*.5, z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]


def canopy():
    box(0,0,.089,1.918,1.286,.178,23)
    box(0,.483,.724,1.712,.185,1.136,21)
    for s in sides:
        box(s*.797,.005,.724,.218,1.145,1.125,20)
        box(s*.795,-.526,.733,.193,.193,1.175,17)
        for i in range(4):
            box(s*.798,-.592,.311+i*.237,.234,.103,.094,18)
        box(s*.797,-.41,1.179,.256,.534,.136,19)
        rod((s*.794,-.524,.903),(s*.557,-.515,1.222),.091,18,4)
    box(0,0,1.289,1.992,1.363,.168,17)
    box(0,-.689,1.295,1.867,.04,.076,19)
    loft([rectangle(0,1.353,1.933,1.24),rectangle(0,1.748,.562,.53)],20)
    box(0,0,1.767,.549,.548,.066,21)
    box(0,0,.205,1.255,.741,.076,22)
    for i in range(8):
        box((i-3.5)*.15,-.02,.258,.086,.714,.049,25)
    for s in sides:
        for j in range(3):
            box(s*(.153+j*.282),-.38,.302,.122,.052,.109,24)


def bell():
    for s in sides:
        box(s*.862,0,.094,.264,1.054,.188,23)
        box(s*.862,0,.773,.147,.178,1.298,17)
        box(s*.862,0,.364,.237,.275,.38,18)
        for y in sides:
            rod((s*.86,0,1.025),(s*.86,y*.524,1.43),.069,18,4)
        box(s*.862,0,1.449,.21,1.274,.131,19)
    box(0,0,1.468,1.968,.173,.133,17)
    pot(.24,0,1.057,[(0,.651),(.067,.661),(.564,.235),(.681,.222)],27,12)
    pot(.24,0,1.038,[(0,.679),(.077,.679)],22,12)
    pot(.24,0,1.488,[(0,.377),(.053,.334)],29,12)
    for i in range(12):
        a = i*pi/6
        rod((.24+.651*cos(a),.651*sin(a),1.091),(.24+.236*cos(a),.236*sin(a),1.625),.021,29,6)
    box(.24,0,1.753,.503,.503,.094,22)


def cleanout():
    box(0,0,.4,.48,.48,.8,20)
    for z in (.064,.739):
        box(0,0,z,.566,.566,.109,21)
    box(0,-.247,.383,.358,.077,.401,22)
    box(0,-.293,.373,.296,.045,.333,23)
    for z in (.276,.463):
        box(-.131,-.318,z,.118,.039,.052,24)
    rod((.081,-.31,.39),(.081,-.359,.39),.031,29,8)
    rod((.081,-.352,.39),(.081,-.352,.286),.024,30,8)
    for i in range(3):
        box(.24,0,.269+i*.117,.041,.338,.036,21)


def elbow():
    loft([rectangle(.24,0,.48,.48),rectangle(.24,.164,.48,.48)],22)
    loft([rectangle(.24,.159,.48,.48),rectangle(0,.65,.48,.48)],24)
    loft([rectangle(0,.644,.48,.48),rectangle(0,.8,.48,.48)],22)
    for x,z in [(.24,.149),(0,.663)]:
        box(x,0,z,.547,.559,.088,17)
        for s in sides:
            box(x+s*.169,-.282,z,.056,.035,.052,29)
    for s in sides:
        rod((.24+s*.193,-.238,.155),(s*.193,-.238,.656),.035,22,6)
    box(.117,.247,.399,.334,.09,.179,18)


def flashing():
    # Four planar slate fields leave a true 480 mm square opening.
    def pitch(x0,x1,y0,y1,h,t,c):
        loft([[(x,y,(1+y)*.5+z) for x,y in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]]
              for z in (h,h+t)],c)
    for x0,x1,y0,y1 in [(-1,-.24,-1,1),(.24,1,-1,1),(-.24,.24,-1,-.24),(-.24,.24,.24,1)]:
        pitch(x0,x1,y0,y1,0,.101,22)
        for i in range(4):
            a = y0+(y1-y0)*i/4
            b = y0+(y1-y0)*(i+1)/4
            pitch(x0+.006,x1-.006,a+.005,b-.005,.098,.042,23+i%2)
    for x in (-.367,.24):
        pitch(x,x+.127,-.371,.371,.105,.084,28)
    for y in (-.371,.24):
        pitch(-.24,.24,y,y+.131,.098,.09,27)
    box(0,-.952,.072,2,.096,.144,18)


def sleeve():
    # Flashing contact is between 0.38 and 0.81 above the eaves.
    box(0,0,.6,.48,.48,1.2,26)
    for z in (.058,.289,.907,1.153):
        box(0,0,z,.531,.531,.074,22)
    for s in sides:
        box(.164*s,-.238,.177,.057,.046,.258,28)
        box(.196*s,-.238,1.028,.049,.052,.203,23)
    for y in (-.12,.12):
        box(.241,y,1.038,.034,.141,.081,27)


def cowl():
    box(0,0,.067,.713,.713,.134,21)
    for x in sides:
        for y in sides:
            box(x*.229,y*.229,.331,.133,.133,.448,26)
    box(0,0,.139,.326,.326,.026,25)
    box(0,0,.564,.842,.829,.098,22)
    loft([rectangle(0,.596,.836,.826),rectangle(0,.913,.102,.102)],23)
    pot(0,0,.889,[(0,.076),(.071,.049),(.123,.092),(.201,.025)],29,8)


def sparkguard():
    box(0,0,.074,.587,.589,.148,22)
    pot(0,0,.113,[(0,.289),(.246,.237),(.355,.281)],27,10)
    pot(0,0,.421,[(0,.32),(.083,.32)],28,10)
    for i in range(10):
        a = i*pi/5
        box(.253*cos(a),.253*sin(a),.698,.043,.043,.441,22)
    for z in (.501,.624,.756,.89):
        for i in range(10):
            a,b = i*pi/5,(i+1)*pi/5
            rod((.254*cos(a),.254*sin(a),z),(.254*cos(b),.254*sin(b),z),.017,23,4)
    pot(0,0,.875,[(0,.376),(.052,.376),(.178,.063)],22,10)


items = {
    canopy: ("Grated hearth canopy","hearth chimney hood",None,(-1,0,0,0)),
    bell: ("Suspended copper smoke bell","copper hood yoke",None,(1,0,0,0)),
    cleanout: ("Soot access hatch flue","cleanout shaft",(.48,.8,.48),(-1,0,1.8,0)),
    elbow: ("Offset return duct","elbow shift",None,(1,0,1.8,0)),
    flashing: ("Slate roof with copper flashing","roof opening",None,[(x,0,2.6,0) for x in sides]),
    sleeve: ("Banded firestop sleeve","chimney penetration",(.48,1.2,.48),[(x,0,2.6,0) for x in sides]),
    cowl: ("Pyramidal chimney shelter","cowl finial",(.643,.599,.643),(-1,0,3.8,0)),
    sparkguard: ("Caged chimney pot","spark grate",(.536,.914,.536),(1,0,3.8,0)),
}
proxies = {
    "canopy": [proxy(0,.091,0,1.918,.182,1.286),proxy(0,1.438,0,1.95,.446,1.23),
               proxy(0,.697,-.475,1.432,1.008,.171)] +
              [proxy(s*.791,.691,0,.212,1.014,1.14) for s in sides],
    "bell": [proxy(s*.862,.74,0,.18,1.47,.237) for s in sides]+[proxy(.24,1.272,0,1.12,.436,1.11)],
    "elbow": [proxy(.24,.132,0,.48,.264,.48),proxy(.12,.397,0,.48,.264,.48),proxy(0,.667,0,.48,.266,.48)],
    "flashing": [proxy(s*.62,.557,0,.76,.16,2) for s in sides]+[proxy(0,.557+s*.31,-s*.62,.48,.16,.76) for s in sides],
}
route = [(-2.8,1.54),(2.8,1.54)]
# Godot local socket centers in meters.
sockets_m = {
    "canopy": {"outlet": (0,1.8,0)},
    "bell": {"outlet": (.24,1.8,0)},
    "cleanout": {"inlet": (0,0,0), "outlet": (0,.8,0)},
    "elbow": {"inlet": (.24,0,0), "outlet": (0,.8,0)},
    "flashing": {"left": (-1,0,0), "right": (1,0,0), "bore": (0,0,0)},
    "sleeve": {"inlet": (0,0,0), "outlet": (0,1.2,0)},
    "cowl": {"inlet": (0,0,0)},
    "sparkguard": {"inlet": (0,0,0)},
}
