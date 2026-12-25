"""Prismcourt. Six heraldic panes on a common recessed stone rebate."""
from source.mesh import box, loft, palette, rod

title = "Prismcourt   /   Guild lights"
category = "structure"
theme = ["medieval","leadlight","heraldry"]
palette.extend("332838 62546a 9d8490 d7bca0 183258 176285 289fa5 f7cb61 e55952 9c355b 82c9bc fff2bb".split())


def gem(points,c):
    area = sum(a*d-b*x for (a,b),(x,d) in zip(points,points[1:]+points[:1]))
    if area<0:
        points = points[::-1]
    loft([[(x,y,z) for x,z in points] for y in (-.039,-.057-.001*(c-20))],c)


def lead(a,b,c=16):
    rod((a[0],-.063,a[1]),(b[0],-.063,b[1]),.018,c,6)


def roundel(x,z,r,c):
    rod((x,-.043,z),(x,-.085,z),r,c,12)


def frame():
    box(0,0,1,1.02,.08,1.62,20)
    for s in (-1,1):
        box(.556*s,0,1,.108,.224,1.7,18)
        box(.486*s,-.052,1,.035,.044,1.672,23)
        for z in (.24,1.76):
            gem([(.46*s,z),(.46*s,z+(.34 if z<1 else -.34)),(0,z)],21)
            lead((.46*s,z+(.34 if z<1 else -.34)),(0,z))
        for z in (.22,1.78):
            box(.257*s,-.052,z,.51,.044,.033,23)
    for z in (.092,1.908):
        box(0,0,z,1.34,.298,.184,19)
    for z in (.613,1.388):
        box(0,-.041,z,.961,.006,.025,21)


def rose():
    frame()
    for s in (-1,1):
        gem([(0,1.093),(.31*s,1.27),(.273*s,.957),(.071*s,.836)],24)
        gem([(0,.631),(.27*s,.844),(.228*s,.68)],26)
    gem([(-.147,1.201),(0,1.447),(.147,1.201),(0,1.051)],25)
    lead((0,.496),(0,.932),26)
    for s in (-1,1):
        lead((0,.924),(.259*s,1.179),25)


def fish():
    frame()
    gem([(-.165,1),(.007,1.263),(.294,1.192),(.438,1),(.223,.821),(.018,.785)],22)
    gem([(-.4,.787),(-.151,1),(-.4,1.242)],23)
    lead((.145,.854),(.145,1.226))
    roundel(.283,1.052,.054,27)
    for z in (.615,1.386):
        lead((-.253,z),(.12,z),26)


def sheaf():
    frame()
    for i in (-1,0,1):
        x=i*.203
        h=1.32-abs(i)*.134
        lead((-.44*x,.538),(x,h),23)
        gem([(x,h-.126),(x-.082,h+.013),(x,h+.223),(x+.082,h+.013)],23)
        lead((x,h-.086),(x+.051,h+.03),19)
    roundel(0,.773,.098,24)


def comet():
    frame()
    for i in (-1,0,1):
        gem([(-.206+i*.119,.835),(-.116+i*.106,.667),(.279+i*.092,1.359+i*.096)],(24,23,26)[i+1])
    roundel(-.147,.791,.223,23)
    rod((-.147,-.084,.791),(-.147,-.094,.791),.132,27,8)
    roundel(-.302,1.289,.051,26)
    roundel(.257,.681,.042,24)


def mountain():
    frame()
    gem([(-.45,.77),(-.08,1.426),(.231,.77)],22)
    gem([(.055,.764),(.251,1.129),(.451,.764)],26)
    lead((-.209,1.208),(-.08,1.426),27)
    lead((-.08,1.426),(.026,1.203),27)
    roundel(.243,1.34,.104,23)
    lead((-.328,.683),(.329,.683),21)


def bell():
    frame()
    gem([(-.319,.821),(-.16,1.255),(.16,1.255),(.319,.821)],23)
    roundel(0,1.26,.158,23)
    roundel(0,.757,.091,24)
    lead((-.351,.826),(.351,.826),27)
    for s in (-1,1):
        lead((s*.301,1.175),(s*.407,1.278),26)
        lead((s*.339,1.048),(s*.437,1.061),26)


items = {
    fn:(name+" light","tracery window "+fn.__name__,(1.34,2,.298),
        ((i%3-1)*1.68,1.43 if i<3 else -1.43,0,0))
    for i,(fn,name) in enumerate([(rose,"Rosebud"),(fish,"Fish"),(sheaf,"Sheaf"),
                                   (comet,"Comet"),(mountain,"Mountain"),(bell,"Bell")])
}
route = [(-3,0),(3,0)]
