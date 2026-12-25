"""Sedgeway. Urban swale and raised inspection walk."""
from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

title = "Sedgeway   /   Rain garden"
theme = ["modern","garden","stormwater"]
category = "structure"
palette.extend("344755 426b6a 348792 87c9b1 70843d b6bd53 7e513e b47b4b daab62 7d8e88 adb9ab f0ddae de7241".split())


def sedge(x,y,h):
    for i in (-1,0,1):
        rod((x,y,h),(x+i*.14,y+.056*i,h+.421-.117*abs(i)),.041,20+(i==0),5)
    rod((x,y,h+.276),(x+.018,y,h+.617),.016,20,5)
    rod((x+.016,y,h+.503),(x+.019,y,h+.641),.041,24,6)


def basin():
    box(0,0,.076,2,1.54,.152,22)
    box(0,0,.156,1.761,1.299,.049,18)
    for s in (-1,1):
        box(0,s*.693,.182,1.982,.146,.176,25)
        box(s*.927,0,.177,.134,1.248,.159,26)
        for i in range(3):
            x=s*(.26+.219*i)
            y=s*(.524-.103*i)
            pot(x,y,.144,[(0,.139),(.143,.107)],20,7)
            sedge(x,y,.263)
    for j in range(3):
        box(-.235+.174*j,.082-.117*j,.184,.232,.046,.01,19)


def spillway():
    box(0,0,.063,1.608,1.48,.126,25)
    for i in range(4):
        y=-.538+i*.356
        h=.209+i*.133
        box(0,y,h/2,1.58,.363,h,25+i%2)
        box(0,y,h,.786,.375,.029,18)
        box(0,y-.177,h-.052,.79,.047,.144,19)
        for s in (-1,1):
            pot(.565*s,y,h-.041,[(0,.222),(.152,.195),(.231,.132)],26-i%2,7)


def shelf():
    box(0,0,.129,1.857,.736,.258,22)
    for s in (-1,1):
        box(0,s*.361,.239,1.901,.084,.166,23)
    for i in range(6):
        x=-.773+i*.309
        y=.11*(-1)**i
        sedge(x,y,.237)
        rod((x+.037,y,.246),(x+.133,y-.106,.506),.052,20,5)
        pot(x+.133,y-.106,.482,[(0,.067),(.094,.041)],28,6)


def checkdam():
    for s in (-1,1):
        for y in (-.205,.205):
            pot(s*.665,y,0,[(0,.076),(.674,.076)],22,8)
    for i in range(3):
        h=.1219521+i*.179
        rod((-.981,0,h),(.981,0,h),.132,23,8)
        for s in (-1,1):
            rod((s*.976,0,h),(s*.994,0,h),.103,24,8)
    for x in (-.665,.665):
        for z in (.228,.423):
            box(x,0,z,.163,.579,.045,16)


def gauge():
    pot(0,0,0,[(0,.25),(.076,.262),(.136,.194)],25)
    box(0,.035,.862,.071,.089,1.52,16)
    box(0,-.041,.881,.273,.088,1.362,27)
    for i in range(11):
        box(-.044 if i%2 else 0,-.091,.281+.117*i,.138 if i%2 else .235,.017,.032,28 if i%2==0 else 16)
    pot(0,0,1.571,[(0,.126),(.221,.126),(.359,.273)],17)
    pot(0,0,1.924,[(0,.292),(.041,.292)],28)
    pot(0,0,1.963,[(0,.254),(.006,.254)],16)


def walk():
    for s in (-1,1):
        box(0,s*.466,.462,2,.133,.154,22)
        for t in (-1,1):
            box(s*.796,t*.466,.256,.145,.145,.512,17)
    for i in range(10):
        box(-.9+.2*i,0,.566,.198,1.324,.081,23+i%2)
    for x in (-.802,.802):
        box(x,.597,1.038,.076,.078,.945,16)
        box(x,.597,1.501,.104,.106,.074,28)
    box(0,.597,1.419,2,.067,.076,16)
    box(0,.597,1.003,2,.046,.053,17)


items = {
    basin: ("Planted swale","stormwater pond",(2,.274,1.54),(-2,1.988,0,0)),
    spillway: ("Rock cascade","weir channel",(1.61,.695,1.48),(2,1.947,0,0)),
    shelf: ("Sedge shelf","reeds border",(1.897,.302,.798),(0,1.721,0,0)),
    checkdam: ("Log barrier","check dam",(1.961,.674,.551),(-1.54,-1.582,0,-7)),
    gauge: ("Rain gauge","meter funnel",(.351,1.857,.351),(1.941,-1.595,0,0)),
    walk: ("Raised path","boardwalk railing",None,[(-2,0,0,0),(0,0,0,0),(2,0,0,0)]),
}
proxies = {"walk":[proxy(0,.303,0,2,.606,1.324),proxy(0,1.069,-.597,2,.917,.083)]}
route_height = 1.516
route = [(-2.65,0),(2.65,0)]
