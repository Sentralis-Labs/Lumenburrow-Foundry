"""Wispbank. Streamside thickets."""
from math import cos,sin,tau
from source.mesh import loft,rod,pot,palette
palette.extend("40303b 62453d 865944 214849 336454 608241 87ae55 bad271 62afb0 896899 e69c30 f9d87b".split())
theme=["river","forest"]
category="vegetation"
title="Wispbank   /   Streamside foliage"


def weeping():
    loft([[(x+w*cos(j*tau/6),w*sin(j*tau/6),z) for j in range(6)]
          for x,w,z in [(0,.473,0),(-.262,.294,.959),(.078,.194,2.652),(-.139,.153,3.363)]],17)
    for i in range(5):
        a=tau*i/5
        x,y=cos(a),sin(a)
        rod((0,0,2.31),(x*1.298,y*1.298,3.587),.13,18)
        loft([[(x*d+w*cos(j*tau/5),y*d+w*sin(j*tau/5),z) for j in range(5)]
              for w,d,z in [(.111,1.981,.616+(i%3)*.411),(.598,1.787,2.413),
                            (1.193,1.148,3.668),(.497,.634,4.353+i%2*.274)]],20+i%3)


def coppice():
    pot(0,0,0,[(0,.558),(.418,.419),(.634,.284)],17,7)
    for i in range(6):
        x,y=cos(i*tau/6),sin(i*tau/6)
        h=1.37+.427*(i%3)
        rod((x*.214,y*.214,.31),(x*.754,y*.754,h),.072,18)
        pot(x*.717,y*.717,h-.36,[(0,.161),(.513,.43),(.901,.183)],21+i%2,5)
    pot(0,0,.611,[(0,.273),(.043,.273)],18,7)


def alder():
    pot(0,0,0,[(0,.137),(.489,.084),(2.571,.049)],16,6)
    for i in range(4):
        x,y=.583*cos(i*tau/4),.583*sin(i*tau/4)
        z=.838+.294*i
        rod((0,0,z),(x,y,z+.561),.036,17)
        pot(x,y,z+.26,[(0,.286),(.337,.461),(.692,.223)],19+i%3,6)
    pot(0,0,2.091,[(0,.241),(.572,.496),(1.128,.091)],21,6)


def leaf(x,y,z,a,d,r,h,c):
    loft([[(x+t*cos(a)+w*cos(tau*j/3),y+t*sin(a)+w*sin(tau*j/3),k) for j in range(3)]
          for w,t,k in [(r*.21,0,z),(r,d*.51,z+h*.568),(.005,d,z+h)]],c)


def watermint():
    for j in range(2):
        x,y=(-1)**j*.092,j*.146
        h=.361+.158*j
        pot(x,y,0,[(0,.028),(h,.014)],19,5)
        for i in range(6):
            leaf(x,y,.047+i*h*.136,i*2.437,.174,.054,.084,20+i%3)
        pot(x,y,h-.032,[(0,.036),(.051,.072),(.137,.021)],25,5)


def burr():
    for i in range(7):
        a=i*tau/7
        leaf(.096*cos(a),.096*sin(a),0,a,.361,.047,.58+.178*(i%3),21+i%2)
    for j in range(2):
        x=(-1)**j*.123
        h=1.028+.172*j
        pot(x,0,0,[(0,.026),(h,.013)],20,5)
        for k in range(3):
            pot(x+.032*(-1)**k,0,h-.279+.12*k,[(0,.031),(.054,.072),(.131,.041)],18+k,4)


def marsh():
    for j in range(7):
        leaf(0,0,0,tau*j/7,.283,.117,.088+(j%2)*.051,20+j%2)
    for i in range(3):
        x,y=.158*cos(i*tau/3),.158*sin(i*tau/3)
        h=.226+.074*i
        rod((0,0,.03),(x,y,h),.011,19)
        pot(x,y,h-.017,[(0,.044),(.039,.101),(.064,.123)],26,7)
        pot(x,y,h+.043,[(0,.034),(.044,.041)],27,5)


items={
    weeping:("Weeping willow","tree canopy",(.569,2.931,.584),(-2.922,2.351,0,16)),
    coppice:("Coppiced willow","stump shoots",(.822,.769,.843),(1.983,2.131,0,0)),
    alder:("Alder sapling","stream tree",(.212,2.211,.213),(2.127,-.494,0,23)),
    watermint:("Water mint","lilac blooms",None,(-.816,-1.922,0,-19)),
    burr:("Bur reed","spiny sedge",None,(-2.143,-1.213,0,11)),
    marsh:("Marsh marigold","gold flowers",None,(.867,-1.936,0,8)),
}
route=[(0,2.971),(0,-3.292)]
