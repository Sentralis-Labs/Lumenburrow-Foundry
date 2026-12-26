"""Retro Roadside Motel. Four metre fronts with an open passage and pole sign."""
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("21213a 36334c 585774 8495a8 25516a 207b82 5dc3b0 a2e5cb 96284b e54255 ff765d ffaa89 ffc649 ffe79f fff1d8 fffff5".split())
theme=["retro","roadside","motel"]

title="Retro Roadside Motel"
category="structure"


def fascia():
    box(0,0,2.736,4,.36,.952,30)
    box(0,-.381,3.161,4,1.193,.186,25)
    for z in (3.106,3.192):
        box(0,-.989,z,4,.039,.035,29)
    box(0,-.33,3.021,4,1.045,.113,21)


def panel(x,w):
    box(x,0,1.13,w,.36,2.26,30)
    box(x,-.196,.296,w,.069,.592,22)
    box(x,-.213,.626,w,.091,.071,21)


def passage():
    fascia()
    for s in (-1,1):
        panel(s*1.39,1.22)
        box(s*.813,-.191,1.153,.087,.164,2.306,26)
        box(s*1.421,-.24,1.763,.271,.243,.622,20)
        box(s*1.421,-.349,1.763,.218,.131,.486,29)
    box(0,-.19,2.318,1.713,.168,.116,26)


def glazing(x,w,z,h):
    box(x,-.219,z,w,.126,h,20)
    box(x,-.292,z,w-.128,.032,h-.14,21)
    for s in (-1,1):
        box(x+s*w*.369,-.321,z,w*.153,.059,h-.131,23)
        box(x+s*w*.286,-.363,z,.047,.054,h-.123,30)
    box(x,-.341,z,.054,.083,h,30)
    box(x,-.281,z-h/2,w+.172,.361,.089,26)


def room():
    fascia()
    panel(0,4)
    glazing(.653,2.068,1.514,1.27)
    box(-1.152,-.232,1.103,1.076,.162,2.206,20)
    box(-1.152,-.33,1.064,.956,.062,2.128,22)
    for j in range(4):
        box(-1.152,-.366,1.941-.117*j,.774,.02,.044,23)
    box(-1.502,-.398,1.016,.117,.132,.14,28)
    box(-1.152,-.245,2.522,.729,.167,.372,24)
    for j in range(3):
        box(-1.329+j*.177,-.343,2.522,.074,.042,.203,29)


def office():
    fascia()
    panel(0,4)
    glazing(0,3.378,1.594,1.34)
    box(0,-.501,.923,3.697,.79,.126,25)
    for s in (-1,1):
        box(s*1.416,-.431,.687,.139,.512,.385,20)
    for i in range(7):
        box((i-3)*.396,-.305,2.654,.393,.336,.436,26 if i%2 else 23)


def breezeway():
    fascia()
    for s in (-1,1):
        panel(s*1.854,.292)
    for i in range(6):
        x=(i-2.5)*.568
        box(x,0,1.13,.107,.284,2.26,21)
        for j in range(4):
            z=.283+j*.565
            box(x,0,z,.574,.183,.083,22)
            box(x,-.15,z,.156,.153,.155,26)
    for i in range(5):
        box(0,0,.042+i*.544,3.52,.272,.084,30)


def carport():
    fascia()
    for s in (-1,1):
        box(s*1.823,0,1.13,.354,.354,2.26,21)
        box(s*1.823,0,.374,.354,.441,.748,26)
    for s in (-1,1):
        rod((0,-.241,2.654),(s*.395,-.241,2.393),.077,25,8)


def vacancy():
    pot(0,0,0,[(0,.57),(.19,.57),(.34,.426)],20,10)
    box(0,0,2.021,.318,.32,3.538,22)
    box(0,0,3.207,2.116,.428,1.176,25)
    box(0,0,2.212,1.657,.412,.514,16)
    for s in (-1,1):
        y=s*.228
        box(0,y,3.207,1.968,.047,1.045,24)
        for t in (-1,1):
            x=t*.69
            box(x,s*.274,3.207,.122,.061,.767,29)
            rod((x,s*.274,3.521),(0,s*.274,3.038),.074,29,8)
            rod((t*.413,y,2.343),(0,y,2.072),.053,27,8)
    for i in range(5):
        box(.784+i*.095,0,3.824+i*.072,.112,.182,.511,28)


items={
    room:("Guest room facade","door window",(4,3.254,.68),(-4,2.19,0,0)),
    passage:("Open lobby portal","walk entry",None,(0,2.19,0,0)),
    office:("Reception window","checkin counter",(4,3.254,1.062),(4,2.19,0,0)),
    breezeway:("Breeze block screen","pierced wall",(4,3.254,.36),(-4,-2.19,0,0)),
    carport:("Drive through canopy","parking gate",None,(0,-2.19,0,0)),
    vacancy:("Neon vacancy pylon","sign motel",None,(4,-2.19,0,0)),
}
proxies={
    "passage":[proxy(s*1.38,1.13,0,1.24,2.26,.47) for s in (-1,1)]+[proxy(0,2.757,.37,4,.994,1.2)],
    "carport":[proxy(s*1.823,1.13,0,.354,2.26,.441) for s in (-1,1)]+[proxy(0,2.757,.37,4,.994,1.2)],
    "vacancy":[proxy(0,.17,0,1.12,.34,1.12),proxy(0,1.147,0,.32,1.614,.32),proxy(0,2.874,0,2.116,1.84,.463)],
}
route=[(-6.52,0),(6.52,0)]
