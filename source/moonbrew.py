"""Cozy Witch Kitchen. Plum cabinetry, mint potions and golden stars."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("211b31 382847 58366e 8951a4 b57aba f3c8ab f4dc93 fff4ca 236064 389585 94d36c caea7e a24c47 e58452 ebb448 fbe880".split())
theme=["cozy","magic","kitchen"]


def puff(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,r*.458),(h*.623,r*.938),(h*1.236,r),(h*1.836,r*.661),(h*2,r*.246)],c,n)

title="Cozy Witch Kitchen"
category="furniture"


def star(x,y,z,r):
    for j in range(5):
        t=j*2*pi/5
        rod((x,y,z),(x+r*sin(t),y,z+r*cos(t)),r*.232,30,4)


def bottle(x,y,z,c,r=.109):
    pot(x,y,z,[(0,r*.71),(r*.619,r),(r*1.574,r*.85),(r*1.961,r*.362),(r*2.377,r*.368)],c,6)
    pot(x,y,z+2.36*r,[(0,r*.327),(.416*r,.382*r)],29,6)


def hearth():
    box(0,0,.112,1.947,1.148,.224,17)
    box(0,.332,.821,1.683,.284,1.293,16)
    for s in (-1,1):
        for j in range(4):
            box(s*.689,0,.369+.29*j,.342,.893,.29,18+j%2)
    box(0,0,1.49,1.892,1.02,.244,28)
    box(0,0,1.632,2.004,1.077,.126,29)
    star(0,-.553,1.492,.146)
    for j in (-1,0,1):
        x=j*.231
        pot(x,-.094,.217,[(0,.141),(.202,.177),(.796-.231*abs(j),.021)],29 if j else 30,7)
    for s in (-1,1):
        rod((-.417,-.284,.38+s*.098),(.417,-.284,.38-s*.098),.071,17,6)


def kettle():
    for j in range(3):
        t=j*2*pi/3
        pot(.343*cos(t),.343*sin(t),0,[(0,.106),(.288,.086)],17,6)
    pot(0,0,.181,[(0,.312),(.23,.544),(.489,.573),(.786,.471)],17,10)
    pot(0,0,.924,[(0,.559),(.098,.559)],18,10)
    pot(0,0,1.013,[(0,.473),(.022,.473)],25,10)
    for j in (-1,0,1):
        puff(.231*j,-.098*j,1.051,.09+.037*j,.107,27,6)
    rod((.171,.203,1.014),(.539,.274,1.598),.043,29,6)
    star(0,-.545,.599,.171)


def shelves():
    for s in (-1,1):
        box(.694*s,0,.913,.114,.531,1.826,18)
    for j in range(3):
        box(0,0,.176+j*.628,1.462,.51,.117,17)
    box(0,.244,.96,1.379,.061,1.693,16)
    for j in range(4):
        bottle((j-1.5)*.299,-.031,.858,24+j,.113)
    box(0,0,1.821,1.624,.599,.153,19)
    box(0,-.051,.408,1.207,.352,.346,28)
    rod((0,-.214,.423),(0,-.299,.423),.062,30,7)


def book():
    pot(0,0,0,[(0,.413),(.121,.423),(.237,.141),(.899,.103),(1.003,.293)],18,9)
    box(0,0,1.032,1.106,.674,.088,28)
    for s in (-1,1):
        box(.247*s,0,1.141,.474,.613,.141,22)
        for j in range(5):
            box(.239*s,.207-.096*j,1.216,.297-.029*(j%3),.021,.014,18)
        box(.038*s,-.314,1.103,.043,.027,.163,29)
    box(0,-.132,.628,.299,.152,.296,17)
    # Crescent on the lectern plaque.
    def arc(j):
        t=(.34+.165*j)*pi
        return (.037+.105*cos(t),-.216,.628+.105*sin(t))
    for j in range(8):
        rod(arc(j),arc(j+1),.017+.004*min(j,7-j),30,5)


def cabinet():
    box(0,0,.108,1.447,.792,.216,17)
    box(0,0,.529,1.331,.698,.787,18)
    for j in range(3):
        for s in (-1,1):
            x=s*.317
            z=.327+.223*j
            box(x,-.37,z,.601,.082,.201,19)
            rod((x,-.387,z),(x,-.496,z),.049,30,6)
    box(0,0,.961,1.522,.874,.128,28)
    bottle(-.449,.12,1.019,26,.154)
    bottle(.486,.068,1.019,20,.097)


def stool():
    for j in range(3):
        t=2*pi*j/3
        pot(.218*cos(t),.218*sin(t),0,[(0,.072),(.492,.052)],28,6)
    pot(0,0,.478,[(0,.32),(.086,.347)],17,10)
    puff(0,0,.611,.377,.115,19,10)
    for j in range(6):
        t=2*pi*j/6
        puff(.266*cos(t),.266*sin(t),.681,.039,.033,30,5)


items={
    hearth:("Star hearth","fire mantel",(1.857,1.645,.978),(-3.16,1.853,0,0)),
    kettle:("Bubbling kettle","spoon cauldron",(1.021,1.012,1.021),(0,1.853,0,0)),
    shelves:("Potion hutch","bottles shelf",(1.484,1.876,.541),(3.16,1.853,0,0)),
    book:("Recipe lectern","open book",(.818,1.146,.61),(-3.16,-1.817,0,0)),
    cabinet:("Herb drawers","apothecary worktop",(1.409,1.023,.787),(0,-1.817,0,0)),
    stool:("Plum cushion stool","three legs",(.581,.692,.58),(3.16,-1.817,0,0)),
}
route=[(-4.677,0),(4.679,0)]
