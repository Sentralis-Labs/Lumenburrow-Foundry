from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("202334 343d4b 455967 6b8182 96a49b b8b393 533629 a76b37 e0ad52 257172 419697 7e4233".split())
theme = ["fantasy","waterworks","underground"]
category = "structure"


title = "Underground Settling Chambers"


def bed():
    box(0,0,.098,2,2,.196,17)
    box(0,0,.216,1.844,2,.059,25)
    for s in (-1,1):
        x=s*.908
        box(x,0,.259,.184,2,.315,18)
        for j in range(4):
            box(x,(j-1.5)*.5,.439,.184,.498,.087,19+j%2)


def comb():
    bed()
    for s in (-1,1):
        box(.851*s,0,.613,.198,.183,.562,20)
    for i in range(10):
        box((i-4.5)*.16,0,.449,.067,.104,.436,23)
    box(0,0,.681,1.729,.133,.121,22)


def baffle():
    bed()
    for i in (-1,0,1):
        x=.257 if i==0 else -.257
        box(x,i*.513,.463,1.263,.142,.469,18)
        box(x,i*.513,.719,1.302,.178,.067,24)


def forepond():
    bed()
    for i in range(4):
        z=.298+i*.138
        y=.231+i*.221
        box(0,y,z/2,1.683,.223,z,19)
        box(0,y,z,1.607,.229,.035,26)
        box(0,y-.103,z-.059,1.607,.021,.143,26)


def silt():
    bed()
    for i in range(9):
        x=(i%3-1)*.421
        y=(i//3-1)*.441
        h=.193+.042*((i*5)%4)
        pot(x,y,.237,[(0,.234),(h*.74,.151),(h,.037)],23 if i%2 else 21,7)


def raft():
    bed()
    for s in (-1,1):
        rod((-.829,s*.517,.367),(.829,s*.517,.367),.149,22,10)
    for i in range(7):
        box((i-3)*.201,0,.522,.189,1.461,.114,23)
    for s in (-1,1):
        box(.456*s,0,.622,.044,1.365,.092,24)


def sump():
    bed()
    pot(0,0,.219,[(0,.653),(.237,.653),(.281,.541)],18,12)
    pot(0,0,.483,[(0,.482),(.027,.482)],16,12)
    for i in range(7):
        x=(i-3)*.124
        box(x,0,.536,.043,1.021-abs(x)*.419,.084,24)


def skimmer():
    bed()
    for s in (-1,1):
        box(.904*s,-.083,.543,.167,.271,.43,23)
    rod((-.954,-.084,.688),(.954,-.084,.688),.106,22,10)
    for i in range(8):
        x=(i-3.5)*.18
        rod((x,-.083,.69),(x,-.519,.314),.041,20)
        box(x,-.519,.323,.158,.137,.164,19)


def divide():
    bed()
    for i in range(5):
        box(0,(i-2)*.4,.423,.13+.041*i,.402,.404,18+i%3)
    for s in (-1,1):
        for j in range(4):
            box(s*.511,(j-1.5)*.426,.246,.432,.074,.027,26)


sockets_m={"inlet":(0,.246,1),"outlet":(0,.246,-1)}
edges=[proxy(.907*s,.231,0,.18,.462,2) for s in (-1,1)]
proxies={name:edges+[proxy(0,.105,0,1.638,.21,2),proxy(0,(h+.21)/2,0,1.59,h-.21,1.412)] for name,h in (
    ("comb",.72),("baffle",.73),("silt",.479),("raft",.621),("sump",.557),("skimmer",.719))}
proxies["divide"]=edges+[proxy(0,.412,0,.261,.416,2),proxy(0,.102,0,1.626,.204,2)]
proxies["forepond"]=edges+[proxy(0,.131,.44,1.622,.261,1.12)]+[proxy(0,(.298+i*.138)/2,-.231-i*.221,1.616,.298+i*.138,.222) for i in range(4)]


items = {
    comb: ("Intake stone comb","intake",None,(-3,2.18,0,0)),
    baffle: ("Serpentine baffles","settling",None,(-1,2.18,0,0)),
    forepond: ("Tiered inlet pool","cascade",None,(1,2.18,0,0)),
    silt: ("Sediment fans","silt",None,(3,2.18,0,0)),
    raft: ("Inspection float","raft",None,(-3,-2.18,0,0)),
    sump: ("Circular grit sump","sump",None,(-1,-2.18,0,0)),
    skimmer: ("Pivoting surface rake","skim",None,(1,-2.18,0,0)),
    divide: ("Twin settling lanes","split",None,(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
