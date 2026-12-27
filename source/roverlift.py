from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("18152b 25223c 373558 554673 8d85a4 bfb5bf f4e3c4 fdf3e2 152744 206077 21b5c8 5bf5e4 99275c e13869 ef692b f8c931".split())
category="structure"
theme=["retro","lunar","loading"]


title="Retro Rover Loading Lifts"


def base():
    box(0,0,.118,2.584,1.718,.236,17)
    for y in (-.814,.814):
        box(0,y,.24,2.581,.127,.104,26)


def plate(z):
    box(0,0,z,2.522,1.61,.221,19)
    for x in (-.967,-.671,.671,.967):
        box(x,0,z+.111,.173,1.524,.031,31)


def scissor():
    base()
    for y in (-.583,.583):
        for s in (-1,1):
            rod((s*.992,y,.213),(-s*.992,y,1.227),.132,20)
        rod((0,y-.191,.721),(0,y+.191,.721),.172,30,8)
    plate(1.273)


def piston():
    base()
    pot(0,0,.191,[(0,.641),(.727,.644),(.832,.377),(1.281,.348)],20,10)
    for z in (.311,.71):
        pot(0,0,z,[(0,.667),(.116,.674)],29,10)
    plate(1.489)


def forks():
    base()
    for y in (-.487,.487):
        box(-1.041,y,1.103,.197,.211,1.826,26)
        box(-.866,y,1.077,.176,.167,1.298,20)
        box(.165,y,.506,2.204,.236,.132,31)
    box(-1.041,0,2.02,.261,1.327,.167,17)


def beam():
    base()
    for x in (-1.061,1.061):
        for y in (-.722,.722):
            box(x,y,1.261,.213,.202,2.114,18)
        box(x,0,2.316,.269,1.692,.193,20)
    box(0,0,2.319,2.312,.306,.243,29)
    box(.16,0,2.128,.614,.487,.306,16)
    for y in (-.219,.219):
        rod((.152,y,2.106),(.152,y*2,1.018),.059,20)
    box(.152,0,.988,.169,1.271,.141,31)


def cradle():
    base()
    for x in (-.957,.957):
        box(x,0,.522,.411,1.137,.617,19)
        for s in (-1,1):
            box(x,s*.46,.889,.413,.251,.266,30)
            rod((x-.272,s*.317,.857),(x+.272,s*.317,.857),.132,20,8)
    box(0,0,.407,1.908,.191,.149,17)


def tilting():
    base()
    box(-.884,0,.626,.239,1.401,.84,26)
    rod((-1.035,0,1.05),(.893,0,.303),.159,20)
    loft([[(x,y,.723-x*.347+z) for x,y in ((-1.122,-.727),(1.201,-.727),(1.201,.727),(-1.122,.727))]
          for z in (0,.151)],19)
    for y in (-.671,.671):
        rod((-1.071,y,1.279),(1.126,y,.504),.084,31)


def cage():
    base()
    for y in (-.718,.718):
        for x in (-1.136,1.136):
            box(x,y,1.19,.132,.141,2.141,29)
        for z in (1.526,2.186):
            box(0,y,z,2.388,.108,.113,18)
    plate(.816)
    box(0,0,.489,.593,.573,.566,24)


def spin():
    base()
    pot(0,0,.218,[(0,.762),(.171,.748),(.329,.507),(.517,.507)],19,12)
    pot(0,0,.69,[(0,.817),(.229,.817)],24,12)
    for i in range(8):
        a=tau*i/8
        rod((0,0,.928),(.793*cos(a),.793*sin(a),.928),.068,26)
    for x in (-.867,.867):
        box(x,0,.921,.571,1.344,.161,30)


items={
    beam:("Traveling sling gantry","crossbar",(2.47,2.276,1.627),(-4.5,1.8,0,0)),
    cage:("Guide cage elevator","rails",(2.433,2.136,1.616),(-1.5,1.8,0,0)),
    piston:("Piston loading table","column",(2.483,1.556,1.603),(1.5,1.8,0,0)),
    forks:("Freight fork mast","tines",(2.477,1.382,1.572),(4.5,1.8,0,0)),
    cradle:("Axle roller cradle","supports",(2.45,.907,1.661),(-4.5,-1.8,0,0)),
    scissor:("Scissor bay lift","arms",(2.484,1.327,1.606),(-1.5,-1.8,0,0)),
    spin:("Indexing rover turntable","pads",(2.491,.96,1.653),(1.5,-1.8,0,0)),
    tilting:("Inclined load stand","panel",(2.483,.987,1.621),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
