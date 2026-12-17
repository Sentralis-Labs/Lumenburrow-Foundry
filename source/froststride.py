"""Froststride. Six northern dogs at work and rest."""
title="Froststride   /   Alpine mail"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("16213b 30405c 556581 8798ae b2cde1 e6edea fff7db b67951 704032 ed5643 983344 fac155 2b878d 62c9bf".split())
theme=["nature","winter"]
category="animal"


def tuft(x,y,z,w,d,h,c,n=8):
    loft([[(x+r*w*cos(j*2*pi/n),y+r*d*sin(j*2*pi/n),z+t*h) for j in range(n)]
          for r,t in [(.53,-1),(1,-.22),(.86,.55),(.42,1)]],c)


def mask(x,y,z,c,up=False,sleep=False):
    tuft(x,y,z,.158,.152,.148,c)
    for s in [-1,1]:
        loft([[(x+s*dx+u*w,y+v*w*.64,z+h) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for dx,w,h in [(.088,.068,.081),(.131,.009,.227)]],c)
        tuft(x+s*.079,y-.081,z-.031,.081,.071,.088,21)
        box(x+s*.074,y-.149,z+.012,.038,.024,.009 if sleep else .033,16)
        if not sleep:box(x+s*.083,y-.162,z+.018,.011,.005,.011,29)
    if up:
        rod((x,y-.09,z-.051),(x,y-.226,z+.109),.079,22,7)
        tuft(x,y-.233,z+.136,.049,.047,.037,16)
    else:
        tuft(x,y-.172,z-.04,.081,.103,.062,22)
        tuft(x,y-.255,z-.011,.045,.034,.029,16)


def tail(points,c):
    for j,(a,b) in enumerate(zip(points,points[1:])):
        rod(a,b,.071 if j else .055,21 if j==len(points)-2 else c,7)


def foot(x,y):
    box(x,y-.022,.035,.092,.148,.07,22)


def team(front,back,c,stance,bulk):
    tuft(0,.016,(front+back)/2,bulk,.439,.156,c)
    tuft(0,-.243,front,.171,.175,.201,21)
    rod((0,-.213,front),(0,-.403,front+.16),.145,c,8)
    mask(0,-.418,front+.161,c)
    for s in [-1,1]:
        x=s*.104
        y=stance[0 if s<0 else 1]
        rod((x,-.228,front),(x,y,.056),.055,21,7)
        foot(x,y)
        y=stance[2 if s<0 else 3]
        knee=(x,.158,back-.154)
        heel=(x,y+.038,.146)
        rod((x,.248,back),knee,.089,c,7)
        rod(knee,heel,.064,c,6)
        rod(heel,(x,y,.067),.042,21,7)
        foot(x,y)
        rod((s*.091,-.329,front-.092),(s*(bulk+.003),-.074,front+.102),.032,25,4)
        rod((s*(bulk+.003),-.074,front+.102),(s*.035,.388,back+.04),.032,27,4)
        rod((s*(bulk+.003),-.074,front+.102),(s*.095,-.076,front+.159),.033,25,4)
    box(0,-.074,front+.159,.212,.062,.051,25)
    box(0,.388,back+.04,.123,.067,.061,25)


def lead():
    team(.512,.489,17,[-.52,-.108,.18,.563],.158)
    tail([(0,.336,.466),(0,.535,.546),(.098,.702,.616),(.203,.779,.589)],17)


def pull():
    team(.364,.492,24,[-.47,-.384,.534,.419],.148)
    tail([(0,.324,.478),(-.066,.514,.457),(-.127,.631,.333),(-.237,.674,.271)],24)


def wheel():
    team(.571,.544,18,[-.266,-.231,.287,.338],.202)
    for x in [-.143,0,.143]:tuft(x,-.272,.593,.099,.137,.194,21,5)
    tail([(0,.336,.531),(.035,.504,.732),(.131,.414,.869),(.137,.242,.821)],18)


def sit():
    tuft(0,.087,.195,.174,.219,.195,19)
    rod((0,.09,.18),(0,-.12,.54),.166,18,8)
    tuft(0,-.188,.426,.143,.114,.193,21)
    for s in [-1,1]:
        rod((s*.094,-.172,.464),(s*.113,-.221,.061),.05,21,6)
        foot(s*.113,-.221)
        tuft(s*.134,.06,.125,.106,.178,.125,18)
    mask(0,-.187,.64,18)
    tail([(0,.213,.133),(-.177,.317,.102),(-.329,.169,.086),(-.357,-.058,.091)],18)


def pup():
    tuft(0,.046,.204,.157,.178,.173,23)
    tuft(0,-.046,.342,.146,.135,.177,22)
    for s in [-1,1]:
        foot(.108*s,.135)
        foot(.088*s,-.174)
        rod((.088*s,-.113,.279),(.088*s,-.174,.06),.049,22,6)
    mask(0,-.115,.507,23,True)
    tail([(0,.176,.175),(.141,.304,.221),(.239,.273,.326)],23)


def curl():
    tuft(.046,.081,.136,.311,.224,.136,17)
    tuft(.239,-.045,.127,.146,.189,.127,17)
    foot(-.09,-.172)
    mask(-.146,-.079,.178,17,False,True)
    tail([(.258,.012,.129),(.3,-.176,.113),(.168,-.302,.094),(-.021,-.339,.091),(-.134,-.341,.084)],19)


items={
    lead:("Stride leader","reaching paw",None,(-1.676,1.151,0,-20)),
    pull:("Draft runner","lowered shoulders",None,(0,1.151,0,-20)),
    wheel:("Wheel dog","winter ruff",None,(1.676,1.151,0,-20)),
    sit:("Trail lookout","seated dog",None,(-1.676,-.987,0,8)),
    pup:("Howling pup","raised muzzle",None,(0,-.987,0,-23)),
    curl:("Sleeping husky","curled tail",None,(1.676,-.987,0,0)),
}
route=[(-3,0),(3,0)]
