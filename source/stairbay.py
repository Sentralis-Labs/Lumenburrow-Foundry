from source.mesh import box, rod, palette
from source.collision import box as proxy

title = "Oak Stairwells and Gallery Landings"
theme = ["medieval","interior","stair"]
category = "structure"
palette.extend("382524 674032 945333 be7950 e1ae70 e9c897 f6dfae 873936 2d7370 cd9044".split())


def flight():
    for i in range(8):
        box(0,-.875+i*.25,(i+1)*.1625-.033,1,.25,.066,19 if i%2 else 20)
        box(0,-.972+i*.25,i*.1625+.065,.958,.056,.13,18)
    for s in (-1,1):
        rod((s*.401,-.833,.089),(s*.401,.922,1.222),.091,17)


def rail():
    flight()
    for s in (-1,1):
        for i in range(8):
            box(s*.455,-.875+i*.25,.565+i*.1625,.065,.063,.932,18)
        rod((s*.455,-.926,1.012),(s*.455,.934,2.221),.057,17)


def deck():
    for i in range(8):
        box(0,-.875+i*.25,.13,2,.25,.065,20 if i%2 else 19)
    for s in (-1,1):
        box(.922*s,0,.059,.156,2,.118,17)
    box(0,0,.064,.137,2,.128,18)


def fence(x,y,z,w):
    box(x,y,z+.898,w,.112,.102,17)
    for i in range(9):
        box(x+w*(i-4)/9,y,z+.414,.061,.074,.91,18 if i%2 else 19)
    box(x,y,z+.183,w,.097,.075,17)


def landing():
    deck()
    fence(0,.936,.1625,2)
    for x in (-.93,.93):
        box(x,.926,.603,.14,.148,1.092,17)
        box(x,.926,1.153,.14,.148,.081,20)


def raildeck():
    deck()
    for s in (-1,1):
        fence(0,s*.935,.1625,2)


def turn():
    deck()
    fence(0,.935,.1625,2)
    for j in range(8):
        box(.936,-.875+j*.25,.589,.076,.06,.891,18)
    box(.936,0,1.061,.105,2,.095,17)
    box(.936,.935,.636,.126,.126,1.122,19)


def halfwall():
    box(0,0,.484,2,.168,.968,17)
    box(0,0,.978,2,.221,.088,19)
    for j in range(5):
        x=(j-2)*.392
        box(x,-.085,.484,.332,.073,.711,18)
        box(x,-.127,.484,.262,.036,.626,20)
        box(x,-.147,.484,.118,.023,.116,24)


def post():
    box(0,0,.196,.267,.267,.392,17)
    box(0,0,.685,.207,.207,.887,19)
    for z in (.349,.48,1.022,1.12):
        box(0,0,z,.277,.277,.068,18)
    box(0,0,1.206,.192,.192,.124,20)
    box(0,0,1.287,.112,.112,.067,25)


def stairwell():
    for x in (-.781,.781):
        box(x,0,.08125,.438,2,.1625,18)
        box(x,.92,.598,.113,.116,1.024,17)
        box(x,-.92,.598,.113,.116,1.024,17)
        box(x,0,1.046,.093,2,.103,19)
        for j in range(7):
            box(x,(j-3)*.246,.581,.059,.057,.854,19)
    box(0,.884,.08125,1.13,.232,.1625,20)
    fence(0,.908,.1625,1.57)


items = {
    flight: ("Open half flight","stair",None,(-3.5,2.316,0,0)),
    rail: ("Banister flight","stairs",None,(-2.5,2.316,1.3,180)),
    landing: ("Return landing","switchback",None,(-3,4.316,1.1375,0)),
    raildeck: ("Gallery walkway","deck",None,(-.626,2.316,0,0)),
    turn: ("Corner landing","turn",None,(1.749,2.316,0,0)),
    halfwall: ("Carved parapet","panel",(2,1,.202),(-3,-1.663,0,0)),
    post: ("Capped newel","post",(.266,1.281,.266),(-.729,-1.663,0,0)),
    stairwell: ("Guarded stair opening","opening",None,(1.749,-1.963,0,0)),
}
steps=[proxy(0,(i+1)*.08125,.875-i*.25,1,(i+1)*.1625,.25) for i in range(8)]
floor=[proxy(0,.08125,0,2,.1625,2)]
back=proxy(0,.619,-.936,2,.95,.12)
proxies={
    "flight":steps,
    "rail":steps+[proxy(s*.455,.576+i*.1625,.875-i*.25,.068,.91,.25) for i in range(8) for s in (-1,1)],
    "landing":floor+[back],
    "raildeck":floor+[back,proxy(0,.619,.936,2,.95,.12)],
    "turn":floor+[back,proxy(.936,.62,0,.116,.95,2)],
    "stairwell":[proxy(s*.781,.091,0,.438,.182,2) for s in (-1,1)]+[proxy(0,.61,-.911,1.547,1.117,.156)],
}
sockets_m={"flight":[(0,0,1),(0,1.3,-1)],"rail":[(0,0,1),(0,1.3,-1)],"landing":[(-.5,.1625,1),(.5,.1625,1)]}
route=[(-4.672,0),(4.672,0)]
