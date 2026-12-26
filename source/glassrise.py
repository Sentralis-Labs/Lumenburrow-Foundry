"""Modular Glass Office Tower. Opaque tinted glass on a four metre frontage."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
theme=["classic","office","tower"]
palette.extend("142438 263b4a 35596b 34738c 4795a6 79bdc5 a9deda e2f4e8 596469 909a99 c0c5b8 f3e3ca 944d32 c2804b f6b754 488868".split())
title="Modular Glass Office Tower"
category="structure"


def curtain():
    box(0,0,1.5,4,.194,3,17)
    for i in range(4):
        x=i-1.5
        box(x,-.111,1.662,.952,.083,2.318,19+i%2)
        box(x,-.112,.264,.952,.09,.41,18)
        box(x,-.158,2.54,.934,.018,.078,21)
    for z in (.044,2.956):
        box(0,-.13,z,4,.163,.088,25)


def corner():
    curtain()
    box(1.883,2.039,1.5,.168,3.922,3,17)
    for i in range(4):
        box(2-.035,i+.546,1.621,.07,.909,2.352,18+i%2)
    for z in (.044,2.956):
        box(1.921,2,z,.158,4,.088,25)


def shade():
    curtain()
    for x in (-1.796,1.796):
        box(x,-.311,2.389,.112,.568,.438,24)
    for i in range(4):
        box(0,-.28-i*.157,2.542-i*.047,4,.161,.094,26)


def door():
    for s in (-1,1):
        box(1.553*s,0,1.5,.894,.412,3,17)
        box(1.553*s,-.215,1.469,.746,.071,2.751,19)
        box(1.166*s,-.261,1.27,.095,.163,2.534,26)
    box(0,0,2.769,2.212,.412,.462,17)
    box(0,-.541,2.559,4,1.184,.169,24)
    box(0,-1.14,2.565,3.923,.033,.083,30)


def vents():
    box(0,0,1.5,4,.274,3,24)
    for s in (-1,1):
        box(s*.968,-.137,1.456,1.77,.082,2.391,16)
        for i in range(12):
            box(s*.968,-.199,.431+.185*i,1.743,.139,.114,25)
    box(0,-.135,2.841,4,.211,.218,26)


def parapet():
    box(0,0,.465,4,.419,.93,17)
    box(0,0,.939,4,.575,.127,26)
    for i in range(5):
        box(-1.6+i*.8,-.219,.462,.733,.063,.736,18)
    for x in (-1.687,1.687):
        pot(x,0,.972,[(0,.142),(.129,.137)],24,8)
        pot(x,0,1.098,[(0,.111),(.188,.091)],30,8)


items={
    curtain:("Curtain wall","tinted panes",(4,3,.244),(-4,2.353,0,0)),
    door:("Canopy entrance","open lobby",None,(0,2.353,0,0)),
    corner:("Glazed corner","right return",None,(4,2.353,0,0)),
    vents:("Service louvres","twin vents",(4,3,.349),(-4,-2.317,0,0)),
    shade:("Shaded bay","solar fins",(4,3,.238),(0,-2.317,0,0)),
    parapet:("Roof parapet","beacon caps",(4,1,.451),(4,-2.317,0,0)),
}
proxies={"door":[proxy(s*1.553,1.5,0,.894,3,.412) for s in (-1,1)]+[proxy(0,2.726,0,2.212,.548,.412)],
         "corner":[proxy(0,1.5,0,4,3,.224),proxy(1.903,1.5,-2.039,.194,3,3.922)]}
route=[(-6.419,0),(0,0),(0,-3.789),(0,0),(6.418,0)]
