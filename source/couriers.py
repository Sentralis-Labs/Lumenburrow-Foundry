"""Orchard Couriers. Original CC0 models. Rigid segmented limbs in a shared bind pose."""
from source import mesh
from source.mesh import box, pot, rod, palette

title = "Orchard Couriers"
theme = ["cozy","postal","orchard"]
category = "character"
palette.extend("225456 479d89 98dabb fff0c7 f3b74f ce5254 913b4e 59393a b6c951 e18543".split())

# Joint centers in author space, Z up, facing negative Y.
rig = {
    "hips": (None,(0,0,.78)),
    "coat": ("hips",(0,0,.86)),
    "head": ("coat",(0,0,1.258)),
    "parcel": ("coat",(0,-.375,.941)),
}
for side,s in (("L",1),("R",-1)):
    rig["thigh"+side]=("hips",(s*.114,0,.78))
    rig["knee"+side]=("thigh"+side,(s*.114,0,.45))
    rig["boot"+side]=("knee"+side,(s*.114,0,.12))
    rig["arm"+side]=("coat",(s*.24,0,1.166))
    rig["elbow"+side]=("arm"+side,(s*.283,-.084,.923))
    rig["hand"+side]=("elbow"+side,(s*.257,-.349,.936))

def courier(express, weights=None):
    def bind(name):
        if weights is None:
            return
        for points,_ in mesh.faces[bind.start:]:
            weights.extend([list(rig).index(name)]*(3*(len(points)-2)))
        bind.start=len(mesh.faces)
    bind.start=0
    cloth=21 if express else 17
    edge=22 if express else 16
    skin=3 if express else 19
    pot(0,0,.701,[(0,.192),(.114,.216),(.177,.168)],edge,8)
    bind("hips")
    pot(0,0,.795,[(0,.227),(.277,.211),(.378,.238),(.45,.134)],cloth,8)
    pot(0,0,1.194,[(0,.217),(.08,.174),(.131,.129)],20,8)
    box(0,-.216,1.127,.084,.031,.121,19)
    if express:
        box(0,.195,1.068,.376,.205,.372,23)
        box(0,.21,1.234,.412,.209,.094,20)
        box(0,.302,1.144,.083,.043,.143,21)
    else:
        rod((-.207,-.067,1.181),(.18,-.106,.842),.043,23,6)
        box(.194,.075,.886,.196,.228,.257,23)
        box(.195,.074,.971,.209,.237,.063,25)
    bind("coat")
    pot(0,0,1.243,[(0,.111),(.067,.194),(.287,.212),(.359,.116)],skin,10)
    for s in (-1,1):
        box(.079*s,-.186,1.422,.031,.026,.053,5)
        box(.192*s,0,1.408,.074,.089,.107,skin)
    box(0,-.186,1.364,.059,.022,.016,23)
    if express:
        pot(0,.019,1.496,[(0,.222),(.112,.238),(.16,.122)],22,10)
        box(0,-.196,1.515,.351,.187,.042,21)
        for s in (-1,1):
            rod((.119*s,.09,1.504),(.167*s,.194,1.3),.082,23,6)
    else:
        pot(0,0,1.505,[(0,.307),(.05,.324),(.071,.201),(.21,.15)],17,10)
        pot(0,0,1.579,[(0,.208),(.042,.199)],20,10)
        rod((0,0,1.687),(.124,0,1.82),.044,24,6)
    bind("head")
    if express:
        box(0,-.379,.951,.451,.289,.29,25)
        box(0,-.379,.951,.056,.296,.298,19)
        box(0,-.38,1.066,.462,.301,.042,19)
    else:
        for i in range(3):
            box(0,-.379,.874+.061*i,.452,.265,.064,19 if i!=1 else 20)
        box(0,-.379,.935,.081,.276,.192,21)
    bind("parcel")
    for side,s in (("L",1),("R",-1)):
        x=s*.114
        rod((x,0,.793),(x,0,.424),.099,edge,8)
        bind("thigh"+side)
        rod((x,0,.483),(x,0,.094),.082,23,8)
        pot(x,0,.208,[(0,.099),(.07,.101)],25,8)
        bind("knee"+side)
        box(x,-.047,.081,.185,.276,.162,23)
        box(x,-.057,.023,.198,.298,.046,edge)
        bind("boot"+side)
        rod((s*.193,0,1.177),(s*.283,-.084,.901),.098,cloth,8)
        bind("arm"+side)
        rod((s*.283,-.054,.923),(s*.257,-.321,.936),.085,edge,8)
        bind("elbow"+side)
        box(s*.257,-.349,.936,.128,.136,.129,skin)
        bind("hand"+side)

def runner():
    courier(True)

def clerk():
    courier(False)

items = (runner, clerk)
