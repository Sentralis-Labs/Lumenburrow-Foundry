"""Gritfold. Hillside drafting race and dry stone holding pen."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["rural","medieval"]
title="Gritfold   /   Upland flock"
palette.extend("31293a 55434b 77616a 958480 b2a489 dcd5b8 683c36 986040 c48a53 e3b965 295757 54877e".split())


def pen():
    for j in range(5):
        for i in range(15):
            a=(i-7)*.334+j%2*.084
            r=1.901
            h=.223*j
            loft([[(d*cos(t),d*sin(t),z) for d,t in [(r-.187,a-.166),(r+.187,a-.166),(r+.187,a+.166),(r-.187,a+.166)]]
                   for z in [h,h+.224]],18+(i+2*j)%3)
    for i in range(22):
        a=(i-10.5)*.226
        pot(1.901*cos(a),1.901*sin(a),1.109,[(0,.214),(.128,.213),(.207,.142)],18+i%3,5)


def race():
    for s in (-1,1):
        x=.527*s
        for y in (-1.229,-.057,1.229):
            box(x,y,.657,.115,.126,1.314,22)
        for j in range(5):
            h=.164+j*.217
            box(x,-.633,h,.084,1.258,.156,23+j%2)
            rod((x,0,h),(s*1.379,1.252,h),.069,23+j%2)
        box(1.367*s,1.237,.648,.148,.148,1.296,22)
        for y in (.122,1.177):
            rod((x-.074,y,1.128),(x+.074,y,1.128),.081,26,8)
        box(x,.619,.99,.048,1.194,.123,26)
        box(x,.619,.338,.048,1.194,.123,26)


def scales():
    box(0,0,.091,.918,1.643,.182,17)
    for j in range(9):
        box(0,(j-4)*.174,.211,.892,.159,.062,24)
    for s in (-1,1):
        x=s*.419
        for t in (-1,1):
            box(x,t*.759,.758,.067,.066,1.198,26)
        for j in range(4):
            box(x,0,.327+j*.264,.055,1.542,.166,27)
    box(0,.73,1.307,.895,.087,.131,26)
    rod((0,.734,1.297),(0,.734,1.628),.056,16,6)
    rod((0,.637,1.69),(0,.843,1.69),.302,26,14)
    rod((0,.604,1.69),(0,.648,1.69),.262,21,14)
    rod((0,.59,1.69),(-.131,.59,1.847),.018,9)


def bath():
    box(0,0,.048,.958,1.904,.096,19)
    for s in (-1,1):
        box(.449*s,0,.124,.113,1.923,.248,18)
        box(0,.908*s,.093,.799,.113,.174,20)
    box(0,0,.129,.801,1.736,.072,27)
    for j in range(7):
        box(0,(j-3)*.239,.169,.756,.056,.025,26)


def crib():
    for s in (-1,1):
        for t in (-1,1):
            rod((.69*s,.426*t,.051),(.69*s,-.413*t,1.114),.059,22)
        box(0,s*.427,.052,1.611,.155,.104,23)
        box(0,s*.396,1.069,1.62,.097,.093,23)
        box(0,.126*s,.678,1.606,.106,.115,22)
        for j in range(7):
            x=(j-3)*.196
            rod((x,s*.127,.667),(x,s*.39,1.065),.034,24)
    for i in range(19):
        x=.061*(i-9)
        rod((x,0,.624),(x+.097,.344*sin(2.4*i),1.269+.161*sin(i*1.7)),.068,25-i%2,6)


def shelter():
    for s in (-1,1):
        for j in range(5):
            box(s*.787,0,.122+j*.236,.131,1.338,.236,23+j%2)
        if s==1:
            for k in range(5):
                box(0,.617,.122+.236*k,1.451,.097,.221,22+k%2)
        rod((.953*s,-.751,1.13),(0,-.751,1.786),.088,22)
        for i in range(6):
            box(s*(i+.5)*.164,0,1.751-.112*i,.207,1.558,.139,18+i%2)
    box(0,0,1.858,.129,1.632,.145,17)
    box(0,-.011,.073,1.467,1.275,.146,25)


items={
    pen:("Gathering pen","stone enclosure",None,(-4.071,1.324,0,90)),
    race:("Drafting race","three exits",None,(0,0,0,0)),
    scales:("Weigh crate","flock scale",(.89,1.297,1.576),(2.721,1.427,0,-22)),
    bath:("Hoof bath","water tray",(.988,.193,1.921),(4.287,-1.729,0,0)),
    crib:("Hay crib","slatted fodder",(1.519,1.075,.759),(-2.759,-1.689,0,0)),
    shelter:("Lamb shelter","lean hut",None,(2.41,-1.428,0,0)),
}
proxies={
    "pen":[proxy(1.9*cos(a),.601,-1.9*sin(a),.459,.1+1.102,.459) for a in [(j-11)*.217 for j in range(23)]],
    "race":[proxy(.524*s,.626,0,.122,1.252,2.521) for s in (-1,1)]+[proxy(s*(.782+.278*i),.612,-.382-.416*i,.349,1.224,.498) for i in range(3) for s in (-1,1)],
    "shelter":[proxy(.787*s,.591,0,.132,1.182,1.3) for s in (-1,1)]+[proxy(0,.593,-.62,1.426,1.186,.102),proxy(0,1.456,0,1.889,.537,1.519)],
}
route=[(0,2.59),(0,-2.603)]
