"""Painted Inn Awnings and Textiles. Original Foundry scenery."""
from source.collision import box as proxy
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
categories = {k:"furniture" for k in ("pillows","carpet","tassels")}
theme = ["painted","inn","caravan"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("3c2435 743e36 b65937 dd8343 f6b85b ffebc6 152c5e 3056a1 f9c143 634445 589395 c3292f".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,6)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def border(x,y,z,w,n):
    box(x,y,z,w,.048,.157,S)
    for i in range(n):
        a=x+((i+.5)/n-.5)*w
        rod((a,y-.017,z),(a,y-.054,z),.084,P if i%2 else W,4)
        box(a,y-.059,z,.041,.031,.047,C)


def stripe(x,y,z,r,h):
    pot(x,y,z,[(0,r),(h,.984*r)],H,6)
    for t,c in [(.13,S),(.29,C),(.86,S),(.93,P)]:
        pot(x,y,z+h*t,[(0,r*1.106),(.041*h,r*1.103)],c,6)


def posts(y,h):
    for s in sides:
        stripe(s*1.291,y,0,.119,h)
        box(s*1.291,y,.093,.278,.465,.186,O)
    box(0,y,h-.061,2.981,.169,.128,T)

title = "Painted Inn Awnings and Textiles"

def awning():
    posts(.298,2.4)
    for i in range(11):
        x=(i-5)*.263
        loft([[(x+a,y,z+.149*y) for a,y in [(-.131,-.698),(.131,-.698),(.131,.412),(-.131,.412)]]
              for z in (2.346,2.397)],C if i%2 else W)
    border(0,-.695,2.199,2.93,13)
    for s in sides:
        rod((s*1.291,.254,1.513),(s*1.291,-.653,2.231),.046,T)


def drapes():
    posts(.014,2.4)
    for s in sides:
        for j in range(4):
            x=s*(.869+.124*j)
            y=-.075-.053*(j%2)
            bend([(x,y,2.326),(s*(1.134+.044*j),y,1.036),(x,y,.231)],.101,F if j%2 else S)
        border(s*1.207,-.174,1.041,.291,2)
        pot(s*1.14,-.173,.742,[(0,.069),(.287,.03)],G,7)


def swag():
    posts(0,2.4)
    for i in range(15):
        x=(i-7)*.189
        z=2.136-.091*cos(i*pi/3.5)
        box(x,-.086,(z+2.371)/2,.185,.051,2.371-z,C if i%2 else H)
        box(x,-.091,z+.024,.184,.058,.049,P)
    border(0,-.112,2.328,2.853,15)


def screen():
    posts(0,2.4)
    box(0,.013,1.392,2.262,.107,1.902,W)
    for i in range(5):
        x=(i-2)*.427
        box(x,-.043,1.409,.356,.029,1.707,C if i%2 else S)
        for z in (.929,1.417,1.906):
            rod((x,-.041,z),(x,-.083,z),.198,G,4)
            rod((x,-.081,z),(x,-.093,z),.098,W,4)
    for z in (.519,2.228):
        border(0,-.064,z,2.261,11)


def blind():
    posts(0,2.4)
    for i in range(13):
        box(0,-.014,.594+i*.124,2.492,.077,.118,T if i%2 else W)
    for x in (-1.141,-.687,.687,1.141):
        box(x,-.064,1.389,.057,.052,1.897,F)
    rod((-1.33,-.074,.458),(1.33,-.074,.458),.126,H,10)
    border(0,-.082,.611,2.461,13)


def carpet():
    box(0,0,.051,1.456,1.022,.102,F)
    rod((-.739,.374,.231),(.739,.374,.231),.209,C,10)
    for s in sides:
        rod((.731*s,.374,.231),(.781*s,.374,.231),.143,P,10)
        rod((.774*s,.374,.231),(.797*s,.374,.231),.061,H,10)
    for i in range(7):
        box((i-3)*.191,-.206,.105,.118,.361,.027,W if i%2 else T)
    border(0,-.517,.081,1.447,8)


def pillows():
    box(0,0,.244,1.224,.773,.488,H)
    border(0,-.394,.351,1.219,5)
    for i,c in enumerate((F,W,C)):
        z=.467+.172*i
        loft([[(x*w,y*d,z+t) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for w,d,t in [(.489,.311,0),(.614,.427,.093),(.479,.312,.199)]],c)
        border(0,-.407,z+.089,.971,3)


def tassels():
    pot(0,0,0,[(0,.349),(.164,.29)],H,6)
    stripe(0,0,.136,.099,1.945)
    for j in range(3):
        z=1.027+j*.455
        r=.721-.187*j
        box(0,0,z,r*2,.116,.073,T)
        for s in sides:
            x=s*(r-.046)
            rod((x,0,z),(x,0,z-.238),.022,G)
            pot(x,0,z-.471,[(0,.131),(.243,.051)],C if j%2 else F,6)
            pot(x,0,z-.261,[(0,.064),(.068,.074)],G,6)


items = {
    awning: ("Striped inn awning","shade",None,(-4.5,1.967,0,0)),
    drapes: ("Tied entrance curtains","doorway",None,(-1.5,1.967,0,0)),
    swag: ("Scalloped door swag","fabric",None,(1.5,1.967,0,0)),
    screen: ("Embroidered hanging","panel",(2.763,2.307,.329),(4.5,1.967,0,0)),
    blind: ("Reed and linen blind","screen",(2.682,2.331,.309),(-4.5,-1.967,0,0)),
    carpet: ("Rolled welcome carpet","rug",(1.466,.204,1.013),(-1.5,-1.967,0,0)),
    pillows: ("Bordered cushion chest","bedding",(1.202,1.014,.781),(1.5,-1.967,0,0)),
    tassels: ("Tassel display tree","decor",(1.072,1.611,.558),(4.5,-1.967,0,0)),
}
clear = {"awning":(.298,.348),"drapes":(-.041,.839),"swag":(0,.334)}
proxies = {name:[proxy(s*1.163,1.041,-y,w,2.082,.426) for s in sides]+
           [proxy(0,2.229,.129,2.964,.321,1.115 if name=="awning" else .462)]
           for name,(y,w) in clear.items()}
route = [(-6.01,0),(6.01,0)]
