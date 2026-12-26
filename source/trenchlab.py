"""Retro Deep Sea Laboratory. Four metre corridors with open ends."""
from source.mesh import pot,rod,box,loft,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("121d35 243355 345277 587ca1 94cbd9 ecf8eb 124862 008bac 18d7d1 94fff2 9f3756 f06150 fdaa41 ffe26b 724ba0 b782db".split())
theme=["retro","undersea","research"]

title="Retro Deep Sea Laboratory"
category="structure"


def floor():
    box(0,0,.137,4,3.32,.274,17)
    for s in (-1,1):
        box(0,1.122*s,.287,4,.118,.026,24)
    for j in range(8):
        box(-1.75+.5*j,0,.287,.478,1.978,.026,18)


def rib(x):
    for s in (-1,1):
        box(x,1.478*s,1.742,.232,.464,2.976,19)
        box(x,1.232*s,1.794,.143,.051,2.386,28)
    box(x,0,3.177,.232,3.416,.296,19)


def roof():
    box(0,0,3.12,4,3.243,.174,17)
    for j in range(5):
        box((j-2)*.629,0,3.213,.365,2.863,.043,18)


def tube():
    floor()
    for s in (-1,1):
        rib(1.879*s)
        box(0,1.465*s,1.631,3.614,.271,2.812,17)
        for j in range(4):
            x=(j-1.5)*.852
            for face in (1,-1):
                y=1.465*s
                rod((x,y,1.778),(x,y+.201*face,1.778),.391,28,10)
                rod((x,y+.191*face,1.778),(x,y+.232*face,1.778),.324,23,10)
        for z in (.691,2.653):
            rod((-1.862,s*1.613,z),(1.862,s*1.613,z),.108,22,8)
    roof()


def passage():
    floor()
    for x in (-1.879,0,1.879):
        rib(x)
    for s in (-1,1):
        for z in (.498,1.228):
            rod((-1.916,1.431*s,z),(1.916,1.431*s,z),.081,28,8)


def lock():
    floor()
    for x in (-1.879,1.879):
        rib(x)
    for s in (-1,1):
        box(0,1.468*s,1.665,3.569,.269,2.844,22)
        for j in range(6):
            x=-1.436+j*.574
            box(x,s*1.629,1.701,.512,.122,2.504,18)
            box(x,s*1.701,1.701,.218,.053,1.978,27 if j in (0,5) else 19)
    roof()
    for s in (-1,1):
        box(1.682*s,0,2.936,.313,2.661,.281,16)
        for j in range(5):
            box(1.85*s,-.888+j*.444,2.924,.069,.262,.138,24)


def sonar():
    pot(0,0,0,[(0,.742),(.279,.694),(.371,.474)],17,10)
    pot(0,0,.363,[(0,.471),(1.717,.372)],28,10)
    for j in range(5):
        pot(0,0,.59+j*.289,[(0,.518-j*.021),(.114,.518-j*.021)],17,10)
    pot(0,0,2.061,[(0,.593),(.196,.782),(.391,.648)],19,12)
    pot(0,0,2.448,[(0,.513),(.221,.451),(.376,.202)],24,12)


def sampler():
    box(0,0,.132,1.814,1.153,.264,17)
    for x in (-.615,0,.615):
        pot(x,0,.246,[(0,.289),(.237,.266)],28,10)
        pot(x,0,.467,[(0,.228),(1.187,.228)],23,10)
        for j in range(3):
            box(x,-.228,.654+j*.163,.174-j*.034,.038,.046,25)
        pot(x,0,1.619,[(0,.263),(.169,.263),(.243,.141)],18,10)
        rod((x,0,1.826),(x,0,2.023),.071,17,6)
    rod((-.637,0,2.012),(.637,0,2.012),.081,27,8)


def arm():
    pot(0,0,0,[(0,.611),(.264,.611),(.441,.343)],18,10)
    for x,z in ((0,.466),(-.523,1.603),(.846,1.944)):
        rod((x,-.272,z),(x,.272,z),.183,17,10)
        rod((x,-.319,z),(x,-.251,z),.123,27,10)
    for s in (-1,1):
        rod((0,.152*s,.466),(-.523,.152*s,1.603),.108,28,6)
        rod((-.523,.152*s,1.603),(.846,.152*s,1.944),.114,28,6)
        rod((.846,.101*s,1.947),(.846,.33*s,1.626),.081,19,6)
        rod((.846,.33*s,1.626),(.846,.136*s,1.301),.061,16,6)


items={
    tube:("Porthole tunnel","pressure passage",None,(-4,2.835,0,0)),
    lock:("Transfer lock","bulkhead lamps",None,(0,2.835,0,0)),
    passage:("Flooded walkway","exposed ribs",None,(4,2.835,0,0)),
    arm:("Specimen crane","claw arm",(1.243,1.686,.789),(-3,-1.886,0,0)),
    sampler:("Sampling bottles","water tanks",(1.796,1.812,.807),(0,-1.886,0,0)),
    sonar:("Dock sonar","beacon ring",(1.06,2.686,1.06),(3,-1.886,0,0)),
}
proxies={fn.__name__:[proxy(0,.15,0,4,.3,3.32)]+[proxy(0,1.663,s*1.476,4,2.726,.536) for s in (-1,1)]+[proxy(0,3.105,0,4,.411,2.416)] for fn in (tube,lock)}
proxies["passage"]=[proxy(0,.15,0,4,.3,3.32)]+[proxy(x,.798,1.438*s,1.647,.996,.177) for x in (-.9395,.9395) for s in (-1,1)]+[proxy(x,1.812,1.478*s,.232,3.024,.464) for x in (-1.879,0,1.879) for s in (-1,1)]+[proxy(x,3.177,0,.232,.296,2.492) for x in (-1.879,0,1.879)]
route=[(-6.82,0),(6.81,0)]
