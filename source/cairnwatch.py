"""Cairnwatch. High pass guard station."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,tau
category="structure"
theme=["medieval","mountain"]
title="Cairnwatch   /   High pass"
palette.extend("2c293b 514252 6b5760 826253 643939 93553b c88149 dfab58 365468 527586 a6c7c1 962f3a de4931 f89336 ffe480".split())
sides=(-1,1)


def shelter():
    for s in sides:
        for t in sides:
            x=s*1.338
            y=t*.994
            box(x,y,1.284,.187,.174,2.568,20)
            box(x,y,.178,.309,.316,.356,17)
            rod((x,y,1.793),(x-.578*s,y,2.41),.091,21)
        box(0,.994*s,2.461,3.223,.215,.189,21)
        box(s*1.337,0,2.547,.23,2.206,.179,21)
        for j in range(4):
            y=s*(1.42-j*.357)
            k=2.443+j*.187
            loft([[(x,u,z) for u,z in [(y,k),(y-.406*s,k+.21),
                  (y-.406*s,k+.341),(y,k+.131)]]
                  for x in ((-1.736,1.736) if s<0 else (1.736,-1.736))],24+j%2)
    box(0,0,3.303,3.57,.226,.211,16)


def beacon():
    for j in range(3):
        a=tau*j/3
        rod((.467*cos(a),.467*sin(a),.042),(.214*cos(a),.214*sin(a),.982),.068,17)
        pot(.467*cos(a),.467*sin(a),0,[(0,.097),(.163,.083)],16,6)
    pot(0,0,.822,[(0,.267),(.342,.579),(.404,.592),(.418,.489),(.214,.337)],16,9)
    for j in range(6):
        a=tau*j/6
        pot(.241*cos(a),.241*sin(a),1.066,[(0,.124),(.29,.192),(.471+(j%3)*.144,.013)],28+j%2,6)
    pot(0,0,1.096,[(0,.269),(.37,.249),(.973,.024)],30,6)


def rail():
    for s in sides:
        box(s*1.046,0,.69,.176,.241,1.38,20)
        box(s*1.046,0,.128,.312,.67,.256,17)
    for j in range(9):
        x=(j-4)*.209
        z=1.102+.068*(j%2)
        box(x,0,z/2,.198,.107,z,21+j%2)
        loft([[(x+u,y,h) for u,y in [(-w,-.056),(w,-.056),(w,.056),(-w,.056)]]
              for h,w in [(z,.099),(z+.201,.017)]],22)
    for z in (.319,.873):
        box(0,-.091,z,2.251,.119,.127,20)


def scope():
    pot(0,0,0,[(0,.462),(.103,.428),(.242,.19),(1.211,.127),(1.281,.266)],17,8)
    for s in sides:
        box(0,.183*s,1.39,.191,.076,.367,23)
    def p(x):
        return (x,0,1.511+x*.287)
    for j,(x,u,r) in enumerate([(-.741,-.547,.074),(-.557,-.134,.107),(-.149,.314,.156),(.301,.694,.207),(.684,.744,.221)]):
        rod(p(x),p(u),r,23 if j%2==0 else 20,10)
    rod(p(.743),p(.762),.173,26,10)


def streamer():
    pot(0,0,0,[(0,.482),(.246,.392),(.443,.127)],18,7)
    pot(0,0,.39,[(0,.081),(2.58,.068),(2.693,.134),(2.941,.016)],22,7)
    for j in range(5):
        x=.285*j
        w=.419-.077*j
        loft([[(u,v,2.414+h) for v,h in [(y-.027,-d),(y+.027,-d),(y+.027,d),(y-.027,d)]]
              for u,y,d in [(x,.127*sin(j*1.7),w),(x+.285,.127*sin((j+1)*1.7),w-.077)]],27 if j!=1 else 23)


def kit():
    box(0,0,.333,1.386,.709,.666,20)
    box(0,0,.699,1.463,.756,.102,21)
    rod((-.668,0,.954),(.668,0,.954),.224,25,10)
    for s in sides:
        rod((s*.318,0,.954),(s*.431,0,.954),.233,17,10)
        box(s*.552,0,.381,.114,.788,.762,16)
    box(0,-.395,.562,.24,.056,.207,23)


items={
    shelter:("Pass shelter","slate canopy",None,(0,1.364,0,0)),
    beacon:("Signal brazier","watch fire",(.925,1.202,.918),(2.684,.079,0,0)),
    rail:("Pointed parapet","stakes timber",(2.194,1.319,.264),(-2.768,.779,0,90)),
    scope:("Lookout glass","telescope stand",(.589,1.671,.541),(-1.819,-1.258,0,0)),
    streamer:("Signal pennant","wind pole",(.499,2.917,.493),(1.417,-1.498,0,-16)),
    kit:("Bedroll chest","strapped bedding",(1.404,1.142,.758),(2.894,2.038,0,5)),
}
proxies={"shelter":[proxy(s*1.338,1.213,.994*t,.238,2.426,.239) for s in sides for t in sides]+
         [proxy(0,2.877,0,3.443,.979,2.832)]}
route=[(0,2.535),(0,-3.022)]
