from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["repairs","craft","scenery"]
category = "structure"


title = "Motor Rewinding and Service Fixtures"


def bed(w,d):
    box(0,0,.063,w,d,.126,23)
    for y in (-d*.387,d*.387):
        box(0,y,.138,w*.936,.077,.064,7)


def rotor(x,y,z,w,r,c):
    rod((x-w/2,y,z),(x+w/2,y,z),r,c,12)


def spool(x,y,z):
    rotor(x,y,z,.346,.169,18)
    for s in (-1,1):
        rotor(x+s*.171,y,z,.053,.221,17)
    for i in range(6):
        rotor(x+(i-2.5)*.047,y,z,.034,.181,3)


def winder():
    bed(1.178,.741)
    for s in (-1,1):
        box(.389*s,0,.339,.127,.282,.544,24)
    rotor(0,0,.532,1.068,.053,7)
    spool(0,0,.532)
    box(.527,0,.413,.049,.069,.294,6)
    rotor(.636,0,.287,.253,.044,28)


def payout():
    bed(1.727,.636)
    for x in (-.766,.766):
        box(x,0,.319,.087,.189,.579,19)
    rotor(0,0,.442,1.653,.046,6)
    for x in (-.483,0,.483):
        spool(x,0,.442)
        rod((x,-.131,.521),(x,-.309,.806),.014,3,6)
    for x in (-.766,.766):
        box(x,-.287,.431,.067,.073,.786,7)
    rotor(0,-.286,.794,1.634,.031,7)


def strip():
    bed(.921,.66)
    box(0,.184,.347,.608,.153,.518,24)
    for x in (-.173,.173):
        rod((x,-.196,.469),(x,.228,.469),.148,6,12)
        rod((x,-.23,.469),(x,-.141,.469),.057,29,8)
    box(0,-.193,.224,.473,.136,.244,7)
    rod((.243,.188,.579),(.468,.188,.991),.054,28,8)


def cradle():
    bed(1.174,.716)
    for x in (-.439,.439):
        box(x,0,.273,.113,.432,.341,23)
    rotor(0,0,.442,1.093,.076,7)
    rotor(0,0,.442,.471,.251,6)
    for i in range(5):
        rotor(0-.18+i*.09,0,.442,.046,.262,7)
    rotor(-.307,0,.442,.156,.154,3)


def stator():
    bed(.867,.818)
    pot(0,0,.121,[(0,.329),(.433,.329)],24,12)
    pot(0,0,.531,[(0,.245),(.036,.245)],5,12)
    from math import sin,cos,tau
    for i in range(12):
        t=i*tau/12
        pot(.276*cos(t),.276*sin(t),.501,[(0,.052),(.134,.061),(.168,.038)],3,8)


def oven():
    bed(1.153,.911)
    box(0,0,.569,1.019,.754,.929,23)
    box(-.117,-.38,.619,.651,.064,.627,7)
    box(-.117,-.419,.619,.528,.037,.456,16)
    for z in (.545,.827):
        rod((.342,-.436,z),(.342,-.349,z),.091,22,10)
    for x in (-.329,.329):
        pot(x,0,1.014,[(0,.086),(.167,.086)],6,8)


def fan():
    bed(.966,.837)
    for x in (-.31,.31):
        box(x,.047,.386,.117,.176,.593,24)
    rotor(0,0,.587,.791,.071,7)
    rotor(0,0,.587,.146,.18,28)
    from math import sin,cos,tau
    for i in range(7):
        t=i*tau/7
        rod((0,.104*cos(t),.587+.104*sin(t)),(.013,.376*cos(t+.33),.587+.376*sin(t+.33)),.078,6)


def test():
    bed(1.487,.781)
    box(-.391,0,.458,.531,.564,.727,24)
    rod((-.391,-.331,.583),(-.391,-.257,.583),.181,22,12)
    rod((-.391,-.336,.583),(-.32,-.336,.68),.017,28)
    for x in (.037,.519):
        box(x,0,.273,.15,.243,.341,7)
    rotor(.281,0,.436,.653,.081,6)
    rotor(.281,0,.436,.207,.216,24)


items = {
    winder: ("Hand winding jig","crank",(1.19,0.73,0.74),(-4.5,2.89,0,0)),
    payout: ("Multi spool payout","wire",(1.72,0.82,0.63),(-1.5,2.89,0,0)),
    strip: ("Wire stripping rollers","cutter",(0.91,0.81,0.65),(1.5,2.89,0,0)),
    cradle: ("Armature cradle","rotor",(1.17,0.69,0.7),(4.5,2.89,0,0)),
    stator: ("Copper winding former","coil",(0.86,0.66,0.81),(-4.5,-2.89,0,0)),
    oven: ("Winding drying cabinet","oven",(1.14,1.11,0.89),(-1.5,-2.89,0,0)),
    fan: ("Fan balance stand","blade",(0.95,0.98,0.83),(1.5,-2.89,0,0)),
    test: ("Motor test fixture","meter",(1.48,0.81,0.77),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
