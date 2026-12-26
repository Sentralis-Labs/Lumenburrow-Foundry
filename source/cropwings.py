"""Bush Planes and Farm Aircraft. Static parked utility fleet in metres."""
from source.mesh import pot,rod,box,loft,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("252331 454353 677480 9ba8ad d1ccc1 fcebc9 993735 df543c e88a36 ffc651 1b454c 387784 78bacc 516444 93a94d 895238".split())
theme=["classic","rural","aviation"]

title="Bush Planes and Farm Aircraft"
category="vehicle"


def fuselage(h,length,c):
    rings=[]
    for y,r,dz in [(-.4,.354,0),(-.336,.487,0),(-.09,.547,.071),(.131,.431,.059),(.579,.109,.35)]:
        rings.append([(r*cos(i*pi/4),y*length,h+dz-r*.932*sin(i*pi/4)) for i in range(8)])
    loft(rings,c)
    box(0,length*.481,h+.379,2.423,.492,.088,c)
    box(0,length*.491,h+.733,.125,.743,.832,c)


def canopy(h,c):
    box(0,-.248,h+.617,.824,1.271,.388,27)
    box(0,-.246,h+.84,.903,1.312,.101,c)
    for s in (-1,1):
        box(s*.416,-.372,h+.629,.073,.082,.389,20)


def wings(span,y,z,d,c,t):
    for s in (-1,1):
        def section(u):
            x=s*u*span/2
            chord=d*(1-.41*max(0,u-.425))
            mid=y+d*.211*u*u
            return x,mid-chord/2,mid+chord/2
        for a,b,color in [(0,.49,c),(.49,.601,t),(.601,.922,c),(.922,1,t)]:
            l,r=sorted([section(a),section(b)])
            loft([[(l[0],l[1],h),(r[0],r[1],h),(r[0],r[2],h),(l[0],l[2],h)] for h in (z-.071,z+.071)],color)


def prop(x,y,z,r):
    assert z-r>.19
    rod((x,y+.142,z),(x,y-.259,z),.148,17,8)
    box(x,y-.181,z,.116,.079,r*2,16)
    for s in (-1,1):
        box(x,y-.184,z+s*(r-.08),.124,.086,.16,25)


def wheels(h,front,rear,w,r):
    for s in (-1,1):
        rod((s*.194,front,h-.116),(s*w,front,r),.061,18,6)
        rod((s*(w-.105),front,r),(s*(w+.11),front,r),r,16,10)
        rod((s*(w+.081),front,r),(s*(w+.132),front,r),r*.493,19,8)
    rod((0,rear,h+.176),(0,rear,.146),.051,18,6)
    rod((-.1,rear,.148),(.1,rear,.148),.148,16,10)


def bush():
    fuselage(1.018,5.39,23)
    wheels(1.018,-.783,2.362,.969,.329)
    canopy(1.018,21)
    wings(8.713,-.216,1.956,1.491,21,23)
    for s in (-1,1):
        rod((s*.331,-.316,.836),(s*2.841,-.317,1.96),.054,18,6)
    prop(0,-2.14,1.018,.799)


def crop():
    fuselage(1.113,5.912,25)
    wheels(1.113,-1.173,2.695,1.273,.299)
    canopy(1.113,16)
    wings(9.448,-.592,.899,1.323,25,16)
    for x in (-4,-2,2,4):
        rod((x,-.316,.902),(x,.326,.62),.043,17,5)
    rod((-4.427,.314,.616),(4.427,.314,.616),.039,18,6)
    for i in range(15):
        x=.609*i-4.263
        pot(x,.312,.449,[(0,.061),(.164,.044)],17,5)
    prop(0,-2.354,1.113,.847)


def twin():
    fuselage(1.155,6.01,20)
    wheels(1.155,-.932,2.693,1.184,.258)
    canopy(1.155,27)
    wings(10.214,-.411,1.144,1.483,20,27)
    for s in (-1,1):
        rod((s*1.749,.335,1.161),(s*1.749,-1.621,1.161),.337,27,10)
        prop(s*1.749,-1.615,1.161,.896)
        box(s*.419,.774,1.273,.097,1.171,.511,27)
        box(s*.469,.761,1.398,.064,.886,.137,28)


def biplane():
    fuselage(.987,4.914,22)
    wheels(.987,-.894,2.135,.746,.25)
    wings(6.724,-.29,.773,1.073,22,21)
    wings(7.433,-.453,2.28,1.197,23,21)
    for x in (-2.58,-.498,.498,2.58):
        for d in (-.41,.41):
            rod((x,-.291+d,.737),(x,-.453+d,2.292),.051,17,5)
    box(0,-.561,1.568,.801,.096,.431,28)
    box(0,.092,1.521,.577,.166,.329,31)
    prop(0,-1.957,.987,.761)


def floats():
    fuselage(1.268,5.51,27)
    canopy(1.268,20)
    wings(9.122,-.197,2.212,1.227,27,25)
    for s in (-1,1):
        box(s*.927,-.088,.175,.501,3.971,.35,20)
        box(s*.927,-.246,.378,.387,3.614,.111,28)
        for y in (-.864,.732):
            rod((s*.199,y,1.258),(s*.927,y,.341),.074,17,6)
        rod((s*.294,-.279,1.059),(s*2.813,-.373,2.209),.062,18,6)
    prop(0,-2.198,1.268,.942)


def glider():
    fuselage(.742,5.64,21)
    wheels(.742,-.657,2.47,.601,.163)
    box(0,-.846,1.226,.701,1.575,.375,28)
    wings(10.662,.092,.984,.864,21,23)
    for s in (-1,1):
        box(5.24*s,.092,1.168,.097,.73,.313,23)
    pot(0,2.65,1.768,[(0,.088),(.185,.087)],23,7)


items={
    bush:("High wing scout","tundra tires",None,(-11,4.699,0,0)),
    crop:("Spray plane","farm boom",None,(0,4.699,0,0)),
    twin:("Twin courier","mail aircraft",None,(11,4.699,0,0)),
    biplane:("Field biplane","open cockpit",None,(-11,-4.699,0,0)),
    floats:("Lake floatplane","pontoon pair",None,(0,-4.699,0,0)),
    glider:("Survey glider","long wings",None,(11,-4.699,0,0)),
}
proxies={}
for fn,h,length,span,y,z,d in [
    (bush,1.018,5.39,8.713,-.216,1.956,1.491),
    (crop,1.113,5.912,9.448,-.592,.899,1.323),
    (twin,1.155,6.01,10.214,-.411,1.144,1.483),
    (biplane,.987,4.914,6.724,-.29,.773,1.073),
    (floats,1.268,5.51,9.122,-.197,2.212,1.227),
    (glider,.742,5.64,10.662,.092,.984,.864)]:
    proxies[fn.__name__]=[proxy(0,h,-length*.084,.933,.953,length*.958)]+[proxy(s*(span+.933)/4,z,-y,(span-.933)/2,.149,d) for s in (-1,1)]
proxies["biplane"].append(proxy(0,2.28,.453,7.433,.15,1.197))
route=[(-17.341,0),(17.37,0)]
