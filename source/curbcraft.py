"""Curbcraft. Small street maintenance team in orange and charcoal."""
from math import cos,pi
from source.mesh import box,pot,rod,palette,loft
category="structure"
theme=["modern","urban"]
title="Curbcraft   /   Street maintenance"
palette.extend("1f2638 353f53 59677c 8292a3 b2c3cd dce7e8 ffefcc cc472a f37832 fbc24c 276379 489090".split())
sides=(-1,1)


def wheel(x,y,r,w):
    z=r*cos(pi/16)
    rod((x,y-w,z),(x,y+w,z),r,16,16)
    rod((x,y-w-.008,z),(x,y+w+.008,z),r*.601,19,16)
    rod((x,y-w-.02,z),(x,y+w+.02,z),r*.28,17,8)


def barrow():
    wheel(-.652,0,.205,.062)
    for s in sides:
        rod((-.682,.101*s,.196),(.993,.307*s,.674),.039,19,6)
        rod((.766,.28*s,.61),(1.036,.311*s,.685),.046,16,8)
        box(.371,.205*s,.258,.063,.058,.516,18)
    def lip(a,b,y,z):
        return [(a,-y,z),(b,-y,z),(b,y,z),(a,y,z)]
    loft([lip(-.42,.317,.227,.418),lip(-.74,.494,.38,.794)],24)
    loft([lip(-.695,.457,.351,.791),lip(-.39,.291,.226,.846)],18)
    for i in range(4):
        pot(i*.161-.327,(-1)**i*.122,.828,[(0,.11),(.084,.063)],19,6)


def trolley():
    for s in sides:
        for x in (-.477,.477):
            wheel(x,.361*s,.114,.044)
        box(.655,.305*s,.641,.062,.061,.976,17)
    rod((.655,-.348,1.102),(.655,.348,1.102),.053,16,8)
    box(0,0,.261,1.382,.852,.108,26)
    for x in (-.414,0,.414):
        for s in sides:
            y=.193*s
            box(x,y,.349,.33,.314,.07,16)
            pot(x,y,.38,[(0,.109),(.113,.072),(.812,.068)],24,8)
            for z in (.869,1.028):
                pot(x,y,z,[(0,.075),(.088,.075)],22,8)


def grid():
    box(0,0,.026,1.341,.719,.052,16)
    for s in sides:
        box(0,.317*s,.052,1.336,.087,.064,19)
        box(.638*s,0,.057,.068,.573,.063,19)
    for j in range(12):
        box((j-5.5)*.101,0,.068,.047,.571,.05,18)
    box(0,0,.081,1.204,.052,.038,19)


def roller():
    z=.293*cos(pi/24)
    rod((-.327,-.413,z),(-.327,.413,z),.293,18,24)
    rod((-.327,-.469,z),(-.327,.469,z),.199,17,16)
    box(-.301,0,.697,.634,.718,.187,25)
    box(-.317,0,.895,.432,.559,.231,16)
    box(-.295,0,1.034,.455,.594,.085,24)
    for s in sides:
        box(-.327,.441*s,.513,.153,.082,.477,25)
        box(-.327,.389*s,.699,.153,.126,.122,25)
        rod((-.21,.341*s,.715),(.928,.263*s,1.146),.043,17,8)
    rod((.928,-.338,1.146),(.928,.338,1.146),.059,16,8)
    for j in range(5):
        box(-.47+.081*j,-.282,.897,.036,.018,.151,19)


def barrier():
    for s in sides:
        x=.756*s
        for t in sides:
            rod((x,t*.31,.038),(x,0,1.044),.044,20)
            box(x,t*.309,.031,.171,.137,.062,16)
        pot(x,0,1.021,[(0,.063),(.164,.063)],25,8)
    for z in (.449,.914):
        y=-.368+.30*z
        box(0,y,z,1.945,.083,.202,23)
        for j in range(5):
            box((j-2)*.376,y-.045,z,.203,.018,.199,22)


def vault():
    box(0,0,.169,1.123,.959,.338,18)
    box(0,0,.357,1.192,1.018,.092,20)
    pot(0,0,.401,[(0,.469),(.044,.464)],17,16)
    pot(0,0,.443,[(0,.409),(.035,.398)],18,16)
    for s in sides:
        box(.277*s,0,.48,.069,.216,.012,16)
    for j in range(5):
        box(0,(j-2)*.106,.486,.303,.038,.027,19)


items={
    barrow:("Gravel barrow","road repair",(1.414,.778,.691),(-1.778,-1.267,0,7)),
    trolley:("Bollard trolley","flexible posts",(1.366,1.18,.846),(-2.21,.912,0,0)),
    grid:("Drain grid","cast grate",(1.336,.095,.708),(1.698,-1.411,0,0)),
    roller:("Patch roller","asphalt drum",(.671,1.069,.927),(1.326,.069,0,9)),
    barrier:("Folding barrier","reflective boards",(1.937,1.041,.554),(1.875,1.689,0,-5)),
    vault:("Utility vault","service hatch",(1.189,.461,1.01),(3.222,.351,0,0)),
}
route=[(0,2.177),(0,-2.08)]
