"""Reed margins and sedge beds for a shallow fen with a 24 cm waterline."""
from math import sin, cos, pi
from source.mesh import palette, pot, rod, loft

category = "vegetation"
theme = ["fen","wetland","peat"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("37252a 5f392f 8b5b3a ae7747 b39054 e3bf79 f9e4aa 284a40 436944 749552 7eae7c bccd7e".split())
sides = (-1,1)


title = "Fen Reeds and Sedge Beds"


def peat(r,h):
    pot(0,0,0,[(0,r),(.68*h,r*.81),(h,r*.685)],H,6)


def tip(x,y,z,u,v,h,w,c):
    loft([[(x+u*t+a*w*f,y+v*t+b*w*f,z+h*t)
           for a,b in [(.7,0),(-.5,1),(-.5,-1)]]
          for t,f in [(0,.42),(.45,1),(1,.081)]],c)


def cotton():
    peat(.563,.331)
    for i in range(6):
        a=i*2.4
        x,y=.626*cos(a),.56*sin(a)
        z=.994+.264*cos(i*1.3)
        rod((.43*x,.43*y,.203),(x,y,z),.031,S,3)
        pot(x,y,z-.036,[(0,.042),(.116,.144),(.242,.084)],W,4)
        rod((.45*x,.45*y,.23),(.29*x,.29*y,z*.751),.071,I,3)


def broken():
    # Straw stubs and snapped culms after winter.
    peat(.692,.238)
    for i in range(10):
        a=i*2.4
        x,y=.438*cos(a),.412*sin(a)
        z=.769+.281*sin(i*.781)
        rod((x,y,.083),(x,y,z),.062,O if i%2 else C,5)
        if i%2:
            rod((x,y,z-.032),(x+.444,y+.194,z-.106),.045,M)
        else:
            pot(x,y,z-.024,[(0,.036),(.051,.037)],W,3)


def arrow():
    peat(.352,.181)
    for i in range(4):
        a=i*2*pi/4+.24
        x,y=.543*cos(a),.543*sin(a)
        z=.921+.354*sin(i*1.63)
        rod((0,0,.135),(x,y,z),.048,T,4)
        for j in (-1,0,1):
            b=a+1.789*j
            tip(x,y,z-.026,.318*cos(b),.318*sin(b),.398-.326*abs(j),.116,I if j else K)


def mace():
    # Tightly grouped, alternating globes on the flowering stems.
    peat(.42,.241)
    for s in sides:
        rod((0,0,.164),(s*.391,0,1.596),.043,S,4)
        for i in range(4):
            z=1.009+.178*i
            x=s*(.391*(z-.164)/1.432+.069*(-1)**i)
            pot(x,0,z-.091,[(0,.074),(.114,.136),(.196,.043)],O if i<2 else M,4)
    for i in range(7):
        a=i*2.4
        rod((0,0,.197),(.53*cos(a),.52*sin(a),.923+.153*sin(i)),.063,T,3)


def sedge():
    peat(.481,.621)
    pot(0,0,.533,[(0,.424),(.127,.483)],F,6)
    for i in range(10):
        a=i*2.4
        x,y=.414*cos(a),.414*sin(a)
        z=1.047+.222*cos(i)
        rod((x*.69,y*.69,.61),(x,y,z),.058,S if i%2 else T,3)
        rod((x,y,z-.017),(x*1.88,y*1.88,.458+.19*sin(i)),.041,K if i%2 else O,3)
    for i in range(4):
        rod((0,0,.557),(.256*cos(i*1.7),.256*sin(i*1.7),1.323+.214*cos(i)),.051,I,4)


def tassel():
    peat(.41,.186)
    for s in sides:
        x=.337*s
        rod((.132*s,.043,.087),(x,.043,1.783),.048,F)
        for i in range(5):
            z=1.31+.091*i
            y=.163*(-1)**i
            rod((s*(.132+.205*(z-.087)/1.696),.043,z),(x+.244,y,1.522+.097*i),.065,M if i%2 else O,4)
        for i in range(4):
            z=.277+.219*i
            tip(s*(.132+.205*(z-.087)/1.696),.043,z,.498*(-1)**i,-.039,.234,.096,T)


def spikerush():
    # Repeated joint rings on sparse upright marsh spikes.
    peat(.699,.164)
    for i in range(5):
        a=i*2*pi/5
        x,y=.487*cos(a),.357*sin(a)
        z=.918+.334*sin(4.1*i)
        rod((x,y,.062),(x,y,z),.051,I,4)
        for j in (1,2):
            pot(x,y,z*j/3,[(0,.067),(.069,.067)],F,4)
        pot(x,y,z-.037,[(0,.066),(.24,.013)],R,4)


def edge():
    # Ribbon of emergent sedge leaves on the edge of an elongated mat.
    loft([[(1.117*r*x,.436*r*y,z) for x,y in [(-1,0),(-.56,-1),(.894,-.673),(1,.489),(-.671,1)]]
          for z,r in [(0,1),(.256,.94)]],D)
    for i in range(12):
        x=(i-5.5)*.144
        y=.077*sin(i*2)
        h=.484+.156*sin(i*2.4)
        loft([[(x+r*u,y+dy+r*v,z) for u,v in [(1,0),(-.731,.481),(-.731,-.481)]]
              for z,dy,r in [(.153,0,.067),(.26+h*.55,-.104,.121),(.263+h,-.174,.012)]],S+i%4)
    for i in range(3):
        x=(i-1)*.44
        pot(x,.14,.214,[(0,.196),(.119,.161)],T,5)


items = {
    cotton: ("Cloud cotton sedge","white tufts",None,(-4.5,1.826,0,0)),
    broken: ("Snapped reed bed","winter stubble",None,(-1.5,1.826,0,0)),
    arrow: ("Arrow leaf clump","lobed",None,(1.5,1.826,0,0)),
    mace: ("Globular bur reed","globes",None,(4.5,1.826,0,0)),
    sedge: ("Cascading sedge stool","hummock",(.716,.611,.712),(-4.5,-1.826,0,0)),
    tassel: ("Straw tassel reeds","panicle",None,(-1.5,-1.826,0,0)),
    spikerush: ("Jointed spike rush","rings",None,(1.5,-1.826,0,0)),
    edge: ("Ribbon sedge margin","wet fringe",None,(4.5,-1.826,0,0)),
}
route = [(-6.02,0),(6.02,0)]
