"""Rotturn. Community compost station."""
title="Rotturn   /   Compost"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("442f36 815139 bc7451 e69b68 f1c575 ffe1a1 1f544c 49894f 93bd48 cad955 2c8089 72d4c9".split())
category="structure"
theme=["modern","urban"]


def frame(h,w):
    for s in [-1,1]:
        box(w*s,0,.063,.146,1.324,.126,22)
        for t in [-1,1]:
            rod((w*s,t*.548,.083),(w*s,0,h),.071,26)
    rod((-(w+.122),0,h),(w+.122,0,h),.083,6,10)
    rod((w+.087,0,h),(w+.087,-.277,h+.207),.045,16,6)
    rod((w+.079,-.277,h+.207),(w+.342,-.277,h+.207),.052,20,7)


def drum():
    frame(.893,.961)
    rod((-.876,0,.893),(.876,0,.893),.633,22,10)
    for x in [-.802,-.039,.724]:
        rod((x,0,.893),(x+.078,0,.893),.663,23,10)
    for x in [-.393,.393]:
        box(x,-.601,.894,.606,.105,.349,26)
        box(x,-.663,.912,.212,.056,.054,24)
        for j in range(5):
            y=x+(j-2)*.1
            box(y,-.671,.797,.063,.031,.024,16)


def worms():
    for i in range(5):
        z=.186*i
        box(0,0,z+.083,.816,.63,.166,22 if i%2 else 26)
        box(0,0,z+.171,.874,.673,.047,27)
        box(0,-.339,z+.089,.22,.079,.063,16)
    box(0,0,.971,.91,.698,.103,22)
    box(0,0,1.041,.218,.064,.079,24)
    rod((.269,-.272,.105),(.269,-.493,.105),.037,6,6)
    box(.269,-.427,.157,.121,.054,.044,10)


def sieve():
    frame(1.049,1.107)
    for x in [-.96,-.483,0,.483,.96]:
        for j in range(12):
            def pt(i):
                return (x,.539*cos(i*pi/6),1.049+.539*sin(i*pi/6))
            rod(pt(j),pt(j+1),.047,18)
            if abs(x)>.9 and j%3==0:
                rod(pt(j),(x,0,1.049),.043,17)
    for j in range(18):
        y,z=.539*cos(j*pi/9),1.049+.539*sin(j*pi/9)
        rod((-.981,y,z),(.981,y,z),.029,7)


def fork():
    for i in range(5):
        x=(i-2)*.129
        box(x,0,.209,.043,.056,.418,6)
    box(0,0,.427,.592,.107,.087,16)
    for s in [-1,1]:
        x=s*.223
        rod((x,0,.438),(x,.187,1.457),.047,18,7)
        rod((x,.182,1.436),(x,-.147,1.63),.061,22,7)

def caddy():
    pot(0,0,0,[(0,.209),(.422,.266),(.44,.268)],27,10)
    pot(0,0,.426,[(0,.284),(.074,.279),(.117,.152)],22,10)
    for j in range(10):
        def handle(i):
            return (.287*cos(i*pi/10),0,.314+.474*sin(i*pi/10))
        rod(handle(j),handle(j+1),.022,6,6)
    rod((-.308,0,.318),(-.226,0,.318),.044,22,8)
    rod((.226,0,.318),(.308,0,.318),.044,22,8)
    pot(0,0,.539,[(0,.053),(.044,.059)],24,9)


def cage():
    for s in [-1,1]:
        for t in [-1,1]:
            box(.662*s,.562*t,.611,.082,.083,1.222,17)
        for i in range(7):
            h=.079+i*.173
            box(0,.583*s,h,1.377,.039,.046,6)
            box(.683*s,0,h,.039,1.176,.046,6)
    box(0,0,.426,1.28,1.091,.852,17)
    for j in range(24):
        x,y=(j%6-2.5)*.209,(j//6-1.5)*.251
        h=.867+.036*cos(j)
        a=2.399*j
        loft([[(x+.163*u*cos(a)-.113*v*sin(a),y+.163*u*sin(a)+.113*v*cos(a),z+.062*u) for u,v in [(-1,0),(-.16,-1),(.74,-.42),(1,0),(.74,.42),(-.16,1)]] for z in [h-.043,h+.021]],18+j%3)
        rod((x-.111*cos(a),y-.111*sin(a),h-.013),(x+.128*cos(a),y+.128*sin(a),h+.073),.014,21)


items={
    drum:("Dual tumbler","compost bin",(2.122,1.493,1.209),(-1.949,1.261,0,0)),
    worms:("Worm trays","stacked compost",(.872,1.023,.683),(-1.179,-.751,0,0)),
    sieve:("Rotary sieve","soil screen",(2.287,1.492,1.171),(1.958,1.41,0,0)),
    fork:("Broad fork","aeration tool",None,(-3.061,-.794,0,0)),
    caddy:("Scrap pail","counter caddy",None,(-2.178,-.774,0,0)),
    cage:("Leaf cage","leaf mould",(1.372,1.201,1.168),(1.921,-.871,0,0)),
}
route=[(0,2.537),(0,-1.848)]
