from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","abbey","cloister"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)


def lancet(x,y,z,r,h,c,d=.079):
    for s in (-1,1):
        count=4 if r<.5 else 6
        for j in range(count):
            t,u=j*pi/(3*count),(j+1)*pi/(3*count)
            def edge(a,k):
                return (x+s*(r*(2*cos(a)-1)+k*(1-a*3/pi)),z+h*sin(a)/sin(pi/3)+k*sin(a))
            points=[edge(t,0),edge(u,0),edge(u,.198*r),edge(t,.198*r)]
            loft([[(a,b,g) for a,g in points[::s]] for b in (y-d,y+d)],c+j%2)

title="Gothic Abbey Cloister"
category="structure"


def floor():
    box(0,0,.061,3,2.214,.122,17)
    for j in range(6):
        box(j*.5-1.25,0,.141,.5,2.214,.038,19+j%2)


def bay(inner=True):
    floor()
    for s in (-1,1):
        x=s*1.231
        pot(x,0,.16,[(0,.251),(.221,.257),(.34,.181),(2.182,.181),(2.272,.245),(2.367,.253)],19,8)
        for y in (-.178,.178):rod((x,y,.385),(x,y,2.475),.066,21,7)
        pinnacle(x,0,2.527,.221,1.078)
    lancet(0,0,2.509,1.119,1.337,20,.173)
    if inner:lancet(0,-.164,2.51,1.057,1.241,18,.072)
    pinnacle(0,0,3.918,.151,.643)


def entry():
    bay()


def rail():
    bay()
    box(0,0,.248,2.147,.29,.176,18)
    box(0,0,1.035,2.158,.293,.16,21)
    for j in range(7):
        pot((j-3)*.283,0,.319,[(0,.124),(.191,.072),(.469,.056),(.651,.121)],20,6)


def screen():
    bay(False)
    box(0,.083,1.291,2.217,.092,2.262,33)
    for x in (-.713,0,.713):
        box(x,.014,.89,.614,.064,1.46,34 if x else 26)
        lancet(x,0,1.607,.311,.581,21)
        for s in (-1,1):box(x+s*.309,0,.89,.067,.154,1.46,20)
        rod((x,-.019,1.821),(x,.062,1.821),.143,29,8)


def rose():
    floor()
    box(0,.129,1.714,3,.486,3.108,18)
    rod((0,-.145,1.843),(0,-.094,1.843),1.233,20,16)
    rod((0,-.174,1.843),(0,-.133,1.843),1.096,17,16)
    for j in range(12):
        a=j*pi/6
        x,z=.803*cos(a),1.843+.803*sin(a)
        rod((x,-.194,z),(x,-.164,z),.196,[26,31,35][j%3],8)
        rod((0,-.191,1.843),(x,-.191,z),.046,22,6)
    rod((0,-.263,1.843),(0,-.162,1.843),.291,29,10)
    for s in (-1,1):pinnacle(s*1.221,.126,3.268,.213,.935)


def buttress():
    floor()
    box(0,.545,1.807,3,.536,3.294,19)
    for s in (-1,1):
        x=s*1.139
        for j in range(4):
            d=1.368-j*.327
            box(x,.311-d/2,.53+j*.74,.594-j*.063,d,.74,18+j%2)
        pinnacle(x,.433,3.454,.284,1.114)
    for j in range(5):
        box(0,.251,.769+j*.542,1.681,.061,.082,20)


def tomb():
    floor()
    box(0,.683,1.592,3,.481,2.864,17)
    lancet(0,.362,1.749,1.077,.982,20,.129)
    for x in (-1.136,1.136):pot(x,.32,.16,[(0,.178),(1.608,.156)],20,8)
    box(0,-.189,.328,2.14,.983,.336,18)
    box(0,-.189,.726,1.942,.816,.467,20)
    box(0,-.189,1.018,2.093,.964,.152,22)
    for x in (-.67,0,.67):rod((x,-.643,.732),(x,-.576,.732),.151,31,6)


items={
    entry:("Pointed arcade","arch",None,(-3,2.653,0,0)),
    rail:("Balustrade bay","rail",None,(0,2.653,0,0)),
    screen:("Triple lancet screen","glass",None,(3,2.653,0,0)),
    rose:("Rose window wall","tracery",None,(-3,-2.653,0,0)),
    buttress:("Stepped buttress","wall",None,(0,-2.653,0,0)),
    tomb:("Memorial alcove","tomb",None,(3,-2.653,0,0)),
}
slab=proxy(0,.08,0,3,.16,2.214)
frame=[slab,proxy(0,3.286,0,2.976,1.572,.51)]+[proxy(s*1.231,1.33,0,.52,2.34,.52) for s in (-1,1)]
proxies={
    "entry":frame,
    "rail":frame+[proxy(0,.637,0,2.081,.954,.293)],
    "screen":frame+[proxy(0,1.291,0,2.147,2.262,.27)],
    "rose":[slab,proxy(0,1.714,-.062,3,3.108,.611)],
    "buttress":[slab,proxy(0,1.807,-.545,3,3.294,.536)]+[proxy(s*1.139,1.268,.308,.574,2.216,1.131) for s in (-1,1)],
    "tomb":[slab,proxy(0,1.592,-.617,3,2.864,.614),proxy(0,.627,.182,2.153,.934,.994)],
}
route=[(-5.97,0),(5.982,0)]
