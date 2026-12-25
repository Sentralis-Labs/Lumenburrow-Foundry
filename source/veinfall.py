"""Veinfall. Faceted mineral pockets beside a winding mine walk."""
from math import cos,sin,tau
from source.mesh import loft,pot,rod,palette
from source.collision import box as proxy
palette.extend("383340 514754 6b6174 877687 9183aa b3a4ce 735498 503472 cd8a62 ffc68f e8c7bb f8eee2 7dd1cd bdeeda".split())
title="Veinfall   /   Crystal galleries"
category="structure"
theme=["cave","fantasy"]


def crystal(x,y,z,w,h,dx,dy,c,n=6):
    loft([[(x+dx*t+r*w*cos(j*tau/n),y+dy*t+r*w*sin(j*tau/n),z+t*h) for j in range(n)]
          for r,t in [(1,0),(.91,.736),(.038,1)]],c)


def quartz():
    pot(0,0,0,[(0,.771),(.287,.717),(.422,.507)],17,7)
    for j in range(7):
        x=(j-3)*.182
        y=.121*(-1)**j
        crystal(x,y,.217,.133,1.286-abs(x)+j%3*.174,x*.517,y,27 if j%2 else 29)
    for j in range(4):
        crystal((j-1.5)*.221,-.362,.271,.12,.417,.076,-.138,28)


def geode():
    # Recessed rings open toward the viewer along negative Y.
    loft([[(r*cos(k*tau/12),d,.878+r*sin(k*tau/12)) for k in range(12)]
          for r,d in [(.221,.638),(.812,.344),(.878,-.028),(.787,-.294),(.64,-.367),(.531,-.081),(.238,.154)]],18)
    for j in range(12):
        a=j*tau/12
        u,v=cos(a),sin(a)
        rod((u*.617,-.321,.878+v*.617),(u*.417,-.248,.878+v*.417),.154,21 if j%3 else 22,5)
        rod((u*.475,-.211,.878+v*.475),(u*.32,-.254,.878+v*.32),.093,22,5)
    rod((0,.18,.878),(0,.107,.878),.318,23,12)
    pot(0,0,0,[(0,.543),(.194,.617),(.308,.537)],17,8)


def flutes():
    for j in range(7):
        a=tau*j/7
        h=1.408+j%3*.553
        pot(.448*cos(a),.448*sin(a),0,[(0,.287),(.301,.251),(.757*h,.164),(h,.111)],25 if j%2 else 26,7)
    pot(0,0,0,[(0,.469),(1.429,.284),(2.67,.193),(2.823,.073)],27,8)


def pans():
    for j in range(4):
        z=j*.163
        y=j*.373-.549
        pot(0,y,0,[(0,.701),(.132+z,.661),(.199+z,.692),(.199+z,.583),(.143+z,.488)],27,10)
        pot(0,y,.129+z,[(0,.501),(.041,.552)],28,10)


def rosette():
    pot(0,0,0,[(0,.351),(.107,.443),(.199,.337)],18,8)
    for j in range(11):
        a=tau*j/11
        u,v=cos(a),sin(a)
        h=.271+.209*(j%2)
        loft([[(u*r+v*w*s,v*r-u*w*s,z+b*d) for s,b in [(1,-1),(1,1),(-1,1),(-1,-1)]]
              for r,z,w,d in [(.042,.149,.074,.029),(.359,h,.122,.055),(.568,h*1.24,.057,.008)]][::-1],26+j%2)
    crystal(0,0,.099,.173,.574,-.098,.063,27,5)


def iron():
    for j in range(5):
        x=(j-2)*.376
        h=.684+j%3*.203
        pot(x,0,0,[(0,.357),(h*.711,.314),(h,.196)],16+j%2,6)
        for k in range(3):
            y=-.239
            z=.251+j*.084+k*.118
            rod((x-.206,y,z-.04),(x+.219,y,z+.091),.081,24 if k%2 else 18,5)


items={
    quartz:("Quartz seam","crystals spires",(1.439,1.301,1.371),(-3.762,1.795,0,9)),
    geode:("Amethyst cavity","open geode",(1.568,1.616,1.16),(1.398,2.176,0,-21)),
    flutes:("Limestone flutes","columns cave",(1.298,2.467,1.304),(-1.145,.126,0,0)),
    pans:("Salt terraces","pools shelves",(1.224,.571,2.211),(2.263,-.161,0,-19)),
    rosette:("Gypsum rose","rosette mineral",(.937,.454,.873),(-1.918,-1.781,0,0)),
    iron:("Ironstone band","ore vein",(2.082,.816,.659),(1.165,-2.158,0,-8)),
}
turns=[(-.41,3.201),(-.411,1.921),(.624,.115),(-.516,-2.129),(-.507,-3.133)]
route=turns[:2]
