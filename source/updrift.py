"""Updrift. Public alpine terminus."""
title="Updrift   /   Boarding deck"
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["modern","alpine"]
palette.extend("171e32 33435a 627189 9daec0 d5dee1 f7fcf4 982f3e dc4943 fa9638 fbd65e 245165 499aa4".split())


def octagon(w,d,z):
    return [(w*x,d*y,z) for x,y in [(-.71,-1),(.71,-1),(1,-.66),(1,.66),(.71,1),(-.71,1),(-1,.66),(-1,-.66)]]


deck=.48


def platform():
    box(0,0,.204,3,2.4,.408,17)
    box(0,0,.438,3,2.4,.084,19)
    for i in range(10):
        box((i-4.5)*.3,1.057,.48,.264,.241,.012,25)
    for s in [-1,1]:
        box(1.36*s,-1.201,.199,.127,.039,.277,24)


def wicket():
    for s in [-1,1]:
        box(s*.764,0,.517,.326,.881,1.034,18)
        box(s*.764,0,.171,.363,.909,.342,16)
        box(s*.764,0,1.079,.343,.886,.118,23)
        box(s*.764,-.308,1.149,.198,.156,.042,26)
        box(s*.764,-.321,1.176,.112,.047,.023,27)
        box(s*.573,.219,.661,.051,.354,.629,27)


def rack():
    for s in [-1,1]:
        box(s*.789,0,.563,.072,.117,1.126,17)
        box(s*.789,0,.063,.142,.756,.126,18)
    for z in [.132,.996]:
        box(0,0,z,1.738,.111,.091,17)
    for j in range(4):
        for s in [-1,1]:
            x=(j-1.5)*.399+s*.071
            z=1.484+.106*(j%3)
            box(x,-.085,z/2,.104,.046,z,23+j)
            rod((x,-.085,z-.011),(x,-.179,z+.179),.054,23+j)
            for h in [.588,.789]:
                box(x,-.126,h,.103,.09,.083,16)
            box(x,-.112,1.259,.109,.029,.068,20)


def bumper():
    box(0,0,.117,1.694,.526,.234,17)
    for i in range(6):
        x=(i-2.5)*.261
        pot(x,0,.199,[(0,.114),(.376,.118)],16,10)
        pot(x,0,.567,[(0,.091),(.065,.091)],24,8)
    for i in range(5):
        box((i-2)*.337,-.269,.126,.196,.027,.089,25)


def canopy():
    for s in [-1,1]:
        x=s*1.934
        box(x,0,.122,.391,.658,.244,18)
        box(x,0,1.491,.189,.196,2.982,17)
        for t in [-1,1]:
            rod((x,0,2.114),(x,1.236*t,2.918),.106,18,7)
        box(x,0,2.908,.163,3.274,.182,17)
    box(0,0,3.062,4.897,3.564,.201,22)
    box(0,0,3.183,4.979,3.602,.093,21)
    for i in range(4):
        box((i-1.5)*.953,-1.383,2.929,.642,.172,.081,25)


def routeboard():
    for s in [-1,1]:
        box(s*.747,0,1.115,.08,.113,2.23,16)
        box(s*.747,0,.063,.17,.54,.126,17)
    box(0,0,1.461,1.462,.113,1.34,26)
    box(0,-.041,2.056,1.491,.131,.229,23)
    for j in range(4):
        box(-.518+j*.238,-.117,2.064,.171,.041,.073,21)
    p=[(-.556,-.1,.99),(-.244,-.1,1.397),(.202,-.1,1.307),(.52,-.1,1.817)]
    for a,b in zip(p,p[1:]):
        rod(a,b,.037,24,5)
    for x,y,z in p:
        rod((x,-.144,z),(x,-.081,z),.075,21,8)


items={
    platform:("Boarding deck","platform module",(3,.48,2.4),[(x,0,0,0) for x in [-3,0,3]]),
    wicket:("Pass gate","queue ticket",None,(0,-.368,deck,0)),
    rack:("Paired skis","equipment rack",(1.642,1.671,.236),(-3.477,-.146,deck,0)),
    bumper:("Guide rollers","cabin bumper",(1.648,.613,.514),(3.512,-.775,deck,0)),
    canopy:("Snow canopy","station shelter",None,(0,0,deck,0)),
    routeboard:("Route board","station map",(1.499,2.117,.177),(3.507,.637,deck,0)),
}
proxies={"wicket":[proxy(s*.749,.562,0,.408,1.124,.892) for s in [-1,1]],
         "canopy":[proxy(s*1.934,1.486,0,.277,2.972,.356) for s in [-1,1]]+[proxy(0,3.093,0,4.975,.277,3.601)]}
route_height=1.409
route=[(0,1.139),(0,-1.14)]
