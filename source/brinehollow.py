"""Brinehollow. Underground salt pans."""
title="Brinehollow   /   Cave salt works"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("492e47 674457 a35c68 e39084 f3bd9b fce8c6 c1d8d3 56849a 285471 192b4b c28457 e4aa64".split())
category="structure"


def steps():
    for i in range(5):
        y=(i-2)*.431
        box(0,y,(i+1)*.1,1.721,.43,.2*(i+1),19+i%3)
        for j in range(3):
            x=(j-1)*.561
            box(x,y-.084,(i+1)*.2-.072,.539,.281,.106,21)
        for s in [-1,1]:
            x=s*(.889+.121*cos(i*4))
            h=.346+.41*abs(sin(i+s))
            pot(x,y,0,[(0,.208),(.2*i+h,.181),(.2*i+h+.222,.054)],20 if i%2 else 19,5)


def bore():
    pot(0,0,0,[(0,.632),(.264,.637),(.371,.432),(.411,.201),(1.268,.186)],24,10)
    rod((0,0,1.219),(0,-.894,1.219),.152,23,8)
    pot(0,-.817,.959,[(0,.163),(.349,.158)],24,8)
    pot(0,0,1.219,[(0,.113),(.679,.094)],26)
    for i in range(10):
        a,b=i*pi/5,(i+1)*pi/5
        rod((.512*cos(a),.512*sin(a),1.859),(.512*cos(b),.512*sin(b),1.859),.054,18,6)
        if not i%2:
            rod((0,0,1.859),(.512*cos(a),.512*sin(a),1.859),.032,27)


def pan():
    box(0,0,.109,3.176,2.376,.218,17)
    box(0,0,.224,2.983,2.172,.104,23)
    for s in [-1,1]:
        box(s*1.532,0,.237,.136,2.399,.261,19)
        box(0,s*1.138,.237,2.928,.124,.261,20)
    for i in range(19):
        a=i*2.392
        x,y=1.262*cos(a),.932*sin(a)
        pot(x,y,.271,[(0,.131),(.027+.017*cos(i),.102)],22 if i%3 else 21,6)


def rake():
    box(0,0,.236,1.12,.103,.121,26)
    for i in range(9):
        box((i-4)*.127,0,.106,.048,.069,.212,22)
    rod((0,0,.261),(0,.366,1.921),.048,26,7)
    rod((-.198,.363,1.923),(.198,.363,1.923),.054,27,7)
    for s in [-1,1]:
        rod((.419*s,0,.263),(0,.065,.59),.025,17)


def pyramid():
    for i in range(4):
        n=4-i
        for j in range(n):
            for k in range(n):
                x,y=(j+.5-n/2)*.452,(k+.5-n/2)*.418
                box(x,y,.141+i*.282,.448,.414,.282,20+(i+j+k)%3)
    pot(0,0,1.117,[(0,.164),(.267,.119),(.448,.011)],21,5)


def sled():
    for s in [-1,1]:
        x=.449*s
        box(x,.067,.098,.158,2.129,.196,16)
        rod((x,-.953,.092),(x,-1.36,.416),.094,26,6)
        box(x,0,.492,.091,1.97,.13,26)
        for t in [-1,1]:
            box(x,.769*t,.423,.092,.092,.59,16)
    for i in range(7):
        box(0,(i-3)*.292,.226,1.168,.274,.092,26)
    rod((-.449,-1.364,.417),(.449,-1.364,.417),.052,27,6)
    for i in range(4):
        box(0,(i-1.5)*.452,.477,.781,.429,.421,19+i%3)


items={
    pan:("Evaporation pan","brine pool",(3.2,.344,2.4),(-2.634,.971,0,0)),
    bore:("Brine valve","well pump",( .917,1.572,.821),(-2.453,2.889,0,0)),
    steps:("Salt ascent","halite steps",None,(1.968,1.846,0,0)),
    sled:("Block dray","slab sled",(1.123,.794,2.224),(2.209,-.936,0,0)),
    pyramid:("Stacked halite","salt blocks",(1.683,1.079,1.628),(-2.687,-1.783,0,0)),
    rake:("Salt rake","hand tool",None,(-1.296,-1.197,0,0)),
}
proxies={"steps":[proxy(0,.1*(i+1),.431*(2-i),1.728,.2*(i+1),.431) for i in range(5)]}
route=[(0,2.936),(0,-3.165)]
