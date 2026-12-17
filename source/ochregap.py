"""Ochregap. Wind-scoured sandstone and a natural span."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["nature","fantasy"]
title="Ochregap   /   Canyon walk"
palette.extend("462838 732f36 9e4140 c0593a d97745 eca35a f7c779 ffe29a a56151 903e38 ffc883 69565c".split())


def formation(x,y,levels,n=8):
    for j,(a,b) in enumerate(zip(levels,levels[1:])):
        loft([[((x+dx+w*cos(i*2*pi/n)),y+d*sin(i*2*pi/n),z) for i in range(n)] for z,dx,w,d in (a,b)],(18,19,20,19,21,20,22)[j%7])


def span():
    for s in (-1,1):
        formation(0,s*1.76,[(0,0,1.107,.721),(.592,.084,.89,.534),(1.183,0,.864,.596),(1.758,-.134,.852,.613),(2.021,0,.941,.731),(2.302,0,.91,.816)])
        formation(0,s*1.731,[(2.276,0,.914,.795),(2.554,0,.869,.92),(2.99,0,.938,1.027)])
        for j in range(5):
            a,b=j*pi/10,(j+1)*pi/10
            def ring(t):
                return [(u*w,s*r*cos(t),1.721+r*sin(t)) for u,w,r in [(-1,.739,.986),(1,.739,.986),(1,.81,1.374),(-1,.81,1.374)]]
            loft([ring(t) for t in ([a,b] if s>0 else [b,a])],19+j%3)
    box(0,0,3.094,1.524,4.102,.214,21)


def fin():
    formation(0,0,[(0,0,1.326,.62),(.346,.112,1.214,.432),(1.023,0,1.09,.38),(1.312,-.26,.823,.297),(2.026,-.361,.76,.26),(2.471,-.466,.506,.237),(2.714,-.721,.219,.11)],7)


def hoodoo():
    formation(0,0,[(0,0,.862,.744),(.541,.023,.57,.531),(.664,.1,.569,.483),(1.293,.196,.391,.379),(2.276,.214,.221,.264),(2.381,.179,.767,.631),(2.758,.184,.84,.733),(2.883,.139,.588,.542)],9)


def slab():
    for i in range(4):
        x=(i-1.5)*.476
        loft([[(x+a*.227+.291*h,b*.601,h) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for h in [0,.424+.184*i]],18+i)


def stair():
    for i in range(6):
        for side in [-1,1]:
            h=(i+1 if side<0 else 12-i)*.156
            box(.636*side,(i-2.5)*.342,h/2,1.272,.342,h,19+i%2)
    box(0,1.59,.468,2.544,1.128,.936,21)


def lookout():
    for s in (-1,1):
        formation(.656*s,0,[(0,0,.629,1.14),(.588,.109*s,.684,1.031),(.965,.171*s,.48,1.014),(1.102,.099*s,.699,1.162)])
        for i in range(4):
            pot(s*1.101,(i-1.5)*.409,1.093,[(0,.061),(.783,.059)],17,6)
        rod((s*1.101,-.714,1.867),(s*1.101,.714,1.867),.063,17,6)
    for j in range(5):
        box(0,(j-2)*.286,1.159,1.162,.269,.118,21+j%2)


items={
    span:("Natural bridge","sandstone arch",None,(0,0,0,0)),
    fin:("Wind fin","narrow ridge",(1.971,2.318,.648),(-3.19,2.041,0,0)),
    hoodoo:("Balanced hoodoo","cap rock",(1.114,2.763,1.067),(2.732,2.04,0,0)),
    slab:("Tilted slabs","broken plates",(2.042,.746,1.167),(-3.08,-1.893,0,0)),
    stair:("Switchback","return steps",None,(3.183,-2.736,0,0)),
    lookout:("Rift ledge","split overlook",(2.313,1.211,1.932),(-4.636,.064,0,0)),
}
proxies={
    "span":[proxy(0,1.203,s*1.731,1.805,2.406,1.42) for s in [-1,1]]+[proxy(0,2.918,0,1.524,.566,4.102)],
    "stair":[proxy(.636*s,.078*h,(2.5-i)*.342,1.272,.156*h,.342) for i in range(6) for s,h in [(-1,i+1),(1,12-i)]]+[proxy(0,.468,-1.59,2.544,.936,1.128)]
}
route=[(-2.514,0),(1.536,0)]
