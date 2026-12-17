"""Zincroft. Old city rooftops in blue zinc and limestone."""
title="Zincroft   /   Roof district"
from source.mesh import box,rod,pot,palette,loft
from source.collision import box as proxy
palette.extend("252333 34334b 4b5069 637996 90b1b9 985034 d18958 f1c886 ffe8b6 256465 3c998c 8ccfc2 733833 c35334".split())
category="structure"
theme=["urban","historic"]


def panel(x,w,y,z,d,h,t,c):
    ring=[(y,z),(y+d,z+h),(y+d,z+h+t),(y,z+t)]
    loft([[(u,v,b) for v,b in ring] for u in [x-w/2,x+w/2]],c)


def bay():
    for j in range(9):
        y=j*.12
        for i in range(6):
            panel((i-2.5)*.5,.5,y,y*2,.12,.24,.142,17+(i+j//2)%2)
    for i in range(5):
        panel(i*.5-1,.038,0,.115,1.08,2.16,.089,19)
    for i in range(6):
        panel((i-2.5)*.5,.5,1.08,2.16,1.84,.46,.142,18+i%2)
    box(0,.012,.071,3,.19,.142,20)
    box(0,1.067,2.262,3,.16,.129,25)


def dormer():
    box(0,.292,.097,1.419,.718,.194,23)
    for s in [-1,1]:
        x=s*.531
        box(x,.478,.676,.141,.932,1.343,22)
        box(x,.003,.746,.086,.076,1.131,24)
        box(x,-.034,1.326,.244,.261,.133,23)
        rod((s*.763,-.114,1.411),(0,-.114,1.961),.087,24)
    box(0,.037,.746,.921,.087,1.149,16)
    for x in [-.213,.213]:
        for j in range(3):
            box(x,-.023,.376+.359*j,.381,.052,.319,26+j%2)
    loft([[(x,y,z) for x,z in [(-.738,1.353),(0,1.921),(.738,1.353)]] for y in [-.075,1.062]],21)
    rod((0,-.132,1.571),(0,-.063,1.571),.142,23,12)
    rod((0,-.146,1.571),(0,-.128,1.571),.081,25,10)


def light():
    panel(0,1.31,0,0,1.36,.34,.147,16)
    for i in range(3):
        for j in range(2):
            panel((i-1)*.408,.361,.051+j*.655,.151+(.051+j*.655)*.25,.596,.149,.041,26+(i+j)%2)
    for s in [-1,1]:
        panel(.652*s,.073,0,.129,1.36,.34,.139,25)
    box(0,.026,.145,1.38,.091,.146,20)
    box(0,1.34,.477,1.38,.099,.153,20)

def walk():
    for i in range(7):
        box(0,(i-3)*.142,.141,3,.126,.081,19)
    for x in [-1.355,0,1.355]:
        box(x,0,.059,.105,1.042,.118,16)
        box(x,.489,.594,.064,.064,1.081,17)
        pot(x,.489,1.134,[(0,.069),(.119,.029)],23,7)
    for z in [.511,1.095]:
        box(0,.489,z,3,.073,.071,25)


def flues():
    box(0,0,.546,1.362,.681,1.092,28)
    for j in range(7):
        box(0,0,.111+j*.151,1.384,.698,.021,22)
    box(0,0,1.135,1.501,.804,.148,23)
    for i in range(3):
        h=.504+.191*(i%2)
        x=(i-1)*.477
        pot(x,0,1.207,[(0,.216),(.14,.152),(h,.146),(h+.04,.186),(h+.149,.189)],29,10)
        pot(x,0,1.355+h,[(0,.128),(.006,.129)],16,10)


def hopper():
    pot(0,0,0,[(0,.141),(.041,.148),(.083,.103),(1.099,.103),(1.354,.336),(1.722,.353)],25,8)
    for z in [.431,.983]:
        pot(0,0,z,[(0,.132),(.065,.132)],22,8)
        box(0,.209,z+.023,.073,.316,.061,17)
    pot(0,0,1.69,[(0,.386),(.112,.391)],26,8)
    pot(0,0,1.801,[(0,.331),(.014,.33)],16,8)
    for j in range(-2,3):
        box(.112*j,0,1.826,.034,.651-.081*abs(j),.028,19)
    rod((0,-.351,1.534),(0,-.389,1.534),.109,23,6)


items={
    bay:("Mansard bay","steep pitch",None,[(x,0,1.601,0) for x in [-3,0,3]]),
    dormer:("Gable dormer","attic window",None,[(x,.018,1.929,0) for x in [-3,0,3]]),
    light:("Zinc skylight","glazed slope",None,(0,1.266,3.9495,0)),
    walk:("Ridge catwalk","rail deck",None,[(x,3.394,4.182,0) for x in [-3,0,3]]),
    flues:("Stacked pots","chimney brick",(1.344,1.424,.679),(2.974,2.02,3.97,0)),
    hopper:("Rain hopper","downpipe copper",None,(-4.067,-.368,0,0)),
}
proxies={"walk":[proxy(0,.09,0,3,.18,.99),proxy(0,.622,-.482,3,.876,.079)]}
route_height=5.272
route=[(-3.81,-3.394),(3.81,-3.394)]
