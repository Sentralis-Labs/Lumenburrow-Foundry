"""Irisrun. A curved timber garden crossing on a small canal."""
from source.mesh import box,pot,loft,rod,palette
from source.collision import box as proxy
palette.extend("583534 864538 b85438 e48347 f1b95d 486459 618766 a7bc5b 716372 a38785 d5b8a1 437980 84c4b6".split())
title="Irisrun   /   Canal garden"
theme=["fantasy","garden"]
category="structure"
sides=(-1,1)


def height(y):
    return .768-.12*y*y


def bridge():
    for j in range(16):
        y=j*.25-2
        loft([[(x,t,height(t)-h) for x,t in [(-1,y),(1,y),(1,y+.25),(-1,y+.25)]]
              for h in (.113,0)],17+j%2)
        for s in sides:
            loft([[(s*.826+x,t,height(t)-h) for x,t in [(-.087,y),(.087,y),(.087,y+.25),(-.087,y+.25)]]
                  for h in (.288,.083)],16)


def rail():
    for j in range(5):
        y=j-2
        z=height(y)-.288
        box(0,y,z+.413,.113,.127,.826,18)
        pot(0,y,z+.801,[(0,.093),(.081,.096),(.156,.034)],20,7)
    for j in range(8):
        y=j*.5-2
        for h in (.149,.477):
            rod((0,y,height(y)+h),(0,y+.5,height(y+.5)+h),.047,17 if h<.2 else 19,6)


def landing():
    box(0,0,.102,2.423,1.416,.204,24)
    for s in sides:
        box(s*.604,0,.238,1.192,1.416,.1,26)
        box(s*1.09,0,.263,.224,1.339,.526,25)


def weir():
    for j in range(4):
        y=j*.34-.51
        z=.232+j*.166
        box(0,y,z/2,1.653,.34,z,25)
        box(0,y,z,.983,.34,.038,27)
        box(0,y-.17,z-.077,.938,.034,.191,28)
    for s in sides:
        box(s*.773,.41,.557,.262,.669,1.114,24)
        box(s*.773,.41,1.128,.343,.772,.146,26)


def reeds():
    pot(0,0,0,[(0,.391),(.138,.416),(.461,.519),(.548,.547),(.553,.451),(.406,.372)],24,9)
    pot(0,0,.398,[(0,.403),(.072,.444)],27,9)
    for j in range(8):
        x=(j-3.5)*.079
        y=(-1)**j*.144
        h=.947+.122*(j%4)
        rod((x,y,.437),(x*1.243,y,h),.027,21,5)
        rod((x,y,.449),(x*.814,y*2.051,h*.899),.043,23)
        pot(x*1.243,y,h-.044,[(0,.043),(.168,.051),(.211,.026)],17,6)


def channel():
    box(0,0,.105,1.094,2.417,.21,24)
    box(0,0,.202,.828,2.417,.071,27)
    for s in sides:
        box(s*.484,0,.231,.182,2.417,.462,25)
    for j in range(6):
        box(.122*(-1)**j,(j-2.5)*.36,.241,.321,.034,.016,28)


items={
    bridge:("Curved crossing","bridge arch",None,(0,0,0,0)),
    rail:("Rising rail","timber handrail",None,[(s*.891,0,0,0) for s in sides]),
    landing:("Canal landing","curb pavers",(2.409,.288,1.416),[(0,s*2.708,0,0) for s in sides]),
    weir:("Tiered weir","cascade spill",(1.61,.772,1.32),(2.381,1.117,0,0)),
    reeds:("Rush planter","reeds bowl",(.946,.549,.898),(-1.916,-.929,0,0)),
    channel:("Overflow channel","water run",(1.128,.441,2.417),(2.381,-.7715,0,0)),
}
proxies={
    "bridge":[proxy(0,height(.125+j*.25-2)-.112,.125+j*.25-2,2,.224,.25) for j in range(16)],
    "rail":[proxy(0,height(j-1.5)+.17,j-1.5,.129,.697,1) for j in range(4)],
}
route=[(0,2.98),(0,-2.98)]
route_height=1.705
