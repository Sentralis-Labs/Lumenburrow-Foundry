from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["residential","courtyard","town"]
category = "structure"


title = "Courtyard Propagation Fixtures"


def plant(x,y,z,n=3):
    pot(x,y,z,[(0,.106),(.196,.142),(.204,.158),(.241,.158)],18,6)
    pot(x,y,z+.232,[(0,.129),(.019,.129)],16,6)
    for i in range(n):
        s=1 if i%2 else -1
        a=x+s*(.133-.018*i)
        b=y+.056*(i-1)
        rod((x,y,z+.244),(a,b,z+.394+i*.057),.041,24+i%3)
        pot(a,b,z+.373+i*.057,[(0,.046),(.068,.088),(.14,.014)],25+i%2,5)


def bench():
    for x in (-.747,.747):
        for y in (-.282,.282):
            box(x,y,.416,.107,.12,.832,17)
    box(0,0,.878,1.724,.772,.123,19)
    for i in range(2):
        for j in range(4):
            plant((j-1.5)*.397,(i-.5)*.331,.929,2)


def espalier():
    box(0,0,.196,1.912,.604,.392,18)
    for x in (-.83,.83):
        box(x,.167,1.128,.084,.139,2.196,17)
    for i in range(4):
        z=.72+i*.381
        box(0,.144,z,1.838,.092,.066,19)
        for s in (-1,1):
            rod((0,0,z-.218),(s*.699,.101,z),.034,23)
            for j in range(3):
                x=s*(.216+j*.216)
                rod((x,.068,z-.161+j*.064),(x+s*.093,-.044,z+.098),.066,24+j)
    rod((0,0,.311),(0,0,2.114),.057,17,6)


def cloche():
    box(0,0,.146,1.666,.906,.292,17)
    for i in range(4):
        x=(i-1.5)*.402
        pot(x,0,.276,[(0,.181),(.416,.181),(.524,.124),(.571,.051)],31,10)
        pot(x,0,.817,[(0,.058),(.119,.058)],29,8)
        for z in (.377,.683):
            pot(x,0,z,[(0,.189),(.041,.189)],24,10)


def runner():
    box(0,0,.089,1.497,.411,.178,23)
    for i in range(3):
        x=(i-1)*.46
        plant(x,0,.168)
        for s in (-1,1):
            rod((x+s*.182,0,.149),(x,0,1.281),.027,19)
    rod((-.637,0,1.217),(.637,0,1.217),.038,17)


def jars():
    for s in (-1,1):
        box(s*.684,0,.283,.121,.476,.566,18)
    box(0,0,.342,1.418,.296,.122,19)
    for i in range(4):
        x=(i-1.5)*.304
        pot(x,0,.119,[(0,.109),(.139,.121),(.183,.086),(.313,.081),(.367,.109)],31,8)
        for s in (-1,1):
            rod((x,0,.441),(x+.111*s,0,.839+.074*s),.034,24)
            rod((x+.064*s,0,.722),(x+.14*s,-.089,.796),.069,25)


def stairs():
    for i in range(3):
        y=(i-1)*.384
        h=.282+i*.292
        box(0,y,h/2,1.383,.389,h,17+i)
        for j in (-1,0,1):
            plant(.433*j,y,h-.011,2)


def pocket():
    box(0,0,.098,1.356,.753,.196,17)
    box(0,.113,1.021,1.241,.158,1.766,24)
    for i in range(3):
        for j in (-1,0,1):
            x=j*.381
            z=.363+i*.488
            box(x,-.043,z,.311,.261,.221,18)
            for s in (-1,1):
                rod((x,-.066,z+.081),(x+s*.109,-.199,z+.326),.077,25 if s==1 else 26)


def arch():
    for x in (-.965,.965):
        box(x,0,.261,.579,.726,.522,18)
        for y in (-.221,.221):
            rod((x,y,.414),(x,y,2.212),.059,23)
            rod((x,y,2.172),(0,y,2.638),.063,23)
        for i in range(7):
            z=.612+i*.245
            box(x,0,z,.098,.545,.066,17)
            for s in (-1,1):
                rod((x,-.198,z),(x+s*.19,-.291,z+.132),.071,24+i%3)
    box(0,0,2.613,.199,.591,.172,24)


proxies={"arch":[proxy(s*.961,1.104,0,.535,2.208,.731) for s in (-1,1)]+[proxy(0,2.445,0,1.404,.389,.549)]}


items = {
    bench: ("Seedling hardening bench","pots",(1.72,1.53,0.77),(-4.5,2.89,0,0)),
    espalier: ("Wall trained sapling","branches",(1.91,2.22,0.6),(-1.5,2.89,0,0)),
    cloche: ("Bell jar cold frame","cover",(1.67,0.94,0.91),(1.5,2.89,0,0)),
    runner: ("Sill climbing frames","runner",(1.5,1.29,0.42),(4.5,2.89,0,0)),
    jars: ("Cutting jar stand","roots",(1.48,0.93,0.48),(-4.5,-2.89,0,0)),
    stairs: ("Tiered pot terrace","planting",(1.38,1.46,1.16),(-1.5,-2.89,0,0)),
    pocket: ("Plant pocket screen","privacy",(1.36,1.91,0.75),(1.5,-2.89,0,0)),
    arch: ("Vine training portal","arch",None,(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
