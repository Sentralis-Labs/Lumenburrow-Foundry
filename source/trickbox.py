"""Stage Magician Props. Classic static props for a traveling illusion show."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("19182d 272143 35256b 533790 8456ab b483ce 67143e 9f2154 d6476e f37681 da9034 ffc355 ffe796 fff1da 24808c 63dbcc".split())
theme=["classic","illusion","theater"]


def sparkle(x,y,z,r):
    rod((x,y,z),(x,y-.068,z),.263*r,27,8)
    for i in range(4):
        a=i*pi/2
        u,v=cos(a),sin(a)
        loft([[(x+r*(d*u-s*v),k,z+r*(d*v+s*u)) for d,s in [(.147,-.143),(1,0),(.147,.143)]] for k in (y+.041,y-.041)],28)


title="Stage Magician Props"
category="furniture"


def rabbit():
    pot(0,0,0,[(0,.347),(.157,.329),(.531,.294)],16,10)
    pot(0,0,.349,[(0,.324),(.122,.318)],23,10)
    pot(0,0,.487,[(0,.483),(.058,.491)],17,12)
    pot(0,0,.512,[(0,.162),(.176,.247),(.329,.207),(.394,.139)],29,10)
    for s in (-1,1):
        rod((.086*s,0,.813),(.196*s,0,1.306),.078,29,7)
        rod((.103*s,-.057,.892),(.178*s,-.057,1.248),.039,25,6)
        rod((s*.087,-.171,.736),(s*.087,-.242,.736),.039,16,6)
    pot(0,-.219,.621,[(0,.027),(.066,.06)],25,6)


def cabinet():
    box(0,0,.099,1.241,.97,.198,17)
    box(0,0,1.193,1.116,.847,2.081,19)
    for s in (-1,1):
        box(.261*s,-.418,1.229,.486,.086,1.84,22)
        box(.531*s,-.438,1.191,.087,.117,2.027,27)
    for z in (.726,1.497):
        box(0,-.459,z,1.061,.059,.091,17)
        rod((-.614,-.478,z),(.612,-.478,z),.029,28,6)
    sparkle(0,-.479,1.108,.298)
    box(0,0,2.246,1.243,.967,.172,17)


def rings():
    box(0,0,.066,1.326,.488,.132,17)
    for s in (-1,1):
        rod((s*.546,0,.103),(s*.546,0,1.378),.049,26,6)
        rod((s*.552,0,1.316),(s*.247,s*.116,1.316),.043,26,5)
        for i in range(12):
            a=i*pi/6
            b=a+pi/6
            def pt(t):
                return (.238*s+.368*cos(t),s*.116*sin(t),.954+.375*sin(t))
            rod(pt(a),pt(b),.035,28 if s==1 else 31)


def cards():
    pot(0,0,0,[(0,.384),(.088,.349),(.241,.112),(.841,.091)],17,8)
    pot(0,0,.817,[(0,.368),(.097,.493)],23,10)
    for i in range(5):
        a=(i-2)*.363
        y=-i*.038
        loft([[(u*cos(a)+v*sin(a),k,.902+v*cos(a)-u*sin(a)) for u,v in [(-.147,0),(.147,0),(.147,.692),(-.147,.692)]] for k in (y+.019,y-.019)],29 if i%2 else 28)
        rod((.556*sin(a),y, .902+.556*cos(a)),(.556*sin(a),y-.028,.902+.556*cos(a)),.069,22 if i%2 else 16,6)


def wand():
    pot(0,0,0,[(0,.396),(.107,.368),(.182,.211)],19,10)
    rod((-.132,0,.128),(.272,0,1.424),.069,16,8)
    for i in (0,1):
        a=.041+.83*i
        rod((-.132+.404*a,0,.128+1.296*a),(-.132+.404*(a+.132),0,.128+1.296*(a+.132)),.077,29,8)
    sparkle(.272,-.052,1.424,.307)


def table():
    for s in (-1,1):
        for t in (-1,1):
            box(.592*s,.306*t,.467,.094,.093,.934,16)
    box(0,0,.924,1.438,.824,.107,19)
    for i in range(7):
        box(.202*(i-3),-.399,.809,.207,.079,.309+.088*(i%2),22+i%2)
    for i in range(3):
        x=(i-1)*.351
        pot(x,0,.971,[(0,.149),(.232,.092),(.272,.086)],27,8)
        pot(x,0,.984,[(0,.16),(.033,.155)],26,8)
    pot(.041,-.262,.965,[(0,.039),(.062,.081),(.144,.048)],24,8)


items={
    rabbit:("Rabbit hat","velvet band",(.639,.69,.647),(-3.811,2.315,0,0)),
    cabinet:("Disappearing cabinet","split panels",(1.154,2.272,.862),(.034,2.377,0,0)),
    rings:("Linking ring rack","brass and blue",(1.179,1.259,.343),(3.751,1.879,0,0)),
    cards:("Card fan stand","five cards",(.742,1.097,.683),(-3.69,-2.064,0,0)),
    wand:("Display wand","star tip",(.419,1.122,.366),(.073,-2.161,0,0)),
    table:("Cups and ball table","scalloped cloth",(1.371,.947,.812),(3.74,-2.121,0,0)),
}
route=[(-5.711,0),(5.811,0)]
