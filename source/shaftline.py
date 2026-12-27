from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["repairs","craft","scenery"]
category = "structure"


title = "Shaft Alignment and Belt Repair Tools"


def bed(w,d):
    box(0,0,.063,w,d,.126,23)
    for y in (-d*.387,d*.387):
        box(0,y,.138,w*.936,.077,.064,7)


def rotor(x,y,z,w,r,c):
    rod((x-w/2,y,z),(x+w/2,y,z),r,c,12)


def bearing(x):
    box(x,0,.269,.159,.464,.324,24)
    rotor(x,0,.437,.184,.168,23)
    rotor(x,0,.437,.198,.101,7)


def straight():
    bed(1.691,.677)
    for x in (-.669,.669):
        bearing(x)
    rotor(0,0,.437,1.654,.061,7)
    box(0,-.227,.451,.143,.111,.591,6)
    rod((0,-.236,.683),(0,.041,.683),.034,28,8)
    pot(0,0,.472,[(0,.024),(.216,.024)],7,8)
    rod((0,-.331,.672),(0,-.196,.672),.138,22,12)
    rod((0,-.337,.672),(.062,-.337,.743),.012,5)


def drive():
    bed(1.57,.658)
    for x in (-.491,.491):
        box(x,.149,.339,.151,.132,.489,24)
        rod((x,-.199,.457),(x,.261,.457),.057,7,8)
        rod((x,-.172,.457),(x,.027,.457),.296,6,14)
        rod((x,-.183,.457),(x,-.149,.457),.161,18,10)
    for z in (.163,.748):
        box(0,-.079,z,1.042,.122,.04,16)


def puller():
    bed(.941,.974)
    bearing(0)
    rotor(0,0,.437,.823,.068,7)
    rotor(-.244,0,.437,.128,.257,24)
    box(-.397,0,.437,.068,.694,.081,28)
    for s in (-1,1):
        box(-.257,s*.301,.437,.376,.067,.071,28)
        box(-.106,s*.247,.437,.049,.153,.072,7)
    rod((-.433,0,.206),(-.433,0,.671),.038,6,8)


def taper():
    bed(1.486,.893)
    for i in range(5):
        x=(i-2)*.269
        pot(x,0,.111,[(0,.115),(.164,.115),(.318+.076*i,.042)],7,10)
        pot(x,0,.168,[(0,.126),(.051,.126)],28,10)


def press():
    bed(1.397,.76)
    for x in (-.441,.441):
        box(x,.193,.396,.14,.163,.586,24)
    for z in (.297,.639):
        rotor(0,0,z,1.06,.137,6)
        rotor(0,0,z,1.24,.053,7)
    box(0,-.221,.456,1.146,.408,.061,16)
    for x in (-.579,.579):
        box(x,0,.464,.061,.117,.509,18)


def shim():
    bed(1.081,.791)
    for i in range(6):
        h=.113+i*.071
        x=(i-2.5)*.157
        box(x,0,.114+h/2,.128,.553,h,6)
        box(x,0,.137+h,.132,.582,.046,7)
        box(x,-.291,.192,.083,.052,.066,28)


def coupling():
    bed(1.724,.752)
    for s in (-1,1):
        bearing(s*.657)
        rotor(s*.434,0,.437,.779,.066,7)
        rotor(s*.189,0,.437,.247,.176,23)
        rotor(s*.103,0,.437,.087,.244,24)
    rotor(0,0,.437,.146,.217,16)


def cone():
    bed(1.47,.71)
    for x in (-.583,.583):
        bearing(x)
    rotor(0,0,.437,1.419,.054,7)
    for i in range(5):
        x=(i-2)*.178
        rotor(x,0,.437,.164,.287-.039*i,6)
        rotor(x,0,.437,.093,.291-.039*i,17)


items = {
    straight: ("Runout dial carrier","shaft",(1.69,0.8,0.67),(-4.5,2.89,0,0)),
    drive: ("Tension check pulleys","belt",(1.56,0.77,0.65),(-1.5,2.89,0,0)),
    puller: ("Bearing puller jig","extract",(0.94,0.69,0.97),(1.5,2.89,0,0)),
    taper: ("Taper plug set","gauge",(1.48,0.67,0.88),(4.5,2.89,0,0)),
    press: ("Belt splicing rollers","join",(1.39,0.78,0.76),(-4.5,-2.89,0,0)),
    shim: ("Alignment shim stack","level",(1.08,0.62,0.79),(-1.5,-2.89,0,0)),
    coupling: ("Flexible shaft coupling","joiner",(1.72,0.68,0.75),(1.5,-2.89,0,0)),
    cone: ("Stepped pulley mandrel","speed",(1.47,0.72,0.71),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
