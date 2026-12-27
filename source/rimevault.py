"""Straight refuge conduit with side entrance and open end transitions."""
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("323848 475464 667589 8aa4b5 b6cee1 d3e8ed f8f4e8 523630 885036 a7704b c49761 f1af3d e78a25 975343 345565 203442".split())
sides = (-1,1)
theme = ["medieval","winter","mountain"]

title = "Buried Mountain Refuge and Tunnel Junctions"


def lining():
    box(0,0,.529,3,3,1.058,17)
    for i in range(10):
        box((i-4.5)*.3,0,1.126,.294,2.984,.148,23+i%3)
    for i in range(4):
        x = (i-1.5)*.75
        loft([[(x+u,y,h) for y,h in [(-1.526,0),(-1.422,0),(-1.422,1.104),(-1.724,.642)]]
              for u in (-.37,.37)],19+i%2)
    for s in sides:
        box(0,s*1.331,1.143,3,.262,.101,16)


def shoulder():
    box(0,.089,1.185,3,.277,2.37,17)
    for i in range(7):
        y = -.034
        box(0,y,.171+.331*i,3,.172,.31,18+i%2)
    for s in sides:
        box(s*1.312,-.129,1.138,.123,.179,2.276,23)
        rod((s*1.312,-.149,1.758),(s*.674,-.149,2.264),.112,25)
    box(0,-.084,2.306,3,.342,.188,24)


def niche():
    for s in sides:
        box(s*1.229,0,1.118,.542,.423,2.236,17)
        box(s*.969,-.079,1.068,.144,.325,2.136,23)
        for z in (.232,1.982):
            box(s*.969,-.146,z,.193,.308,.089,27)
    box(0,0,2.284,3,.516,.232,16)
    for i in range(7):
        box((i-3)*.226,-.198,2.294,.169,.181,.125,24+i%2)


def arch():
    for s in sides:
        y = s*1.172
        box(0,y,1.136,.276,.375,2.272,18)
        box(0,y,.224,.352,.482,.448,17)
        for i in range(4):
            box(0,y,.584+.365*i,.335,.418,.113,19)
        rod((0,y,1.937),(0,y*.781,2.323),.111,23)
    box(0,0,2.326,.335,2.768,.148,24)
    for i in range(5):
        box(0,(i-2)*.372,2.319,.375,.154,.135,27)


def vault():
    box(0,0,.092,3,3,.184,17)
    for i in range(7):
        y = (i-3)*.42
        box(0,y,.197,3,.41,.141,18+i%2)
    loft([[(x,y,z) for y,z in [(-1.575,.217),(1.575,.217),(1.472,.779),(-1.213,.539)]]
          for x in (-1.5,1.5)],20)
    loft([[(x,y,z) for y,z in [(-1.29,.511),(1.513,.759),(1.449,.875),(-1.176,.644)]]
          for x in (-1.5,1.5)],22)


def drift():
    for i in range(4):
        x = (i-1.5)*.741
        h = (1.843,1.614,1.301,1.671)[i]
        loft([[(x+u,y,z) for y,z in [(-.318,0),(.281,0),(.281,h),(-.144,h*.494)]]
              for u in (-.369,.369)],19+i%2)
    box(0,.181,.42,3,.161,.84,18)
    for i in range(5):
        box((i-2)*.564,.208,1.617,.553,.144,1.266,23+i%2)
    box(0,.203,2.325,3,.177,.15,24)
    box(0,.129,1.096,3,.139,.19,25)


def signal():
    box(0,0,.102,.467,.492,.204,16)
    box(0,0,.932,.121,.132,1.751,23)
    for z in (.316,.889,1.572):
        box(0,0,z,.155,.151,.111,27)
    pot(0,0,1.712,[(0,.169),(.27,.214),(.392,.076)],28,8)
    for x in (-.168,.168):
        box(x,0,1.899,.068,.184,.362,17)
    pot(0,0,2.035,[(0,.268),(.131,.118),(.171,.039)],22,8)


def wicket():
    box(0,0,1.068,1.699,.136,2.136,23)
    for i in range(7):
        box((i-3)*.235,-.079,1.082,.226,.086,2.106,24+i%2)
    for z in (.251,1.239,1.884):
        box(0,-.126,z,1.698,.077,.093,16)
    box(0,-.149,1.595,.581,.092,.359,30)
    for i in range(5):
        box((i-2)*.111,-.18,1.59,.038,.095,.384,17)
    rod((.535,-.124,1.241),(.535,-.298,1.241),.065,27,7)
    box(.535,-.283,1.117,.086,.077,.327,28)


items = {
    lining: ("Refuge sill and sleepers","deck entrance",(3,1.2,3),[(x,0,0,0) for x in (-3,0,3)]),
    shoulder: ("Coursed tunnel lining","wall brace",(3,2.4,.392),(3,1.252,1.2,0)),
    niche: ("Cross passage throat","refuge junction",None,(0,1.252,1.2,0)),
    arch: ("Ochre ring transition","arch junction",None,(-3,0,1.2,0)),
    vault: ("Drifted tunnel crown","roof snow",(3,.757,3),[(x,0,3.6,0) for x in (-3,0)]),
    drift: ("Part buried crib wall","snow barrier", (3,2.4,.452),(0,-1.271,1.2,0)),
    signal: ("Refuge light post","beacon lantern",(.289,2.11,.294),(3.894,-1.147,1.2,0)),
    wicket: ("Refuge hatch with latch","side door",(1.682,2.136,.208),(0,1.282,1.2,0)),
}
proxies = {
    "niche": [proxy(s*1.195,1.084,0,.61,2.168,.466) for s in sides]+[proxy(0,2.284,0,3,.232,.516)],
    "arch": [proxy(0,1.126,s*1.172,.319,2.252,.433) for s in sides]+[proxy(0,2.326,0,.364,.148,2.768)],
}
route = [(-4.113,0),(4.113,0)]
route_height = 2.11
