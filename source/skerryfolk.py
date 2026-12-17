"""Skerryfolk. Colonial seabirds and their cliff-edge habitat."""
from source.mesh import pot,rod,loft,palette
from math import cos,sin
category="animal"
theme=["nature","coastal"]
title="Skerryfolk   /   The nesting cliff"
palette.extend("18192b 2d364b 425569 6c8090 b8bec2 ece7d9 fff8e7 dc4627 fca32a 296058 77c7ab ab8566 92785d 6f8648 c55977 f59ea3".split())


def plumage(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(6.283185*i/n),y+d*r*sin(6.283185*i/n),z+a*h) for i in range(n)]
          for a,r in [(-1,.38),(-.25,1),(.54,.91),(1,.42)]],c)


def feet(h,c):
    for s in (-1,1):
        x=s*.041
        rod((x,-.017,.009),(x,.014,h),.011,c,6)
        plumage(x,-.039,.009,.033,.053,.009,c,6)


def eyes(w,y,z,c=16):
    for s in (-1,1):
        rod((s*w*.78,y,z),(s*w,y,z),.011,c,8)


def puffin():
    feet(.114,23)
    plumage(0,0,.169,.092,.103,.117,16)
    plumage(0,-.053,.157,.083,.074,.099,22)
    for s in (-1,1):
        plumage(.078*s,.023,.161,.029,.099,.082,17)
    plumage(0,-.033,.286,.084,.079,.077,16)
    plumage(0,-.059,.283,.082,.069,.053,21)
    eyes(.082,-.079,.299)
    for a,b,h,w,c in [(.101,.149,.049,.037,18),(.149,.163,.042,.032,24),(.163,.206,.036,.028,23)]:
        loft([[(x,-y,.278+u*v) for x,u in [(-r,-1),(r,-1),(r,1),(-r,1)]]
              for y,r,v in [(a,w,h),(b,w*.74,.009 if c==23 else h*.88)]],c)


def shag():
    feet(.155,17)
    plumage(0,.062,.225,.111,.186,.158,16)
    rod((0,.151,.219),(0,.421,.083),.061,17,6)
    for s in (-1,1):
        x=s*.082
        rod((x,.024,.313),(x+s*.471,.021,.464),.059,17,6)
        for i in range(7):
            q=x+s*(.064+.063*i)
            z=.322+.021*i
            rod((q,0,z),(q+s*.163,.079,z-.193-.024*(i%2)),.042,18 if i%3 else 17,5)
    rod((0,-.046,.272),(0,-.123,.472),.062,17,8)
    rod((0,-.123,.446),(0,-.207,.554),.049,16,8)
    plumage(0,-.224,.562,.058,.089,.056,17)
    eyes(.059,-.248,.575,10)
    rod((0,-.263,.546),(0,-.43,.554),.019,24,6)
    rod((0,-.427,.556),(0,-.437,.532),.011,27,6)


def chick():
    feet(.078,27)
    plumage(0,.018,.093,.069,.089,.067,21)
    plumage(0,-.032,.159,.062,.061,.057,20)
    eyes(.061,-.053,.171)
    rod((0,-.074,.148),(0,-.126,.139),.014,16,6)
    for s in (-1,1):
        plumage(.058*s,.024,.1,.021,.067,.043,27,6)
        for i in range(3):
            plumage(.078*s,.029*i-.013,.11-.01*i,.006,.01,.014,17,5)
        plumage(.027*s,-.037,.207,.014,.016,.009,18,5)
    plumage(0,-.068,.195,.012,.012,.011,17,6)


def guillemot():
    feet(.107,17)
    plumage(0,.037,.179,.078,.134,.159,17)
    plumage(0,-.037,.157,.074,.084,.119,22)
    for s in (-1,1):
        rod((s*.062,-.009,.248),(s*.066,.161,.078),.034,16,6)
        rod((s*.082,.026,.196),(s*.082,.155,.092),.009,21,5)
    plumage(0,-.028,.315,.068,.082,.069,16)
    rod((0,-.079,.309),(0,-.211,.294),.017,17,6)
    eyes(.067,-.054,.329,22)
    for s in (-1,1):
        rod((s*.067,-.054,.329),(s*.069,-.058,.329),.007,16,6)
        rod((s*.064,-.051,.329),(s*.064,.004,.307),.004,22,5)


def thrift():
    for i in range(5):
        x,y=.095*cos(i*2.4),.093*sin(i*2.4)
        h=.177+.036*(i%3)
        rod((0,0,.021),(x,y,h),.005,29)
        pot(x,y,h-.01,[(0,.015),(.021,.037),(.041,.023)],30+i%2,6)
    pot(0,0,0,[(0,.098),(.042,.126),(.079,.064)],29,7)


def ledge():
    pot(0,0,0,[(0,.467),(.118,.553),(.253,.494)],18,7)
    pot(0,0,.252,[(0,.463),(.019,.414)],28,7)
    for i in range(13):
        def edge(t):
            return (.233*cos(t),.211*sin(t),.28+.012*(i%2))
        rod(edge(.483*i),edge(.483*i+.612),.024,27+i%3,5)
    for x,y in [(-.062,.026),(.063,.032),(0,-.079)]:
        pot(x,y,.271,[(0,.028),(.047,.054),(.093,.046),(.138,.021)],21,8)
        for i in range(3):
            plumage(x+(i-1)*.022,y-.043,.339+i*.014,.009,.008,.009,28,5)


items={
    puffin:("Atlantic puffin","orange bill",None,(-.706,-.416,0,-22)),
    shag:("Drying cormorant","spread wings",None,(-.811,.529,0,-13)),
    chick:("Speckled gull chick","down juvenile",None,(.605,-.461,0,17)),
    guillemot:("Bridled guillemot","auk colony",None,(1.059,.029,0,32)),
    thrift:("Sea thrift","pink cliff blooms",None,[(-1.102,-.248,0,0),(.978,-.512,0,0)]),
    ledge:("Egg ledge","rock nest",(.787,.252,.758),(.514,.512,0,0)),
}
categories={"thrift":"vegetation","ledge":"structure"}
route=[(-1.361,1.131),(1.326,1.131)]
