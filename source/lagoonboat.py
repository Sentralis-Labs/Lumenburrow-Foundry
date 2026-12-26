"""Lagoon Gondolas and Rowing Gear. Static canal craft along X."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("151d2c 333245 683e30 95603f b07850 d89d67 f6dca7 fff4ce 1a414d 226477 3e9d99 89d3bc 86263f c53a41 eb9844 ffc84c".split())
theme=["classic","lagoon","gondola"]


title="Lagoon Gondolas and Rowing Gear"
category="vehicle"


def hull(length,width,rise,c):
    spans=[(-1,.092,1),(-.71,.731,.263),(-.384,.98,0),(.409,1,0),(.76,.669,.213),(1,.066,1.136)]
    loft([[(length*x,width*w*y,z+rise*h) for y,z in [(-.672,0),(.672,0),(1,.261),(-1,.261)]] for x,w,h in spans],c)
    for s in (-1,1):
        p=[(length*x,s*width*w,.262+rise*h) for x,w,h in spans]
        for a,b in zip(p,p[1:]):
            rod(a,b,.074,c,7)
            rod((a[0],a[1],a[2]+.074),(b[0],b[1],b[2]+.074),.028,31,6)


def gondola():
    hull(2.566,.538,.342,16)
    box(-.11,0,.304,.761,.933,.106,28)
    box(-.464,0,.523,.109,.931,.478,29)
    for x in (-1.317,1.39): box(x,0,.323,.264,.943,.084,18)
    rod((2.543,0,.632),(2.702,0,1.437),.059,26,7)
    for i in range(4):
        box(2.714+i*.027,0,.851+i*.123,.276,.083,.049,26)
    rod((-2.512,0,.595),(-2.627,0,.991),.047,16,7)


def skiff():
    hull(1.913,.752,.111,19)
    for i in range(3):
        x=(i-1)*.649
        box(x,.081,.549,.592,.836,.579,20+i%2)
        for s in (-1,1): box(x+s*.169,.081,.551,.067,.848,.596,18)
    box(1.238,0,.354,.277,1.082,.107,18)


def canopy():
    hull(2.33,.703,.27,17)
    for x in (-.879,.879):
        box(x,0,.413,.321,1.141,.312,25)
        for y in (-.581,.581):
            rod((x,y,.239),(x,y,1.591),.049,20,7)
    for i in range(-4,5):
        box(.239*i,0,1.596,.241,1.472,.121,23 if i%2 else 25)
        for y in (-.708,.708): box(.239*i,y,1.482,.241,.063,.147,23 if i%2 else 25)


def oars():
    for s in (-1,1):
        box(.692*s,0,.377,.116,.512,.754,18)
        box(.692*s,0,.072,.211,.759,.144,19)
    box(0,0,.774,1.802,.597,.096,20)
    for s in (-1,1):
        rod((-1.232*s,s*.154,.858),(.574*s,s*.154,.858),.049,19,8)
        box(.896*s,s*.154,.867,.699,.202,.099,21)


def forks():
    box(0,0,.092,1.306,.622,.184,18)
    for i,x in enumerate([-.41,0,.41]):
        z=.806+i*.168
        rod((x,0,.168),(x,0,z),.076,19,7)
        for s in (-1,1):
            rod((x,0,z-.052),(x+s*.133,0,z+.166+.083*s),.052,21,7)
        pot(x,0,.173,[(0,.139),(.127,.126)],16,9)


def seat():
    for s in (-1,1):
        box(.494*s,0,.272,.124,.714,.544,16)
        rod((s*.491,0,.493),(s*.491,0,.758),.064,31,8)
        box(.493*s,0,.781,.153,.706,.114,16)
    box(0,0,.462,.906,.72,.177,29)
    box(0,.313,.792,1.119,.158,.571,28)
    for x in (-.316,0,.316):
        rod((x,.277,.83),(x,.202,.83),.048,31,8)
    rod((-.571,.316,1.081),(.571,.316,1.081),.052,31,9)


items={
    gondola:("Passenger gondola","prow comb",(4.224,.423,.941),(-5.116,2.126,0,0)),
    skiff:("Freight skiff","lashed crates",(3.39,.699,1.192),(.082,2.115,0,0)),
    canopy:("Canopied water taxi","lagoon stripes",(3.996,1.495,1.271),(5.031,2.276,0,0)),
    oars:("Oar bench","paired blades",(1.819,.891,.615),(-4.209,-1.967,0,0)),
    forks:("Rowlock stand","carved forks",(1.275,.951,.558),(.063,-2.119,0,0)),
    seat:("Gondola seat","velvet cushion",(1.091,.979,.728),(4.113,-1.854,0,0)),
}
route=[(-8.519,0),(8.524,0)]
