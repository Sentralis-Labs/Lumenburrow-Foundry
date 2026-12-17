"""Burrvale. Chestnuts at the forest margin."""
title="Burrvale   /   Split burrs"
from source.mesh import box,pot,rod,loft,palette
from math import sin,cos,pi
palette.extend("302530 4f3035 714034 9f5538 c2773d d7994a e7be68 f7e1a2 384639 586439 7a833c a7af4d 9b392f 455663 768282".split())
theme=["autumn","rural"]

category="vegetation"
categories={"rake":"structure","burr":"structure","split":"structure"}


def mature():
    pot(0,0,0,[(0,.61),(.461,.422),(1.631,.344)],17,7)
    for i in range(5):
        a=i*pi*.4
        x,y=1.22*cos(a),1.22*sin(a)
        h=1.833+.184*(i*3%5)
        rod((0,0,1.267),(x,y,h+.364),.204,18)
        pot(x,y,h,[(0,.671),(.689,1.361),(1.673,.811)],25+i%3,6)
    pot(0,0,2.723,[(0,.718),(1.148,1.66),(1.799,.914)],26,7)


def sapling():
    pot(0,0,0,[(0,.117),(.994,.061),(1.899,.031)],18,6)
    for i in range(6):
        a=i*2.4
        x,y=.42*cos(a),.42*sin(a)
        z=.656+.201*i
        rod((0,0,z),(x,y,z+.288),.041,19)
        pot(x,y,z+.19,[(0,.231),(.161,.436),(.462,.193)],25+i%3,5)


def spines(x,y,z,r,c,n):
    pot(x,y,z,[(0,.687*r),(.877*r,r),(1.694*r,.581*r)],c,9)
    for j in range(n):
        t=j*2.4
        h=(j+.5)/n
        d=(1-h*h)**.5
        def point(k):
            return (x+k*r*d*cos(t),y+k*r*d*sin(t),z+r*(.729+k*h))
        rod(point(.714),point(1.328),r*.071,c+1)


def burr():
    spines(-.163,0,0,.173,25,26)
    spines(.179,.088,0,.141,26,27)
    spines(.052,-.183,0,.112,24,21)
    rod((-.236,.236,.401),(.113,.085,.214),.026,18,5)
    rod((-.032,.139,.296),(-.136,0,.178),.021,19)
    rod((.098,.056,.214),(.053,-.146,.13),.021,19)


def nut(x,y,z,r):
    pot(x,y,z,[(0,r*.694),(.226*r,.979*r)],22,9)
    pot(x,y,z+.224*r,[(0,.979*r),(.661*r,r),(1.266*r,.47*r),(1.439*r,.074*r)],19,9)


def split():
    pot(0,0,0,[(0,.168),(.08,.261)],25,8)
    for i in range(4):
        a=i*pi/2
        x,y=cos(a),sin(a)
        rod((x*.119,y*.119,.111),(x*.363,y*.363,.226),.109,26,6)
        for j in range(8):
            b=a+(j-4)*.061
            d=.234+(j%3)*.051
            rod((d*cos(b),d*sin(b),.179),(1.33*d*cos(b),1.33*d*sin(b),.136+j%3*.056),.014,27)
    for s in [-1,1]:nut(s*.098,0,.078,.096)

def rake():
    for i in range(12):
        x=(i-5.5)*.066
        box(x,-.156,.021,.022,.218,.042,29)
        rod((x,-.052,.033),(x,.05,.202),.017,30)
    box(0,.048,.201,.812,.096,.078,18)
    rod((0,.043,.208),(0,.421,1.551),.041,20,8)
    rod((-.119,.42,1.541),(.119,.42,1.541),.037,17,6)


def leaves():
    pot(0,0,0,[(0,.482),(.063,.414)],19,7)
    for i in range(14):
        a=i*2.4
        def loop(z):
            return [(d*cos(a)-w*sin(a),d*sin(a)+w*cos(a),z+.086*d)
                    for d,w in [(.078,0),(.221,-.086),(.616,0),(.282,.097)]]
        z=.029+i*.003
        loft([loop(z),loop(z+.021)],19+i%4)


items={
    mature:("Chestnut tree","broad canopy",(.829,2.071,.829),(-3.693,2.136,0,0)),
    sapling:("Spring stem","young chestnut",(.148,1.761,.154),(1.323,2.136,0,0)),
    rake:("Gathering rake","curved teeth",None,(5.176,2.136,0,0)),
    burr:("Green burrs","three husks",None,(-3.416,-1.752,0,0)),
    split:("Open case","paired nuts",None,(0,-1.982,0,0)),
    leaves:("Chestnut litter","long blades",None,(2.951,-1.013,0,0)),
}
route=[(-6,0),(5,0)]
