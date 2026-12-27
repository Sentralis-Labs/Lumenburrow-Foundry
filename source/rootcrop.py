from source.mesh import box, rod, pot, loft, palette
from math import sin, cos, pi

palette.extend("47272b 704134 995733 bd7540 d79b59 f5ce87 415332 75863e b1bd52 db4b2e ef9922 305d5e".split())
theme = ["rural","farm","spice"]
category = "structure"


def leaf(x,y,z,t,l,w,h,c):
    def ring(u,v,b):
        return [(x+l*u*cos(t)-a*v*sin(t),y+l*u*sin(t)+a*v*cos(t),z+b+d)
                for a,d in [(-1,-.008),(1,-.008),(1,.008),(-1,.008)]]
    loft([ring(0,.009,0),ring(.45,w,h*.8+.044),ring(1,.005,h)],c)


title = "Ginger and Turmeric Beds"


def ginger():
    box(0,0,.104,1.712,.679,.208,17)
    for s in (-1,1):
        box(0,.313*s,.199,1.756,.062,.208,18)
        box(s*.842,0,.202,.063,.629,.21,19)
    for j in range(5):
        x=(j-2)*.312
        y=.077*(-1)**j
        h=.54+.072*(j%3)
        rod((x,y,.192),(x,y,h+.167),.023,23,6)
        leaf(x,y,h+.155,j*.932,.134,.041,.185,24)
        for i in range(5):
            leaf(x,y,.301+i*.088,i*2.67+j,.283,.048,.091,22+i%3)


def turmeric():
    pot(0,0,0,[(0,.386),(.156,.42),(.219,.332)],17,10)
    for i in range(9):
        t=2*pi*i/9
        leaf(0,0,.182,t,.436+i*.028,.119,.291+.183*(i%3),22+i%3)
    pot(0,0,.201,[(0,.042),(.665,.046)],23,8)
    for i in range(4):
        pot(0,0,.77+i*.071,[(0,.064),(.09,.106-i*.011)],24 if i<2 else 21,8)


def cutaway():
    box(0,.105,.227,1.031,.389,.454,17)
    for i in range(4):
        x=(i-1.5)*.212
        pot(x,0,.302,[(0,.063),(.246,.019)],23,6)
        leaf(x,0,.522,pi*i+.184,.211,.052,.117,24)
        rod((x,-.071,.304),(x+.079,-.138,.143),.069,26,6)
        rod((x,-.108,.257),(x-.075,-.156,.234),.047,20,6)
    box(0,-.076,.068,1.091,.232,.136,18)


def fork():
    box(0,0,.381,.071,.104,.29,19)
    box(0,0,.774,.055,.076,.663,20)
    box(0,0,1.133,.361,.096,.077,18)
    box(0,0,.249,.376,.098,.083,6)
    for j in range(5):
        box((j-2)*.076,0,.122,.024,.041,.244,5)
    box(0,.061,.311,.41,.097,.044,18)


def basket():
    pot(0,0,0,[(0,.24),(.387,.324)],19,10)
    for z in (.068,.282,.367):
        r=.257+.213*z
        pot(0,0,z,[(0,r),(.038,r)],21,10)
    for j in range(5):
        x=(j-2)*.097
        rod((x,-.139,.386),(x,.138,.448),.057,20,6)
        rod((x,-.043,.392),(x+.033,-.029,.499),.052,26,6)
    for s in (-1,1):
        rod((s*.263,0,.358),(s*.118,0,.674),.022,18,6)
    box(0,0,.674,.264,.044,.048,17)


def wash():
    box(0,0,.106,1.341,.713,.212,18)
    box(0,0,.212,1.218,.578,.031,27)
    for s in (-1,1):
        box(0,s*.334,.238,1.372,.091,.232,19)
        box(.633*s,0,.242,.086,.643,.23,19)
    for i in range(8):
        rod((-.591,-.241+i*.066,.268),(-.05,-.241+i*.066,.39),.032,20)
    box(-.054,0,.364,.051,.739,.072,17)
    for i in range(5):
        rod((.187,-.153+i*.078,.215),(.439,-.141+i*.078,.237),.045,26,6)


def slicer():
    box(0,0,.064,.836,.418,.128,18)
    for s in (-1,1):
        box(0,.177*s,.157,.812,.054,.079,20)
    box(-.14,0,.164,.079,.319,.051,7)
    box(.121,0,.196,.146,.286,.141,19)
    box(.121,0,.284,.058,.186,.063,17)
    for i in range(6):
        pot(-.322,(i-2.5)*.055,.122,[(0,.036),(.039,.034)],26,8)


def sett():
    box(0,0,.039,.823,.433,.078,18)
    for i in range(4):
        x=(i-1.5)*.191
        pot(x,0,.067,[(0,.076),(.07,.078),(.109,.053)],20,6)
        pot(x,0,.161,[(0,.019),(.126,.014)],23,5)
        for j in (-1,1):
            leaf(x,0,.256,j*1.21,.116,.031,.056,24)
        box(x,.156,.194,.071,.018,.269,21)


categories={"fork":"tool","slicer":"tool","basket":"food","sett":"furniture"}
items = {
    ginger: ("Ginger planting row","shoots",(1.69,0.244,0.675),(-3.77,1.61,0,0)),
    turmeric: ("Turmeric blossom mound","broadleaf",None,(-1.21,1.61,0,0)),
    cutaway: ("Exposed root section","rhizome",(1.03,0.439,0.388),(1.29,1.61,0,0)),
    fork: ("Rhizome lifting fork","harvest",None,(3.75,1.61,0,0)),
    basket: ("Knotted ginger basket","harvest",None,(-3.77,-1.66,0,0)),
    wash: ("Root washing flume","rinsing",(1.331,0.32,0.69),(-1.21,-1.66,0,0)),
    slicer: ("Turmeric slicing board","slicing",None,(1.29,-1.66,0,0)),
    sett: ("Sprouted seed pieces","sprout",None,(3.75,-1.66,0,0)),
}
route = [(-5.442,0),(5.442,0)]
