from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 945e2d c69542 eaca8f f7e9c9".split())
category="structure"
theme=["gothic","court","tribunal"]


title="Gothic Judicial Benches and Witness Stands"


def lancet(x,y,z,r,h):
    box(x,y,z+.318*h,r*1.882,.069,.665*h,26)
    for s in (-1,1):
        box(x+s*r,y,z+.289*h,.064,.086,.637*h,29)
        rod((x+s*r,y,z+.598*h),(x+s*r*.71,y,z+.819*h),.054,29)
        rod((x+s*r*.73,y,z+.801*h),(x,y,z+h),.054,29)
    rod((x,y-.061,z+.392*h),(x,y+.032,z+.392*h),.376*r,30)


def desk():
    box(0,0,.081,2.426,1.012,.162,17)
    box(0,0,.609,2.291,.791,1.022,18)
    box(0,0,1.118,2.466,1.059,.163,19)
    box(0,-.547,1.096,2.468,.053,.067,29)


def judge():
    desk()
    for x in (-.811,0,.811):
        lancet(x,-.422,.196,.292,.811)
    for x in (-.964,.964):
        pot(x,0,1.183,[(0,.161),(.124,.113),(.419,.031)],29,6)
    box(0,.026,1.219,.792,.629,.094,26)


def clerk():
    desk()
    for i in range(5):
        x=(i-2)*.446
        box(x,.342,1.412,.417,.253,.459,16)
        box(x,.188,1.264,.381,.274,.078,29)
        box(x,-.421,.59,.184,.065,.752,24)
    box(0,.356,1.674,2.392,.366,.122,19)


def wing():
    desk()
    for x in (-1.063,1.063):
        box(x,.36,.835,.393,1.053,1.527,17)
        pot(x,.349,1.541,[(0,.223),(.211,.157),(.488,.036)],29,6)
        box(x,0,.811,.418,.789,.087,30)
    lancet(0,-.413,.203,.57,.86)


def counsel():
    desk()
    for x in (-.571,.571):
        loft([[(x+a*.472,y,1.188+.316*y+z) for a,y in ((-1,-.294),(1,-.294),(1,.313),(-1,.313))]
              for z in (0,.132)],25)
        box(x,-.322,1.237,.971,.121,.176,29)
        for u in (-.323,0,.323):
            box(x+u,-.418,.611,.087,.098,.891,20)


def stand():
    pot(0,0,0,[(0,.766),(.207,.691),(.29,.456),(.943,.451),(1.048,.697)],18,8)
    pot(0,0,1.031,[(0,.709),(.132,.701)],29,8)
    lancet(0,-.432,.288,.24,.689)


def boxstand():
    box(0,0,.123,1.792,1.591,.246,17)
    for x in (-.794,.794):
        box(x,0,.696,.163,1.491,.936,18)
        box(x,0,1.183,.19,1.544,.121,29)
    box(0,-.714,.706,1.626,.142,.973,19)
    for x in (-.434,.434):
        lancet(x,-.799,.284,.276,.875)


def screen():
    boxstand()
    for i in range(8):
        x=(i-3.5)*.236
        box(x,-.713,1.639,.121,.118,.967,24)
    box(0,-.723,2.171,1.896,.188,.189,29)
    for s in (-1,1):
        rod((s*.941,-.717,2.217),(0,-.717,2.69),.114,19)


def lectern():
    box(0,0,.098,1.244,.93,.196,18)
    for x in (-.399,.399):
        pot(x,0,.154,[(0,.182),(.289,.117),(.861,.12),(1.037,.181)],20,6)
    box(0,0,1.138,1.44,.902,.134,29)
    box(0,.113,1.212,1.21,.603,.073,26)
    box(0,0,.596,.686,.163,.791,18)
    lancet(0,-.089,.238,.219,.769)


items={
    judge:("High judicial bench","three panels",(2.346,1.243,.987),(-4.5,1.8,0,0)),
    wing:("Tribunal return bench","finials",(2.428,1.422,1.221),(-1.5,1.8,0,0)),
    clerk:("Docket bench","slots",(2.362,1.487,1.026),(1.5,1.8,0,0)),
    counsel:("Paired counsel bench","sloping pads",(2.349,1.287,.973),(4.5,1.8,0,0)),
    boxstand:("Open witness box","rail",(1.71,1.167,1.524),(-4.5,-1.8,0,0)),
    screen:("Screened testimony box","privacy",(1.756,2.151,1.421),(-1.5,-1.8,0,0)),
    stand:("Octagonal witness podium","plinth",(1.121,1.116,1.124),(1.5,-1.8,0,0)),
    lectern:("Declaration lectern","columns",(1.231,1.212,.883),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
