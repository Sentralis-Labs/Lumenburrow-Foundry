"""Passenger Assistance Counters. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["public","transit","passenger"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("202934 364454 526375 98a4ac f3ce6c efead9 156366 229b9a fbb935 636d74 b3bfc1 b95847".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)

title = "Passenger Assistance Counters"

def counter():
    box(0,0,.067,2.316,.788,.134,D)
    for s in sides:
        h=.72 if s<0 else 1.015
        x=.565*s
        box(x,0,h/2,1.114,.733,h,F)
        box(x,0,h,1.14,.91,.082,B)
        box(x,-.367,.251,.991,.027,.094,S)
    box(0,.257,1.299,.08,.357,1.189,D)
    box(.557,.339,1.527,1.103,.068,.83,T)
    for i in range(7):
        box(.19+.129*i,.273,1.46,.057,.098,.096,I)
    box(.552,.309,1.944,1.153,.141,.069,G)


def forms():
    for s in sides:
        box(.513*s,0,.352,.123,.607,.704,I)
    box(0,.26,.551,1.023,.095,.267,F)
    box(0,0,.717,1.248,.723,.081,B)
    box(-.197,-.091,.771,.453,.397,.058,W)
    box(.401,.172,.818,.157,.166,.143,S)
    bend([(.387,.146,.876),(.253,.041,.985),(.132,-.214,.946),(.248,-.271,.783)],.021,D)
    rod((.129,-.116,.787),(.324,-.331,.787),.026,G)


def pencils():
    pot(0,0,0,[(0,.271),(.106,.259)],D,8)
    rod((0,0,.096),(0,0,.79),.062,T,8)
    pot(0,0,.748,[(0,.197),(.364,.24)],F,8)
    for i in range(7):
        x,y=.163*cos(i*.898),.163*sin(i*.898)
        rod((x,y,1.063),(x*1.42,y*1.42,1.393+.05*(i%3)),.029,G if i%2 else W)
    pot(0,0,1.081,[(0,.247),(.042,.25)],D,8)


def map():
    box(0,0,.067,1.374,.567,.134,D)
    box(0,0,.982,.67,.159,1.827,I)
    box(0,0,1.449,1.72,.184,1.162,S)
    box(0,-.089,1.448,1.589,.046,1.019,W)
    for s,c in [(-1,F),(1,C)]:
        bend([(-.66,-.114,1.462+s*.278),(-.221,-.114,1.462+s*.278),(.096,-.114,1.475),
              (.441,-.114,1.462-s*.182),(.669,-.114,1.462-s*.182)],.032,c)
        for x,z in ((-.223,1.462+s*.278),(.443,1.462-s*.182)):
            stud(x,-.112,z,.053)
    stud(.096,-.129,1.475,.062)
    box(0,-.225,.896,1.661,.341,.068,T)


def leaflets():
    for x in sides:
        rod((x*.397,.26,.061),(x*.397,-.028,1.506),.054,I)
        box(x*.397,0,.045,.136,.604,.09,D)
    for i in range(4):
        y,z=.022+i*.062,1.471-.284*i
        box(0,y,z,.883,.091,.449,S)
        for j,c in enumerate((W,G,B)):
            box((j-1)*.259,y-.064,z+.046,.224,.067,.319,c)
        box(0,y-.118,z-.098,.87,.072,.134,F)


def language():
    pot(0,0,0,[(0,.311),(.121,.34)],I,8)
    box(0,0,.638,.197,.152,1.093,D)
    box(0,0,1.369,.728,.237,.761,F)
    for i,c in enumerate((W,P,B)):
        z=1.148+i*.216
        box(-.097,-.121,z,.389,.051,.148,c)
        stud(.208,-.099,z,.065)
        for j in range(i+1):
            box(-.232+j*.088,-.154,z,.047,.02,.058,S)


def tray():
    box(0,0,.443,.587,.581,.886,S)
    pot(0,0,.847,[(0,.594),(.126,.631)],B,12)
    pot(0,0,.968,[(0,.566),(.02,.568)],D,12)
    for i in range(4):
        x,y=cos(i*pi/2),sin(i*pi/2)
        rod((0,0,1.021),(.579*x,.579*y,1.021),.052,G)
        box(.243*(x+y),.243*(x-y),.997,.189,.161,.038,W)
    pot(0,0,.979,[(0,.085),(.194,.078)],F,8)


def privacy():
    box(0,0,.091,.89,.723,.182,I)
    box(0,.113,.914,.467,.307,1.681,D)
    for s in sides:
        box(.409*s,0,1.458,.078,.704,1.072,S)
    box(0,.283,1.457,.819,.117,.981,F)
    box(0,-.067,1.01,.921,.741,.122,B)
    box(0,-.078,1.505,.531,.144,.391,D)
    box(0,-.145,1.505,.456,.061,.317,W)
    box(0,0,2.034,.901,.726,.093,G)


items = {
    counter: ("Split service counter","assistance",(2.243,1.012,.811),(-4.5,1.967,0,0)),
    forms: ("Low writing desk","forms",(1.142,.762,.683),(-1.5,1.967,0,0)),
    pencils: ("Pencil supply post","writing",(.483,1.117,.479),(1.5,1.967,0,0)),
    map: ("Raised guide map","routes",(1.432,1.883,.437),(4.5,1.967,0,0)),
    leaflets: ("Route leaflet stand","leaflet",(.818,1.566,.506),(-4.5,-1.967,0,0)),
    language: ("Language selection panel","service",(.611,1.653,.432),(-1.5,-1.967,0,0)),
    tray: ("Document return carousel","transfer",(.957,.984,.969),(1.5,-1.967,0,0)),
    privacy: ("Private help alcove","screen",(.869,2.019,.684),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
