"""Leafraid. Giant ants of the clay galleries."""
title="Leafraid   /   Sugar vaults"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("221a30 442037 702b38 99373a b75235 e27a3e f3ab4a ffde81 fff1be a4bf46 58944d 30624c 84c6bd 906251 71443c".split())
theme=["fantasy","dungeon"]
category="animal"


def shell(x,y,z,w,d,h,c,n=7):
    loft([[(x+w*r*cos(j*2*pi/n),y+d*r*sin(j*2*pi/n),z+t*h) for j in range(n)]
          for r,t in [(.437,-1),(1,-.21),(.947,.42),(.463,1)]],c)


def ant(w,h,c,step=0):
    shell(0,0,h,.203,.346,.219,c)
    shell(0,-.475,h+.072,w,.255,w*.86,c+1)
    shell(0,.324,h-.016,.141,.197,.143,17)
    for s in [-1,1]:
        shell(s*w*.693,-.644,h+.126,.083,.094,.099,16)
        box(s*w*.724,-.731,h+.15,.037,.024,.04,23)
        a=(s*w*.577,-.608,h+.195)
        b=(s*(w+.121),-.686,h+.456)
        rod(a,b,.028,17)
        rod(b,(s*(w+.267),-.924,h+.39),.041,21)
        for i in [-1,0,1]:
            y=.303*i
            knee=(s*(.449-.04*abs(i)),y*1.571,h+.119)
            foot=(s*(.683-.061*abs(i)),y*1.869+step*s*(1 if i else -1),.052)
            rod((s*.115,y*.644,h),knee,.059,c,6)
            rod(knee,foot,.039,17,6)
            box(foot[0],foot[1]-.039,.043,.084,.168,.086,16)


def courier():
    ant(.218,.386,19,.161)
    shell(0,.648,.453,.244,.371,.233,18)
    rod((0,-.684,.403),(.214,-.837,1.09),.039,27,6)
    loft([[(x,y,z) for x,z in [(.054,.622),(.41,.719),(.773,1.123),(.539,1.503),(.117,1.326),(-.09,1.003)]]
          for y in [-.841,-.894]],25)
    rod((.084,-.9,.676),(.482,-.9,1.391),.029,26)
    for j in range(3):
        rod((.157+j*.097,-.9,.801+.17*j),(.38+j*.148,-.9,.824+.157*j),.018,26)


def soldier():
    ant(.41,.428,17,.036)
    shell(0,.637,.479,.313,.417,.266,17)
    for s in [-1,1]:
        p=(s*.271,-.982,.432)
        rod((s*.196,-.611,.418),p,.102,16,6)
        rod(p,(s*.092,-1.143,.553),.066,22,6)
        rod((s*.302,-.382,.612),(s*.477,-.208,.938),.087,18,5)


def scout():
    ant(.186,.476,18,-.092)
    shell(0,.64,.531,.18,.445,.18,19)
    for s in [-1,1]:
        for y,l in [(-.202,1.163),(.114,.879)]:
            points=[(.052,0),(.754,-.152),(1,.113),(.842,.36),(.443,.317)]
            loft([[(s*l*u,y+v,.586+.509*u+h) for u,v in points[::s]]
                  for h in [0,.028]],28)
            rod((s*.101,y,.619+.509*.101/l),(s*l*.919,y+.081,.619+.509*.919),.024,23)


def queen():
    ant(.322,.501,17)
    shell(0,.945,.531,.607,.824,.523,18,10)
    for u in [-1,0,1]:
        x=u*.343
        shell(x,.877,1.013-.116*abs(u),.081,.274,.069,21)
    for i in range(5):
        x=(i-2)*.088
        pot(x,-.475,.767,[(0,.059),(.167-.048*abs(i-2),.021)],22,5)


def vessel():
    ant(.216,.332,19)
    shell(0,.81,.579,.556,.608,.579,22,10)
    shell(0,.81,1.142,.306,.306,.114,18)
    for s in [-1,1]:
        for i in range(3):
            shell(s*(.504-.102*abs(i-1)),.836+.312*(i-1),.736,.041,.094,.137,23)


def grub():
    for i,(x,y,z,r) in enumerate([(.161,.656,.211,.211),(.026,.417,.269,.269),(-.061,.123,.278,.278),(-.047,-.141,.249,.249),(.057,-.311,.397,.262),(.123,-.437,.568,.221)]):
        shell(x,y,z,r,r,r,24 if i<5 else 21)
    for s in [-1,1]:
        shell(.123+s*.148,-.566,.611,.059,.053,.062,16)
        rod((.123+s*.087,-.508,.713),(.123+s*.168,-.56,.885),.034,17)
        for j in range(3):
            rod((.017+s*.161,.213*j-.15,.222),(.019+s*.329,.213*j-.237,.133),.046,20)


items={
    courier:("Leaf courier","cut foliage",None,(-3.063,1.513,0,66)),
    soldier:("Gate soldier","curved jaws",None,(0,1.513,0,0)),
    scout:("Winged scout","paired wings",None,(3.063,1.513,0,0)),
    queen:("Nest queen","amber crest",None,(-3.063,-2.188,0,0)),
    vessel:("Honey carrier","distended crop",None,(0,-2.188,0,0)),
    grub:("Nursing grub","segmented larva",None,(3.063,-2.188,0,0)),
}
route=[(-5,0),(5,0)]
