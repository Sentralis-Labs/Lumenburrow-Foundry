from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("151932 283254 40527a 667fa3 a4bdd4 e9f9ef 246475 35a7ac 7dddd3 24565e 449673 a4cb65 eec564 fd8338 cb4547 fff3bc".split())
theme=["stylized","fjord","atlantic"]


title="Stylized Fjord Sea Stacks"
category="structure"


def basalt(x,y,h,r,c,cap=26):
    pot(x,y,0,[(0,r),(.29,r),(.41,r*.946),(h-.104,r*.975),(h-.093,r*.961)],c,6)
    pot(x,y,h-.097,[(0,r*.973),(.068,r*.966),(.097,r*.871)],cap,6)


def arch():
    for s in (-1,1):
        basalt(s*2.162,0,3.637,.995,17,19)
        basalt(s*2.716,-.47,2.177,.623,18)
        basalt(s*2.274,.581,4.064,.652,18,27)
        basalt(s*2.176,-.773,1.263,.487,19)
    for i in range(7):
        x=(i-3)*.547
        h=3.847+.211*sin(i*1.5)
        pot(x,0,3.029,[(0,.421),(.338,.592),(h-3.029,.589)],17+i%3,6)
        pot(x,0,h-.004,[(0,.588),(.092,.552)],26+i%2,6)


def landing():
    for i in range(5):
        h=.551+.183*i
        for j in (-1,0,1):
            x=(i-2)*.697
            basalt(x,j*.623,h,.424,17+(i+j)%3,19 if j==0 else 26)
        box(x,0,h-.074,.697,.728,.158,19)


def pipe():
    for i in range(7):
        a=i*pi/3
        h=5.133 if i==6 else 1.451+.388*i
        r=.794 if i==6 else .555
        d=0 if i==6 else .919
        basalt(d*cos(a),d*sin(a),h,r,17+i%3,20 if i>3 else 26)


def spur():
    for i in range(5):
        a=i*.58
        basalt(-1.62+.792*i,.578*sin(a),1.148+2.773*sin(1.19*a),.659,17+i%2,27)
    for i in range(3):basalt(-.803+.824*i,-.401,.861+.327*i,.611,19)


def nest():
    basalt(0,0,1.582,1.52,18,26)
    for j in range(9):
        a=2*pi*j/9
        basalt(1.185*cos(a),1.185*sin(a),1.891+.557*sin(a),.53,17+j%3,27 if j%2 else 19)
    for i in range(5):
        a=2*pi*i/5
        pot(.524*cos(a),.524*sin(a),1.547,[(0,.132),(.232,.074)],21,5)


def skerry():
    basalt(0,0,.83,1.277,17,19)
    for i in range(6):
        a=pi*i/3
        basalt(1.181*cos(a),1.181*sin(a),.584+.055*i,.588,18,22+i%3)
    for i in range(9):
        a=i*pi*2/9
        rod((.451*cos(a),.451*sin(a),.798),(.623*cos(a),.623*sin(a),1.231+.077*(i%3)),.099,26+i%2,5)


items={
    arch:("Tide window","arch",None,(-6.671,3.462,0,0)),
    landing:("Moss landing steps","stairs",None,(0,3.462,0,0)),
    pipe:("Split organ spire","pillar",(1.887,5.081,1.845),(6.671,3.462,0,0)),
    spur:("Broken headland","ridge",None,(-6.671,-3.462,0,0)),
    nest:("Gull rookery crown","ledge",(2.653,1.584,2.689),(0,-3.462,0,0)),
    skerry:("Sea grass skerry","reef",(2.667,.827,2.409),(6.671,-3.462,0,0)),
}
proxies={
    "arch":[proxy(s*2.235,1.516,0,1.711,3.032,1.596) for s in (-1,1)]+[proxy(0,3.422,0,4.869,.786,1.012)],
    "landing":[proxy((i-2)*.697,(.556+.183*i)/2,0,.697,.556+.183*i,1.799) for i in range(5)],
    "spur":[proxy(-1.62+.792*i,.574+1.386*sin(1.19*i*.58),-.578*sin(i*.58),.792,1.148+2.772*sin(1.19*i*.58),1.191) for i in range(5)],
}
route=[(-10.162,0),(10.163,0)]
