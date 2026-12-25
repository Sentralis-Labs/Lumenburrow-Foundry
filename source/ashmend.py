"""Ashmend. Field repairs on a breached curtain wall."""
title="Ashmend   /   Curtain repairs"
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
palette.extend("3d3542 58505a 76676a 94807a b29b8b d6bf9d 563632 835036 b07946 d69b58 953932 d05b3c".split())
category="structure"


def wall(fault=False):
    box(0,0,1.394,2.998,1.551,2.788,17)
    for j in range(7):
        for i in range(4+j%2):
            x=-1.5+.75*i-.375*(j%2)
            a=max(-1.5,x)
            b=min(1.5,x+.75)
            hit=fault and i==1+j%2
            box((a+b)/2,0,.2+j*.4,b-a-.013,1.608 if hit else 1.657,.391,21 if hit else 18+(i+2*j)%3)
            if hit:
                for s in [-1,1]:
                    box(x+.375+s*.172,-.836,.2+j*.4,.318,.079,.31,20)
    for j in range(5):
        box((j-2)*.6,0,2.9,.594,1.756,.2,20)


def teeth(high=False):
    box(0,-.636,3.204,2.998,.483,.408,18)
    for j in range(3):
        x=j-1
        z=3.666+.13*(1-j) if high else 3.647
        box(x,-.636,(3.408+z)/2,.592,.477,z-3.408,19)
        box(x,-.636,z+.079,.664,.523,.158,21)


def breach():
    for s in [-1,1]:
        for i in range(7):
            w=[.766,.59,.477,.513,.371,.58,.672][i]
            box(s*(1.5-w/2),0,.194+i*.388,w-.009,1.65,.388,18+i%3)
        box(0,s*.521,2.791,2.995,.163,.172,22)
        box(s*1.184,-.62,3.326,.568,.431,.652,19)
    for j in range(12):
        box((j-5.5)*.25,0,2.936,.24,1.713,.128,23+j%3)
    box(0,-.588,3.467,2.397,.098,.146,24)


def stair():
    wall()
    teeth(True)
    for j in range(4):
        x=-1.113+j*.747
        box(x,-.878,.274+j*.41,.704,.104,.395,17)
        box(x,-.956,.399+j*.41,.589,.083,.106,21)


def fill():
    wall(True)
    teeth()
    for j in range(3):
        box(-.182,-.938,.55+j*.794,1.324,.129,.156,16)
        for s in [-1,1]:
            box(-.182+s*.54,-1.022,.55+j*.794,.111,.057,.237,20)


def brace():
    wall()
    teeth()
    for s in [-1,1]:
        x=.819*s
        box(x,-1.514,.118,.32,1.392,.236,22)
        box(x,-.927,1.352,.26,.202,2.487,23)
        rod((x,-2.061,.161),(x,-.916,2.337),.149,24)
        for z in [.369,2.344]:box(x,-.949,z,.278,.247,.14,16)
    box(0,-1.064,1.289,2.354,.168,.19,23)


def scaffold():
    wall()
    box(0,0,2.794,2.974,1.54,.024,17)
    for s in [-1,1]:
        box(1.152*s,-1.425,1.994,.136,1.041,.112,22)
    for s in [-1,1]:
        for y in [-1.033,-1.833]:
            box(1.152*s,y,1.59,.14,.14,3.18,22)
        rod((-1.162*s,-1.873+s*.042,.132),(1.162*s,-1.873+s*.042,1.991),.087,24)
    for j in range(5):
        box(0,-1.889+j*.231,2.098,2.904,.222,.12,23+j%3)
    box(0,-1.839,2.968,2.437,.124,.112,23)
    for j in range(3):
        box(-.923+j*.54,-.601,3.133,.525,.436,.266,19+j)


def banner():
    wall()
    teeth()
    rod((-1.367,-1.009,2.659),(1.367,-1.009,2.659),.084,23,8)
    for s in [-1,1]:
        box(s*1.116,-.909,2.667,.158,.366,.19,16)
    box(0,-1.033,1.81,1.642,.074,1.817,26)
    for s in [-1,1]:
        box(s*.714,-1.081,1.81,.064,.037,1.807,25)
    for j in range(5):
        box((j-2)*.233,-1.049,.831+abs(j-2)*.127,.234,.074,.577,26)
    for s in [-1,1]:
        rod((s*.403,-1.117+s*.022,1.264),(-s*.403,-1.117+s*.022,2.267),.061,25)
        box(s*.406,-1.119-s*.022,2.278,.348,.092,.18,21)


items={
    stair:("Stepped merlons","parapet rising",None,(-7.5,0,0,0)),
    brace:("Timber shores","braced wall",None,(-4.5,0,0,0)),
    breach:("Bridged breach","broken span",None,(-1.5,0,0,0)),
    scaffold:("Work deck","scaffold repair",None,(1.5,0,0,0)),
    fill:("Bonded crack","stapled stone",None,(4.5,0,0,0)),
    banner:("Crew marker","crossed hammers",None,(7.5,0,0,0)),
}
proxies={m.__name__:[proxy(0,1.5,0,3,3,1.656)] for m in items}
proxies["breach"]=[proxy(0,2.85,0,3,.3,1.68)]+[proxy(s*1.247,1.35,0,.506,2.7,1.646) for s in [-1,1]]
for m in items:
    if m!=scaffold:
        proxies[m.__name__].append(proxy(0,3.341,.634,2.976,.682,.477))
proxies["scaffold"]+=[proxy(0,2.099,1.435,2.917,.12,1.137)]+[proxy(s*1.151,1.014,1.833,.149,2.028,.149) for s in [-1,1]]
proxies["brace"]+=[proxy(s*.819,.638,1.519,.298,1.276,1.354) for s in [-1,1]]
route_height=3.911
route=[(-8.55,-.158),(8.55,-.158)]
