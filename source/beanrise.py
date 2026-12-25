"""Cacao Fermentation and Drying Yard. Two banks around a wheelbarrow lane."""
from source.mesh import box, palette, pot, rod, loft
from source.collision import box as proxy
from math import cos, sin, pi
palette.extend("482639 734034 a96143 d68a4c f2bb64 ffe9b4 255550 277462 4a9954 9eb844 773141 b53541 f17832 fbc23a 529c9a 91d1b8".split())
theme=["cozy","orchard","tropical"]


def pod(x,y,z,c,r=.115):
    pot(x,y,z,[(0,.16*r),(.19,r),(.317,r*.82),(.371,.28*r)],c,5)


def leaf(x,y,z,a,length,c):
    def ring(t,h,w):
        u=x+t*length*cos(a)
        v=y+t*length*sin(a)
        return [(u-d*sin(a),v+d*cos(a),z+h+e) for d,e in [(-w,0),(0,-w*.26),(w,0),(0,w*.28)]]
    loft([ring(0,0,.031),ring(.41,length*.29,length*.219),ring(1,length*.086,.018)],c)


def cluster(x,y,z,r,c):
    pot(x,y,z-r*.317,[(0,.413*r),(.263*r,r),(.705*r,.682*r),(.804*r,.271*r)],c,6)

title="Cacao Fermentation and Drying Yard"
category="structure"
categories={"basket":"furniture","sorter":"furniture","rake":"furniture"}


def stair():
    for j in range(3):
        x=(j-1)*.853
        h=1.411-j*.374
        for s in (-1,1):
            for t in (-1,1):
                box(x+.367*s,.449*t,h/2,.103,.106,h,17)
            for k in range(4):
                z=h-.095-k*.157
                box(x,.472*s,z,.854,.089,.145,18+k%2)
                box(x+.388*s,0,z,.076,.881,.143,18+k%2)
            box(x,.487*s,h-.206,.843,.102,.067,30)
        box(x,0,h-.24,.759,.882,.135,16)
        for k in range(5):
            box(x,(k-2)*.159,h-.135,.694,.131,.093,20+k%2)
        box(x,-.538,h-.407,.227,.071,.158,21)
        for t in range(j+1):
            box(x+(t-j/2)*.056,-.577,h-.407,.023,.011,.098,17)


def dryer():
    for s in (-1,1):
        for t in (-1,1):
            box(s*1.129,t*.546,.449,.106,.099,.898,17)
        rod((s*1.129,-.546,.112),(s*1.129,.546,.758),.057,18)
        box(0,s*.569,.864,2.543,.119,.179,30)
        box(s*1.231,0,.881,.104,1.209,.166,18)
    box(0,0,.816,2.437,1.106,.076,19)
    for j in range(7):
        for i in range(9):
            x=(i-4)*.249+(-1)**j*.053
            y=(j-3)*.147
            pot(x,y,.852,[(0,.076),(.053,.062)],16+(i+j)%3,5)


def cover():
    for s in (-1,1):
        for t in (-1,1):
            box(s*1.519,t*.829,1.016,.114,.105,2.032,18)
            box(s*1.519,t*.829,.162,.172,.162,.324,30)
        box(s*1.519,0,1.986,.134,1.871,.143,17)
        box(0,s*.834,2.033,3.209,.122,.129,17)
        rod((s*1.519,0,1.985),(s*1.519,0,2.535),.067,17,6)
        for j in range(10):
            x=(j-4.5)*.348
            loft([[(u,y,z) for y,z in [(0,2.517),(s*.996,2.011),(s*.996,2.073),(0,2.579)]] for u in (x-s*.174,x+s*.174)],20 if j%2 else 21)
            box(x,s*.973,1.979,.343,.057,.127,28 if j%2 else 21)
    box(0,0,2.567,3.497,.112,.121,30)


def basket():
    pot(0,0,0,[(0,.231),(.374,.376),(.39,.352),(.327,.302)],18,9)
    for j in range(3):
        pot(0,0,.062+j*.096,[(0,.267+.036*j),(.032,.278+.036*j)],20,9)
    for j in range(4):
        a=j*pi/2
        pod(.163*cos(a),.163*sin(a),.321,26+j)
    for s in (-1,1):
        rod((.341*s,0,.327),(.296*s,0,.779),.027,17,5)
    rod((-.3,0,.778),(.3,0,.778),.039,19,6)


def sorter():
    for s in (-1,1):
        for t in (-1,1):
            box(.636*s,.357*t,.423,.103,.096,.846,17)
        box(.706*s,0,.956,.064,.891,.284,18)
    box(0,0,.855,1.411,.846,.115,19)
    for j in range(12):
        box((j-5.5)*.108,0,.922,.071,.754,.047,20)
    for j in (-1,0,1):
        box(j*.422,-.378,.54,.396,.331,.324,30 if j==0 else 18)
        box(j*.422,-.552,.58,.181,.037,.051,21)
    box(0,.394,.995,1.392,.077,.192,17)
    box(0,-.317,.733,1.394,.124,.193,17)


def rake():
    box(0,0,.071,.983,.436,.142,18)
    for s in (-1,1):
        box(.386*s,0,.677,.076,.087,1.354,17)
        if s==1: box(0,0,1.231,.883,.11,.106,30)
        rod((s*.177,-.082,.362),(s*.177,-.082,1.824),.045,19,7)
        box(s*.177,-.082,1.774,.192,.097,.067,21)
        box(s*.177,-.082,.337,.319,.088,.106,19)
        for j in range(5):
            box(s*.177+(j-2)*.063,-.082,.223,.032,.058,.181,20)


items={
    stair:("Fermentation cascade","numbered bays",None,(-3.361,2.42,0,0)),
    dryer:("Sun drying table","bean rows",(2.542,.965,1.241),(1.066,2.381,0,0)),
    cover:("Rain canopy","striped roof",None,(1.066,2.381,0,0)),
    basket:("Pod hamper","tall loop",(.727,.817,.727),(3.873,-1.812,0,-24)),
    sorter:("Grading bench","three bins",(1.476,1.103,.932),(-2.827,-1.946,0,0)),
    rake:("Drying rake stand","paired combs",(.984,1.824,.438),(.628,-1.963,0,0)),
}
proxies={"stair":[proxy((j-1)*.853,(1.411-j*.374)/2,0,.853,1.411-j*.374,1.073) for j in range(3)],
         "cover":[proxy(s*1.519,1,-t*.829,.175,2,.168) for s in (-1,1) for t in (-1,1)]+[proxy(0,2.307,0,3.492,.644,2.02)]}
route=[(-5.63,0),(5.62,0)]
