"""Painted Peacock Palace. Three metre facade modules with feather inlay."""
from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("192340 243c70 32569a 568ac1 0f525e 128483 37b69e 8bdfb5 ad5028 e89232 f7c95a fff1bc 792849 ce4460 f08e75 ebd6a6".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])

from source.collision import box as proxy
title="Painted Peacock Palace"
theme=["painted","peacock","palace"]
category="structure"


def plume(x,y,z,k):
    # Layered oval feathers are set into the face of each bay.
    for i,(r,c) in enumerate([(.248,26),(.21,21),(.158,23),(.109,17)]):
        yy=y-.031*i
        rod((x,yy+.017,z-i*.021*k),(x,yy-.034,z-i*.021*k),r*k,c,8)
    box(x,y-.025,z-.318*k,.043*k,.057,.226*k,26)


def pier(x,d):
    box(x,0,1.442,.432,d,2.884,17)
    for z,h,w,c in [(.213,.426,.54,16),(.457,.086,.521,26),(2.149,.16,.521,25),(2.35,.271,.534,20)]:
        box(x,0,z,w,d+.126,h,c)
    for s in (-1,1):
        box(x+.143*s,-d/2,1.314,.047,.051,1.644,22)
    plume(x,-d/2,1.46,.679)


def gateway():
    for s in (-1,1):
        pier(1.23*s,.607)
    box(0,0,2.606,3,.734,.692,20)
    box(0,0,2.285,2.361,.763,.082,26)
    for i in range(-2,3):
        plume(i*.546,-.367,2.698,.946)
    box(0,0,2.955,3,.817,.09,26)


def gallery():
    for s in (-1,1):
        pier(1.23*s,1.024)
    box(0,0,2.684,3,1.166,.632,18)
    for i in range(11):
        x=(i-5)*.26
        box(x,-.588,2.642,.129,.066,.421,21+i%3)
    for h in (2.419,2.937):
        box(0,0,h,3,1.211,.106,26)


def screen():
    for s in (-1,1):
        pier(1.23*s,.471)
    box(0,0,.459,2.345,.334,.918,20)
    box(0,0,2.633,3,.493,.734,17)
    for s in (-1,1):
        for i in range(6):
            x=-.866+i*.346
            rod((x-.166*s,0,.847),(x+.166*s,0,2.301),.043,26,5)
    for i in range(-1,2):
        plume(.662*i,-.247,2.692,1.091)
    box(0,0,.868,2.211,.436,.135,26)


def wall():
    box(0,0,1.5,3,.378,3,31)
    for z,c in [(.244,17),(2.764,20)]:
        box(0,0,z,3,.475,.446,c)
        box(0,-.237,z,.089,.056,.419,26)
    for i in range(-1,2):
        x=i*.84
        box(x,-.209,1.513,.762,.055,1.894,20+i%2)
        for j in range(3):
            plume(x,-.236,.937+j*.586,.971)


def pool():
    box(0,0,.166,3,1.728,.332,17)
    box(0,0,.337,2.88,1.611,.053,22)
    for s in (-1,1):
        box(1.421*s,0,.378,.158,1.729,.204,26)
        box(0,.789*s,.375,2.72,.148,.202,26)
    paint(0,0,.33,[(0,.367),(.216,.186),(.857,.15),(1.011,.576),(1.119,.602)],[[17,18],[20,21],[26,25],[21,22]],14)
    pot(0,0,1.448,[(0,.527),(.012,.527)],23,14)
    paint(0,0,1.459,[(0,.119),(.207,.18),(.496,.017)],[[25],[26,27]],10)


def pavilion():
    box(0,0,.286,3,2.611,.572,17)
    for s in (-1,1):
        for t in (-1,1):
            pot(1.147*s,.942*t,.553,[(0,.193),(.177,.127),(1.797,.129),(1.934,.193)],31,8)
    box(0,0,2.554,3,2.655,.233,20)
    box(0,0,2.684,3,2.702,.091,26)
    paint(0,0,2.72,[(0,1.218),(.366,1.164),(.719,.974),(.995,.65),(1.121,.212)],[[20,21],[21,22],[20,21],[17,18]],16)
    pot(0,0,3.799,[(0,.211),(.199,.155),(.411,.024)],26,9)
    box(0,.849,1.154,2.237,.215,1.166,18)
    for i in (-1,0,1):
        plume(i*.655,.741,1.28,1.145)


items={
    gateway:("Feather gateway","gold medallions",None,(-3,2.486,0,0)),
    gallery:("Striped gallery","open arcade",None,(0,2.486,0,0)),
    screen:("Lattice screen","window grille",(3,3,.539),(3,2.486,0,0)),
    wall:("Plume wall","feather inlay",(3,3,.488),(-3,-2.61,0,0)),
    pool:("Lotus pool","fountain pond",None,(0,-2.61,0,0)),
    pavilion:("Domed pavilion","gazebo canopy",None,(3,-2.61,0,0)),
}
proxies={
    "gateway":[proxy(s*1.23,1.5,0,.54,3,.74) for s in (-1,1)]+[proxy(0,2.622,0,1.92,.756,.764)],
    "gallery":[proxy(s*1.23,1.5,0,.54,3,1.154) for s in (-1,1)]+[proxy(0,2.684,0,1.92,.632,1.211)],
    "pool":[proxy(0,.24,0,3,.48,1.73),proxy(0,1.153,0,1.054,1.346,1.054)],
    "pavilion":[proxy(0,.286,0,3,.572,2.611),proxy(0,2.587,0,3,.3,2.702),proxy(0,3.251,0,1.936,1.028,1.936),proxy(0,1.154,-.849,2.237,1.166,.215)]+[proxy(1.147*s,1.509,.942*t,.306,1.874,.306) for s in (-1,1) for t in (-1,1)],
}
route=[(-6.28,0),(6.32,0)]
