"""Tiltvale. Striped tourney equipment."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["medieval","fantasy"]
title="Tiltvale   /   Lists"
palette.extend("402437 673749 943247 c83446 eb5b46 f69a5b f7ce74 fff1cb 192942 284a76 4375ae 6fb6ca".split())


def barrier():
    for s in (-1,1):
        box(0,.833*s,.093,.699,.19,.186,1)
        box(0,.833*s,.636,.172,.166,1.272,17)
        pot(0,.833*s,1.22,[(0,.138),(.147,.083),(.213,.023)],22,6)
    for j in range(8):
        box(0,(j-3.5)*.25,.983,.187,.25,.271,19 if j%2 else 23)
    box(0,0,.516,.109,2,.124,1)


def tent():
    for s in (-1,1):
        for t in (-1,1):
            box(1.092*s,.823*t,1.613,.087,.091,3.226,1)
        for j in range(7):
            box(1.092*s,(j-3)*.24,1.688,.054,.24,3.032,25+j%2)
    for j in range(10):
        x=j-5
        loft([[(a*k,b*k*.79,h) for a,b in [(x,-5),(x+1,-5),(x+1,5),(x,5)]]
              for h,k in [(3.162,.254),(4.385,.043)]],23 if j%2 else 25)
        box((j-4.5)*.254,-.984,3.059,.253,.049,.277,23 if j%2 else 25)
    pot(0,0,4.356,[(0,.159),(.456,.039)],22,6)


def lances():
    box(0,0,.114,1.224,.428,.228,1)
    for s in (-1,1):
        box(.531*s,0,.656,.113,.203,1.312,17)
    box(0,0,1.212,1.224,.172,.106,2)
    for j in range(4):
        x=.267*(j-1.5)
        pot(x,-.106,.226,[(0,.042),(.578,.042),(.716,.139),(.759,.124),(.852,.067),(2.56,.018)],19 if j%2 else 25,8)
        for i in range(3):
            pot(x,-.106,1.481+.242*i,[(0,.064-.006*i),(.114,.062-.006*i)],23,8)


def drum():
    for s in (-1,1):
        box(s*.648,0,.073,.22,.728,.146,1)
        box(s*.648,0,.754,.146,.191,1.508,17)
        rod((0,0,1.212),(.834*s,0,1.212),.071,22,8)
        rod((.066*s,0,1.212),(.512*s,0,1.212),.456,19 if s<0 else 25,10)
        for j in range(3 if s<0 else 2):
            box(s*.294,-.441,1.119+.092*j,.218,.033,.05,23)


def arch():
    for s in (-1,1):
        box(1.412*s,0,.12,.491,.616,.24,1)
        pot(1.412*s,0,.231,[(0,.133),(3.62,.108),(3.89,.027)],17,8)
        for j in range(4):
            pot(1.412*s,0,.452+j*.843,[(0,.145),(.29,.145)],22,8)
    box(0,0,3.631,3.38,.186,.17,1)
    for j in range(-4,5):
        x=j*.32
        loft([[(x+a*k,b,h) for a,b in [(-1,-.052),(1,-.052),(1,.052),(-1,.052)]]
              for h,k in [(3.092-.077*(j%2),.006),(3.614,.155)]],(19,23,25)[j%3])


def target():
    for s in (-1,1):
        box(.319*s,.071,.063,.16,.813,.126,1)
        rod((.319*s,0,.081),(0,0,1.794),.093,2)
    for i in range(5):
        rod((0,-.203-.031*i,1.328),(0,-.063,1.328),.647-.13*i,(22,19,23,25,22)[i],16)


items={
    barrier:("Striped tilt","divider joust",(.203,1.24,2),[(-1.352,j,0,0) for j in (-2,0,2)]),
    tent:("Riders pavilion","striped shelter",None,(.683,2.066,0,0)),
    lances:("Lance stand","weapons rack",(1.173,2.426,.362),(-2.47,.547,0,0)),
    drum:("Score drum","tally roller",(1.449,1.54,.753),(3.024,1.169,0,0)),
    arch:("Pennant arch","entry banner",None,(.683,-2.47,0,0)),
    target:("Five ring target","mark shield",(.876,1.814,.391),(2.969,-1.241,0,0)),
}
proxies={
    "tent":[proxy(s*1.092,1.613,0,.09,3.226,1.731) for s in (-1,1)]+[proxy(0,3.576,0,2.43,.828,1.92)],
    "arch":[proxy(s*1.412,1.824,0,.27,3.648,.243) for s in (-1,1)]+[proxy(0,3.339,0,3.18,.616,.173)],
}
route=[(.683,3.26),(.683,-3.416)]
