"""Reedmere. Six static river birds with individual silhouettes."""
from math import cos,sin,tau
from source.mesh import rod,loft,pot,box,palette
palette.extend("15182a 343343 4d596a 8798a4 eaeadd bfc8c4 5c392f 975337 c4a782 1c7062 195681 24a6b0 c95136 f59338 f4cb53 a69154".split())
category="animal"
theme=["nature","river"]
title="Reedmere   /   River birds"
sides=(-1,1)


def oval(x,y,z,w,d,h,c,n=7):
    loft([[(x+w*r*cos(tau*i/n),y+d*r*sin(tau*i/n),z+h*t)
           for i in range(n)] for t,r in [(-1,.37),(-.4,.92),(.29,1),(.88,.61),(1,.29)]],c)


def bird(w,d,z,h,body,wing,tail,legs,r,neck,head,bill,b,point=.12):
    y,u,q,c=head
    for s in sides:
        x=s*w*.42
        box(x,-r*1.4,r*.54,2.94*r,5.5*r,1.08*r,legs)
        rod((x,0,r*.71),(x,.017,z),r*.74,legs,6)
        oval(s*.804*w,.164*d,z+h*.087,.289*w,d*.871,h*.771,wing)
    loft([[(w*u*cos(i*tau/8),d*v,z+h*(level-thick*sin(i*tau/8))) for i in range(8)]
          for u,v,level,thick in [(.68,.41,.12,.49),(.55,.93,.36,.267),(.33,1.26,.63,.059)]],tail)
    for s in sides:
        oval(s*q*.858,y-q*.32,u+q*.19,q*.141,q*.153,q*.146,16 if c!=16 else 31,5)
    oval(0,0,z,w,d,h,body,9)
    for (a,k,t),(e,f,g) in zip(neck,neck[1:]):
        rod((0,a,k),(0,e,f),t,neck[-1][2],8)
    oval(0,y,u,q,1.246*q,q,c,8)
    loft([[(q*l*cos(i*tau/8),y-offset,u-q*.156+q*v*sin(i*tau/8)) for i in range(8)]
          for offset,l,v in [(.775*q,.546,.321),(.965*q+b,point,.081)]],bill)


def mallard():
    bird(.115,.244,.204,.111,23,19,17,29,.017,
         [(-.121,.214,.057),(-.195,.331,22)],(-.198,.356,.064,25),30,.085,.41)
    pot(0,-.184,.289,[(0,.061),(.017,.061)],20,9)
    for s in sides:
        oval(.117*s,.058,.215,.014,.074,.031,26,6)


def heron():
    bird(.127,.291,.568,.148,21,19,18,31,.017,
         [(-.14,.53,.082),(-.29,.702,.063),(-.207,.898,.043),(-.35,1.059,20)],
         (-.369,1.064,.071,20),29,.197)
    for s in sides:
        loft([[(s*x+r*cos(i*tau/6),y,z-r*sin(i*tau/6)) for i in range(6)]
              for x,y,z,r in [(.053,-.392,1.093,.014),(.033,-.301,1.102,.021),(.012,-.222,1.053,.004)]],17)


def swan():
    bird(.211,.439,.309,.22,20,20,21,17,.032,
         [(-.26,.332,.102),(-.376,.556,.071),(-.278,.841,.064),(-.369,1.024,.062),(-.474,1.059,20)],
         (-.48,1.053,.081,20),29,.112,.36)
    oval(0,-.566,1.067,.048,.035,.037,16)
    for s in sides:
        for j in range(3):
            loft([[(s*(.16+.016*j)+a*cos(i*tau/7),y,b-c*sin(i*tau/7)) for i in range(7)]
                  for a,y,b,c in [(.041,-.152,.33,.054),(.069,.119,.421-.04*j,.096),
                                  (.012,.364+j*.041,.601-j*.071,.013)]],20 if j!=1 else 21)


def kingfisher():
    bird(.038,.065,.053,.041,29,26,27,28,.0055,
         [(-.014,.05,.026),(-.036,.101,27)],(-.036,.102,.034,27),16,.058)
    for s in sides:
        oval(.031*s,-.031,.099,.006,.019,.009,23,6)
    oval(0,-.061,.081,.023,.016,.012,20,6)


def goose():
    bird(.169,.319,.284,.163,24,22,17,16,.024,
         [(-.176,.288,.073),(-.254,.496,.05),(-.283,.738,16)],
         (-.303,.743,.069,16),17,.092,.376)
    for s in sides:
        oval(.059*s,-.307,.719,.015,.045,.021,20,6)
        oval(.176*s,.132,.306,.013,.118,.038,23,6)


def moorhen():
    bird(.081,.141,.169,.093,17,18,16,31,.012,
         [(-.07,.176,.043),(-.111,.26,17)],(-.121,.273,.046,17),28,.049,.25)
    oval(0,-.166,.284,.022,.013,.03,28,6)
    for s in sides:
        rod((.085*s,.005,.168),(.062*s,.148,.203),.011,20,5)


items={
    mallard:("Mallard","duck drake",None,(-.68,-.481,0,-18)),
    heron:("Grey heron","wading bird",(.244,.649,.492),(-1.18,.789,0,53)),
    swan:("Mute swan","long neck",(.434,.504,.824),(.971,.731,0,-8)),
    kingfisher:("Kingfisher","fishing bird",None,(-.455,-.932,0,41)),
    goose:("Canada goose","river flock",(.314,.399,.604),(.881,-.531,0,42)),
    moorhen:("Moorhen","marsh rail",None,(-1.306,-.802,0,41)),
}
route=[(0,1.202),(0,-1.308)]
