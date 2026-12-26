from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","city","tram"]


from source.collision import box as proxy

title="Retro Street Railway Modules"
category="structure"


def track(c):
    box(0,0,.0625,4,4,.125,c)
    for x in (-.75,.75):
        box(x,0,.165,.126,4,.08,25)


def straight():
    track(17)
    for i in range(9):box(0,(i-4)*.44,.145,2.079,.189,.04,19)
    for x in (-1.561,1.561):box(x,0,.163,.383,4,.076,31)


def crossing():
    track(31)
    for i in range(8):
        x=(i-3.5)*.494
        box(x,0,.152,.307,2.761,.054,26)
    for y in (-1.638,1.638):box(0,y,.152,4,.147,.054,27)


def park():
    track(22)
    for j in range(8):
        y=(j-3.5)*.5
        box(0,y,.159,1.271,.492,.068,23 if j%2 else 22)
        for s in (-1,1):
            box(s*1.444,y,.161,1.112,.495,.072,23)
            for i in range(3):
                x=s*(1.037+.292*i)
                pot(x,y+.087*sin(i+j),.192,[(0,.091),(.119,.032)],24 if i!=1 else 27,5)


def stop():
    track(18)
    box(1.747,0,.229,.506,4,.208,31)
    box(1.548,0,.334,.104,4,.029,27)
    for y in (-1.204,1.204):
        box(1.841,y,1.588,.127,.135,2.586,16)
    box(1.768,0,2.88,.464,3.167,.156,29)
    box(1.839,0,1.774,.122,2.364,1.063,22)
    for i in range(4):box(1.912,0,1.507+i*.165,.036,1.798-.21*i,.053,26)


def signal():
    track(16)
    pot(1.694,0,.12,[(0,.281),(.418,.224)],19,8)
    box(1.694,0,1.536,.168,.18,2.514,31)
    box(1.694,0,2.982,.54,.411,1.391,17)
    for i,c in enumerate((24,27,29)):
        z=2.591+.41*i
        rod((1.694,-.192,z),(1.694,-.289,z),.169,c,10)
        box(1.694,-.288,z+.188,.411,.235,.059,31)


def gantry():
    straight()
    for s in (-1,1):
        x=1.766*s
        box(x,0,2.761,.22,.244,5.382,18)
        box(x,0,.487,.419,.431,.743,19)
        for i in range(3):box(x,0,4.386+i*.233,.319,.351,.109,27)
    box(0,0,5.383,3.758,.251,.271,31)
    box(0,0,5.548,2.481,.318,.217,24)


items={
    straight:("Sleeper track","rail",(4,.205,4),(-4.147,3.275,0,0)),
    crossing:("Striped pedestrian crossing","pedestrian",(4,.205,4),(0,3.275,0,0)),
    park:("Planted reservation","flowers",(4,.205,4),(4.147,3.275,0,0)),
    stop:("Timetable platform","station",None,(-4.147,-3.275,0,0)),
    signal:("Three aspect signal","lights",None,(0,-3.275,0,0)),
    gantry:("Traction gantry","overhead",None,(4.147,-3.275,0,0)),
}
deck=proxy(0,.1025,0,4,.205,4)
proxies={
    "stop":[deck,proxy(1.747,.269,0,.506,.128,4),proxy(1.841,1.631,0,.14,2.596,2.537)],
    "signal":[deck,proxy(1.694,1.921,0,.553,3.432,.513)],
    "gantry":[deck]+[proxy(x,2.749,0,.394,5.088,.412) for x in (-1.766,1.766)]+[proxy(0,5.392,0,3.758,.266,.251)],
}
route=[(-6.848,0),(6.821,0)]
