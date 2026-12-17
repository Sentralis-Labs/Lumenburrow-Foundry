"""Brinefold. Salterns and brine equipment."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Brinefold   /   Coastal saltworks"
palette.extend("432f30 714837 986141 b88153 d7a46a f9d99a fff3d0 f5ffff a9d4ce 65baba 398c94 25546a".split())


def pond():
    box(0,0,.077,2,2,.154,19)
    for s in (-1,1):
        box(s*.948,0,.17,.104,2,.142,20)
        for t in (-1,1):
            box(s*.524,t*.948,.17,.744,.104,.142,20)
        box(0,s*.948,.144,.304,.104,.073,26)
    box(0,0,.166,1.792,1.792,.029,26)
    for i in range(5):
        box(.56*sin(i*4),.333*(i-2),.182,.312+.133*cos(i),.024,.004,24)


def sluice():
    for s in [-1,1]:
        box(.311*s,0,.532,.138,.181,1.064,17)
        box(0,.086*s,.422,.656,.059,.082,18)
    box(0,0,.986,.921,.204,.13,19)
    for i in range(4):
        box(0,0,.351+.122*i,.54,.088,.115,20)
    box(0,-.036,.834,.085,.066,.658,17)
    rod((0,-.252,.984),(0,.156,.984),.064,27,8)
    for j in range(8):
        a=j*pi/4
        rod((0,-.206,.984),(.251*cos(a),-.206,.984+.251*sin(a)),.031,22,6)
        rod((.225*cos(a),-.206,.984+.225*sin(a)),(.225*cos(a+.785),-.206,.984+.225*sin(a+.785)),.032,18,6)


def rake():
    box(0,0,.134,1.223,.098,.102,18)
    for j in range(-7,8):
        box(.078*j,0,.063,.036,.066,.126,21)
    rod((0,0,.144),(0,.68,1.923),.043,20,8)
    for s in (-1,1):
        rod((s*.418,0,.159),(0,.139,.501),.026,18,6)
    rod((-.196,.68,1.923),(.196,.68,1.923),.061,17,8)


def heap():
    pot(0,0,0,[(0,.889),(.212,.696),(.489,.41),(.717,.073)],23,9)
    for j in range(19):
        a=j*2.4
        r=.16+.119*(j%6)
        x,y=r*cos(a),r*sin(a)
        pot(x,y,.744-.852*r-.085,[(0,.124),(.16,.114),(.215,.038)],(22,23,24)[j%3],4)


def pan():
    pot(0,0,0,[(0,.51),(.246,.467),(.499,.512)],16,10)
    for j in range(9):
        a=j*2*pi/9
        box(.44*cos(a),.44*sin(a),.199,.162,.162,.29,18+j%2)
    pot(0,0,.473,[(0,.462),(.227,.692),(.272,.695),(.279,.621),(.242,.591)],27,12)
    pot(0,0,.708,[(0,.601),(.018,.604)],25,12)
    for s in (-1,1):
        box(.724*s,0,.689,.291,.125,.085,17)


def shed():
    for s in (-1,1):
        for t in (-1,1):
            box(1.069*s,.7*t,1.096,.116,.14,2.192,17)
        for j in range(4):
            box(.858*s,0,.416+j*.388,.545,1.526,.074,19)
            for i in range(4):
                pot(.851*s,.354*(i-1.5),.453+j*.388,[(0,.169),(.156,.127),(.181,.051)],22+(i+j)%2,6)
        for j in range(9):
            y=.209*j-.94
            section=[(0,y,2.691),(1.351*s,y,2.051),(1.351*s,y+.209,2.051),(0,y+.209,2.691)]
            loft([[(x,b,z+k) for x,b,z in section[::s]] for k in [0,.086]],18+j%2)


items={
    pond:("Evaporation bed","brine pond",(2,.181,2),[(-1.941,y,0,0) for y in [-1,1]]),
    sluice:("Brine gate","sluice valve",(.716,1.104,.223),(-1.941,0,0,0)),
    rake:("Salt rake","scraper tool",None,(1.109,-1.967,0,0)),
    heap:("Salt crystals","harvest pile",(1.272,.498,1.265),(2.652,-1.527,0,0)),
    pan:("Brine kettle","boiling pan",(1.18,.716,1.165),(3.413,.792,0,0)),
    shed:("Drying racks","salt shed",None,(1.341,1.053,0,0)),
}
proxies={"shed":[proxy(.858*s,1.079,0,.545,2.158,1.526) for s in [-1,1]]+[proxy(0,2.39,0,2.66,.49,1.866)]}
route=[(-.327,2.582),(-.327,-2.566)]
