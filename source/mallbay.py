"""Shopping Mall Concourse. Four metre floor modules with a 12 cm deck."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("232333 3f4956 657589 95acb7 c1d1d4 e4e7de f9ecd7 fff6ef 18596b 367f93 76c3ca a5344c e65d53 efb060 538051 89b954".split())
theme=["classic","modern","shopping"]

title="Shopping Mall Concourse"
category="structure"


def floor():
    box(0,0,.041,4,4,.082,19)
    for i in range(8):
        for j in range(8):
            c=20 if i in (0,7) or j in (0,7) else 21 if (i+j)%2 else 23
            box(.5*i-1.75,.5*j-1.75,.101,.497,.497,.038,c)


def directory():
    floor()
    x=-1.371
    box(x,1.419,.207,1.033,.841,.174,17)
    box(x,1.419,1.123,.921,.376,1.713,24)
    box(x,1.198,1.275,.839,.077,1.196,16)
    box(x,1.142,1.375,.719,.046,.82,21)
    for j in range(3):
        box(x-.199,1.108,1.123+.226*j,.233,.031,.178,25+j)
        box(x+.152,1.108,1.123+.226*j,.234,.031,.181,27+j)
    box(x,1.107,.823,.31,.132,.044,20)


def entrance():
    floor()
    for s in (-1,1):
        box(s*1.681,1.669,1.512,.638,.662,2.784,17)
        box(s*1.681,1.326,1.439,.468,.072,2.408,26)
        for j in range(3):
            box(s*1.681,1.278,1.042+.508*j,.342,.06,.049,23)
    box(0,1.614,2.972,4,.772,.736,24)
    for j in range(5):
        box((j-2)*.324,1.207,2.98,.228,.086,.176+.123*(2-abs(j)),29 if j==2 else 23)
    box(0,1.562,3.361,4,.876,.104,19)


def divider():
    floor()
    for j in range(5):
        box((j-2)*.954,1.834,.683,.087,.097,1.126,17)
    for i in range(4):
        box((i-1.5)*.954,1.834,.675,.912,.053,.906,26)
        for z in (.564,.666):
            box((i-1.5)*.954,1.803,z,.807,.013,.046,21)
    box(0,1.834,1.27,4,.123,.108,18)


def planter():
    floor()
    box(0,1.452,.397,3.226,.873,.554,21)
    box(0,1.452,.663,3.338,.954,.128,18)
    box(0,1.452,.738,3.204,.814,.042,17)
    for j in range(9):
        x=(j-4)*.344
        for k in range(3):
            a=j*1.748+2.094*k
            rod((x,1.452,.738),(x+.264*cos(a),1.452+.298*sin(a),1.034+.108*((j+k)%3)),.119,30+k%2,5)


def arrows():
    floor()
    for s in (-1,1):
        box(s*1.788,0,1.763,.424,.566,3.286,21)
        box(s*1.788,0,.265,.424,.615,.29,17)
    box(0,0,3.274,4,.584,.281,18)
    box(0,0,2.869,2.815,.196,.573,24)
    for s in (-1,1):
        for y in (-.112,.112):
            box(s*.687,y,2.883,.493,.058,.083,23)
            for t in (-1,1):
                rod((s*.903,y,2.883),(s*.748,y,2.883+t*.143),.044,23,6)
            box(s*.263,y,2.883,.187,.058,.235,28 if s==1 else 29)


items={
    entrance:("Open shopfront","entry opening",None,(-4,2.924,0,0)),
    floor:("Porcelain floor","checker tile",None,(0,2.924,0,0)),
    directory:("Touch directory","map kiosk",None,(4,2.924,0,0)),
    planter:("Atrium planter","green trough",None,(-4,-2.924,0,0)),
    arrows:("Wayfinding span","direction arrows",None,(0,-2.924,0,0)),
    divider:("Gallery barrier","guard rail",None,(4,-2.924,0,0)),
}
base=proxy(0,.06,0,4,.12,4)
proxies={
    "floor":[base],
    "directory":[base,proxy(-1.371,1.051,-1.382,.939,1.862,.532)],
    "divider":[base,proxy(0,.721,-1.834,4,1.202,.123)],
    "planter":[base,proxy(0,.533,-1.452,3.338,.826,.954)],
    "arrows":[base,proxy(0,2.999,0,3.152,.833,.584)]+[proxy(s*1.788,1.763,0,.424,3.286,.566) for s in (-1,1)],
    "entrance":[base,proxy(0,3.007,-1.611,2.724,.806,.778)]+[proxy(s*1.681,1.763,-1.669,.638,3.286,.662) for s in (-1,1)],
}
route=[(-6.759,0),(6.761,0)]
