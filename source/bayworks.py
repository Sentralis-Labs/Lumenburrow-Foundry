"""Municipal Service Yard. Eight metre service road with 120 mm slab."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("20202a 2d3340 46505d 687480 96a1ad bbc9c9 e3e4e1 fff4dd 19475a 276380 6296a1 317063 87b74a d13729 f47728 ffc148".split())
theme=["classic","municipal","maintenance"]

title="Municipal Service Yard"
category="structure"


def apron():
    box(0,0,.06,8,8,.12,19)
    for s in (-1,1):
        box(s*2.064,0,.12,.116,8,.006,22)
        for j in range(7):
            box(s*3.033,(j-3)*1.084,.12,1.427,.137,.008,31)
    for t in (-1,1):
        box(0,t*2.802,.12,.147,1.158,.006,22)
        for s in (-1,1):
            loft([[(x,t*y,z) for x,y in [(0,2.16),(s*.483,2.643),(s*.483,2.814),(0,2.331)][::s*t]] for z in (.118,.127)],22)


def inspection():
    apron()
    for s in (-1,1):
        x=s*3.426
        box(x,0,2.483,.476,1.892,4.726,18)
        box(x,0,.622,.693,2.127,1.004,31)
        for i in range(4):
            box(x,-.967,1.492+i*.835,.343,.105,.476,23)
    box(0,0,4.596,7.687,2.276,.446,25)
    box(0,0,4.872,7.916,2.477,.131,20)
    for i in range(5):
        box((i-2)*.827,-1.148,4.592,.416,.081,.179,31)


def bins():
    apron()
    for i,c in enumerate((27,25,30)):
        y=(i-1)*2.434
        box(3.035,y,.754,1.593,2.164,1.268,c)
        box(3.035,y,1.402,1.687,2.234,.172,17)
        box(2.224,y,1.059,.077,1.261,.245,22)
        for s in (-1,1):
            box(3.035+s*.349,y,1.518,.052,1.982,.084,19)
        box(3.035,y-1.085,.879,.816,.034,.475,23)
        box(3.035,y-1.11,.882,.517,.032,.144,18)


def fill():
    apron()
    x=-3.042
    pot(x,1.147,.12,[(0,.887),(.369,.888),(.391,.756),(2.811,.756),(3.016,.478)],25,12)
    for z in (.784,2.481):
        pot(x,1.147,z,[(0,.789),(.133,.789)],20,12)
    rod((x,1.147,2.877),(x,1.147,3.86),.152,18,10)
    rod((x,1.147,3.731),(x,-1.886,3.731),.135,18,10)
    rod((x,-1.772,3.792),(x,-1.772,1.415),.104,24,8)
    pot(x,-1.772,1.246,[(0,.181),(.316,.181)],31,8)
    box(x,-1.783,.211,1.673,1.744,.182,17)
    for i in range(7):
        box(x+(i-3)*.211,-1.783,.324,.118,1.567,.064,19)


def spread():
    apron()
    x=3.017
    for s in (-1,1):
        for t in (-1,1):
            box(x+s*.651,t*1.174,1.401,.184,.184,2.562,17)
    loft([[(x+i*w,j*d,z) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
          for w,d,z in [(.284,.302,1.352),(.913,1.616,2.546),(.913,1.616,3.112)]],20)
    box(x,0,3.182,1.914,3.333,.176,30)
    box(x,0,1.244,.633,.648,.324,25)
    for y in (-.526,0,.526):
        box(x-.911,y,2.812,.062,.316,.318,22)


def booth():
    apron()
    x=-3.014
    box(x,0,1.513,1.726,2.843,2.786,22)
    box(x,0,1.932,1.811,2.931,1.116,24)
    for s in (-1,1):
        for t in (-1,1):
            box(x+s*.861,t*1.417,1.934,.112,.135,1.17,21)
        box(x+s*.844,0,1.94,.155,.112,1.181,21)
    box(x,0,2.828,1.958,3.206,.251,25)
    box(x+.796,-2.044,.786,.292,.325,1.332,31)
    box(x+.801,-2.044,1.649,.351,.417,.554,17)
    box(x+.801,-2.264,1.658,.273,.044,.192,28)


items={
    inspection:("Inspection canopy","open lane",None,(-8,5.324,0,0)),
    apron:("Dispatch apron","arrows road",None,(0,5.324,0,0)),
    bins:("Sorting containers","waste depot",None,(8,5.324,0,0)),
    fill:("Water draw station","tanker hose",None,(-8,-5.324,0,0)),
    spread:("Rock salt hopper","deicer storage",None,(0,-5.324,0,0)),
    booth:("Yard control booth","gate pass",None,(8,-5.324,0,0)),
}
base=proxy(0,.06,0,8,.12,8)
proxies={
    "inspection":[base,proxy(0,4.651,0,7.884,.557,2.426)]+[proxy(s*3.426,2.247,0,.694,4.254,2.127) for s in (-1,1)],
    "apron":[base],
    "bins":[base,proxy(3.035,.812,0,1.687,1.384,7.108)],
    "fill":[base,proxy(-3.042,1.645,-1.147,1.771,3.05,1.771),proxy(-3.042,2.571,1.772,.365,2.632,.365),proxy(-3.042,.221,1.783,1.673,.202,1.744)],
    "spread":[base,proxy(3.017,1.695,0,1.914,3.15,3.333)],
    "booth":[base,proxy(-3.014,1.537,0,1.843,2.834,2.972),proxy(-2.218,1.023,2.044,.348,1.806,.419)],
}
route=[(-12.703,0),(12.703,0)]
