"""Water Main Junctions and Bypass Fittings. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("24282d 343b40 455057 666e74 979fa2 cad2cb ededdf fff4d3 16385a 28649b 4ca1d4 90c4e1 622423 a83526 db6246 ffd871".split())
theme = ["utility","tunnel","water"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Water Main Junctions and Bypass Fittings"

def main():
    rod((-2,0,.84),(2,0,.84),.166,20,10)
    for s in sides:
        x=1.358*s
        box(x,0,.077,.489,.557,.154,18)
        box(x,0,.439,.281,.327,.599,19)
        rod((x-.117,0,.84),(x+.117,0,.84),.203,17,10)
        rod((s*1.798,0,.84),(s*1.944,0,.84),.194,25,10)


def flange(x):
    rod((x-.058,0,.84),(x+.058,0,.84),.292,19,10)
    for i in range(8):
        a=i*tau/8
        y,z=.233*cos(a),.84+.233*sin(a)
        rod((x-.082,y,z),(x+.082,y,z),.026,21,6)

def tee():
    main()
    flange(-.433)
    flange(.433)
    rod((0,-.511,.84),(0,.511,.84),.128,20,10)
    for s in sides:
        rod((0,s*.434,.84),(0,s*.52,.84),.196,24,10)


def bypass():
    main()
    for s in sides:
        x=s*.851
        rod((x,0,.84),(x,0,1.549),.096,21,8)
        pot(x,0,1.181,[(0,.139),(.087,.139)],26,8)
    rod((-.922,0,1.535),(.922,0,1.535),.113,20,8)
    box(0,0,1.561,.341,.259,.309,25)
    flange(0)


def cross():
    main()
    for s in sides:
        rod((s*.722,-.397,.84),(-s*.722,.397,.84),.149,20,10)
        rod((s*.58,-.319,.84),(s*.756,-.416,.84),.214,25,10)
        rod((s*.58,.319,.84),(s*.756,.416,.84),.214,25,10)
    pot(0,0,.815,[(0,.193),(.303,.193),(.357,.237)],18,8)


def bellows():
    main()
    for s in sides:
        flange(s*.517)
    for i in range(10):
        x=(i-5)*.091
        rod((x,0,.84),(x+.089,0,.84),.212 if i%2 else .25,18 if i%2 else 20,10)


def double():
    main()
    for s in sides:
        rod((-.604,.311*s,.84),(.604,.311*s,.84),.129,21,8)
        for t in sides:
            rod((.911*t,0,.84),(.537*t,.311*s,.84),.129,20,8)
        rod((-.117,.311*s,.84),(.117,.311*s,.84),.172,26,8)


def gate():
    main()
    box(0,0,.944,.619,.449,.663,25)
    pot(0,0,1.257,[(0,.199),(.102,.199),(.173,.058),(.471,.058)],21,8)
    for i in range(3):
        a=i*tau/3
        rod((0,0,1.677),(.337*cos(a),.337*sin(a),1.677),.047,24,6)
    pot(0,0,1.688,[(0,.083),(.089,.083)],26,8)


def manifold():
    main()
    for i in range(5):
        x=(i-2)*.381
        rod((x,0,.84),(x,-.43,1.212),.073,20,8)
        rod((x,-.361,1.152),(x,-.451,1.231),.112,25,8)


def block():
    main()
    box(0,0,.511,1.172,.936,1.022,18)
    for s in sides:
        flange(s*.714)
        box(s*.39,0,1.04,.162,.713,.094,25)
    box(0,0,1.066,.49,.34,.102,17)

items = {
    tee: ("Twin flanged cross tee","branch fitting",(4,1.124,1.04),(-6,1.36,0,0)),
    bypass: ("Raised bypass loop","diversion",(4,1.712,.578),(-2,1.36,0,0)),
    cross: ("Skew four way branch","junction",(4,1.17,1.129),(2,1.36,0,0)),
    bellows: ("Ribbed coupling","flexible joint",(4,1.124,.578),(6,1.36,0,0)),
    double: ("Parallel branch loop","splitter",(4,1.035,.957),(-6,-1.36,0,0)),
    gate: ("Three spoke gate","valve",(4,1.777,.681),(-2,-1.36,0,0)),
    manifold: ("Five outlet branch","outlet",(4,1.317,1.03),(2,-1.36,0,0)),
    block: ("Anchored thrust block","pipe support",(4,1.123,.936),(6,-1.36,0,0)),
}
route = [(-7.040,0),(7.040,0)]
