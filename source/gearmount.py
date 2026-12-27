"""Realism Equipment Mounting Rails. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("20292f 3c4b51 647681 95a3a5 bdc8c6 e4e1d6 305365 426e81 914c34 c07b46 d8aa55 973830 418679 555c42 778154 48413b".split())
theme = ["realism","gear","outfitting"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Realism Equipment Mounting Rails"


def stud(x,y,z):
    rod((x,y+.008,z),(x,y-.013,z),.013,19,6)


def back():
    box(0,.109,1.05,1.2,.083,2.1,17)
    box(0,.048,1.081,1.176,.042,1.999,20)
    box(0,.021,.043,1.199,.071,.086,16)
    for x in (-.546,.546):
        box(x,.015,1.058,.049,.037,1.953,18)
        for z in (.139,1.033,1.988):
            stud(x,-.004,z)


def beam(z):
    box(0,-.019,z,1.181,.084,.106,17)
    box(0,-.066,z,1.178,.023,.055,18)
    for x in (-.523,.523):
        stud(x,-.075,z)


def prong(x,z,d):
    box(x,-.092,z,.079,.038,.101,22)
    rod((x,-.099,z),(x,-d,z),.022,19,8)
    rod((x,-d,z-.014),(x,-d-.028,z+.054),.024,25,7)


def twin():
    back()
    for z in (.832,1.683):
        beam(z)
        for x in (-.396,-.16,.16,.396):
            prong(x,z,.317)


def sling():
    back()
    beam(1.841)
    for x in (-.32,0,.32):
        box(x,-.101,1.79,.102,.066,.146,22)
        for j in sides:
            rod((x+j*.035,-.125,1.774),(x+j*.091,-.237,.654),.024,29,6)
        rod((x-.101,-.237,.661),(x+.101,-.237,.661),.028,30,6)
        box(x,-.157,1.695,.113,.021,.069,19)


def basket():
    back()
    for z in (.384,1.031,1.68):
        beam(z)
        box(0,-.204,z-.042,1.045,.38,.059,29)
        box(0,-.397,z+.029,1.059,.031,.139,30)
        for x in (-.503,.503):
            box(x,-.219,z+.029,.031,.342,.144,29)
            stud(x,-.412,z+.055)
        box(-.314,-.422,z+.037,.232,.019,.068,21)


def riser():
    back()
    for x in (-.304,.304):
        box(x,-.012,1.123,.103,.098,1.817,18)
        for i in range(12):
            box(x,-.067,.31+.146*i,.037,.014,.075,16)
        for z in (.549,1.181,1.871):
            box(x,-.104,z,.124,.093,.151,23)
            box(x,-.221,z,.059,.224,.053,19)
            box(x,-.346,z+.036,.074,.044,.119,25)


def cleat():
    box(0,0,.081,.572,.048,.162,17)
    for x in (-.241,.241):
        stud(x,-.024,.084)
    box(0,-.091,.075,.107,.159,.092,18)
    rod((-.214,-.164,.11),(.214,-.164,.11),.044,19,8)
    for x in (-.187,.187):
        rod((x,-.164,.11),(x*1.2,-.164,.171),.038,25,8)


def saddle():
    box(0,0,.153,.37,.037,.306,18)
    for x in (-.129,.129):
        stud(x,-.023,.244)
        rod((x,-.016,.052),(x,-.388,.209),.022,17,7)
    box(0,-.218,.217,.293,.423,.044,19)
    for x in (-.106,.106):
        rod((x,-.036,.244),(x,-.428,.244),.039,31,9)


def clip():
    box(0,0,.078,.987,.079,.156,22)
    for i in range(6):
        x = (i-2.5)*.155
        for j in sides:
            rod((x+j*.052,-.03,.076),(x+j*.039,-.129,.076),.024,19,7)
            pot(x+j*.04,-.129,.033,[(0,.031),(.102,.031)],16,9)


def spool():
    box(0,0,.174,.317,.062,.348,17)
    for x in (-.128,.128):
        for z in (.044,.299):
            stud(x,-.033,z)
    rod((0,-.026,.174),(0,-.36,.174),.067,20,12)
    for y in (-.081,-.315):
        rod((0,y,.174),(0,y-.039,.174),.143,22,14)
    rod((0,-.354,.174),(0,-.385,.174),.044,25,8)


items = {
    twin: ("Double peg beam","hooks",(1.2,2.1,.59),(-1.8,1.28,0,0)),
    sling: ("Webbing sling rail","strap",(1.2,2.1,.49),(-0.6,1.28,0,0)),
    basket: ("Three basket rails","shelf",(1.2,2.1,.73),(0.6,1.28,0,0)),
    riser: ("Slotted twin uprights","bracket",(1.2,2.1,.61),(1.8,1.28,0,0)),
    cleat: ("Tie off cleat","cord",(.56,.18,.29),(-1.8,-1.28,0,0)),
    saddle: ("Padded support saddle","rest",(.35,.3,.65),(-0.6,-1.28,0,0)),
    clip: ("Spring grip strip","clamp",(.97,.16,.27),(0.6,-1.28,0,0)),
    spool: ("Service cable spindle","reel",(.32,.35,.58),(1.8,-1.28,0,0)),
}
route = [(-2.112,0),(2.112,0)]
