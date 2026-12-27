from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("20292f 3c4b51 647681 95a3a5 bdc8c6 e4e1d6 305365 426e81 914c34 c07b46 d8aa55 973830 418679 555c42 778154 48413b".split())
theme = ["realism","outfitting","scenery"]
category = "furniture"


title = "Realism Footwear Fitting and Boot Storage"


def slab(w,d):
    box(0,0,.041,w,d,.082,17)
    for x in (-w*.43,w*.43):
        box(x,0,.084,.032,d*.934,.021,19)


def fastener(x,y,z):
    rod((x,y+.009,z),(x,y-.012,z),.016,19,6)


def boot(x,y,z,c):
    box(x,y-.066,z+.029,.137,.309,.058,16)
    box(x,y-.111,z+.086,.129,.197,.079,c)
    box(x,y+.012,z+.152,.126,.141,.233,c)
    box(x,y+.012,z+.271,.133,.148,.044,31)
    for i in range(3):
        box(x,y-.058,z+.142+i*.036,.106,.032,.014,25)


def sizer():
    slab(.769,.568)
    for x in (-.162,.162):
        box(x,0,.089,.218,.439,.034,20)
        box(x,.208,.131,.204,.029,.065,16)
        box(x,-.133,.132,.229,.027,.061,25)
        for j in range(8):
            box(x+.081,-.171+j*.046,.109,.041,.011,.009,17)


def dryer():
    slab(1.061,.534)
    box(0,.093,.287,.911,.291,.427,22)
    for i in range(6):
        x=(i-2.5)*.14
        rod((x,.056,.47),(x,-.12,.864),.048,19,8)
        rod((x,-.106,.832),(x,-.13,.892),.051,16,8)
    for i in range(5):
        box(-.156,-.051,.171+.044*i,.484,.022,.019,16)
    box(.301,-.067,.307,.119,.057,.073,26)


def bench():
    for x in (-.563,.563):
        box(x,0,.031,.138,.472,.062,16)
        box(x,0,.221,.059,.367,.399,18)
    box(0,0,.413,1.31,.492,.056,17)
    box(-.236,0,.468,.783,.488,.073,29)
    for x in (.291,.472):
        boot(x,.034,.44,24)
    box(0,.193,.188,1.17,.044,.057,18)


def gauge():
    slab(.451,.613)
    box(0,.166,.469,.084,.069,.797,19)
    for i in range(12):
        box(0,.133,.153+i*.057,.063 if i%3==0 else .031,.011,.009,16)
    box(0,-.027,.639,.113,.472,.057,17)
    box(0,-.163,.584,.271,.152,.066,20)
    fastener(0,-.26,.639)


def tread():
    slab(1.077,.916)
    for i in range(8):
        x=(i-3.5)*.119
        for y in (-.237,.237):
            box(x,y,.102,.079,.351,.046,16 if y<0 else 19)
    for y in (-.406,0,.406):
        box(0,y,.116,.912,.042,.061,25)


def forms():
    slab(.988,.441)
    for i in range(4):
        x=(i-1.5)*.222
        pot(x,.052,.076,[(0,.081),(.083,.053),(.328,.024)],18,8)
        box(x,0,.357,.127,.247+i*.026,.083,20)
        box(x,.066,.414,.104,.123,.087,20)
        fastener(x,-.131-i*.013,.353)


def clips():
    slab(.961,.619)
    for x in (-.394,.394):
        box(x,.142,.671,.057,.074,1.226,17)
    box(0,.122,1.246,.854,.11,.072,18)
    for x in (-.289,-.096,.096,.289):
        boot(x,.069,.934,29)
        box(x,.113,1.212,.033,.129,.109,25)


def case():
    slab(.928,.487)
    box(0,0,.561,.877,.429,.977,29)
    for i in range(3):
        z=.261+i*.303
        box(0,-.216,z,.821,.031,.281,30)
        box(0,-.249,z+.061,.336,.048,.027,17)
        for x in (-.143,.143):
            fastener(x,-.272,z+.061)
    box(0,0,1.077,.933,.526,.064,20)


items = {
    sizer: ("Foot length sliders","measure",(0.76,0.16,0.56),(-4.5,2.89,0,0)),
    dryer: ("Six port boot dryer","dry",(1.05,0.88,0.53),(-1.5,2.89,0,0)),
    bench: ("Expedition fit bench","seat",(1.3,0.62,0.49),(1.5,2.89,0,0)),
    gauge: ("Leg clearance gauge","height",(0.45,0.86,0.6),(4.5,2.89,0,0)),
    tread: ("Grip test plate","sole",(1.07,0.14,0.91),(-4.5,-2.89,0,0)),
    forms: ("Boot last display","last",(0.98,0.44,0.43),(-1.5,-2.89,0,0)),
    clips: ("Hanging boot clamps","clamp",(0.96,1.27,0.61),(1.5,-2.89,0,0)),
    case: ("Insole selector unit","drawer",(0.92,1.1,0.51),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
