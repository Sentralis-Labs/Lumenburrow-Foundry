from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


from source.collision import box as proxy
title="Painted Treetop Outposts"
theme=["painted","treetop","research"]
category="structure"


def deck():
    paint(0,0,0,[(0,.697),(.289,.477),(1.862,.357)],[[20,21],[21,20,21]],10)
    for s in (-1,1):
        for t in (-1,1):
            rod((s*.209,t*.166,.887),(s*1.284,t*.952,1.892),.112,21,7)
    box(0,0,1.885,3,2.6,.19,20)
    for j in range(13):
        box(0,(j-6)*.2,1.967,3,.193,.066,21 if j%3 else 22)
    for x in (-1.383,0,1.383):
        box(x,-1.212,2.47,.125,.129,.961,20)
        box(x,-1.212,2.911,.156,.168,.111,27)
    for h in (2.421,2.911):
        box(0,-1.212,h,3,.113,.078,22)


def scope():
    deck()
    for x in (-.65,.65):
        rod((x,.822,1.987),(0,.822,3.308),.079,21,8)
    rod((0,.411,3.121),(0,1.528,3.661),.155,24,10)
    rod((0,1.34,3.57),(0,1.566,3.678),.204,27,10)
    rod((0,.348,3.09),(0,.521,3.174),.107,17,9)


def herbarium():
    deck()
    box(0,.858,2.504,2.588,.61,1.033,20)
    for i in range(-2,3):
        x=i*.499
        for j in range(3):
            box(x,.536,2.192+j*.316,.454,.087,.282,22)
            box(x,.474,2.192+j*.316,.129,.061,.061,27)
        pot(x,.847,3,[(0,.138),(.231,.191)],29,7)
        for s in (-1,1):
            rod((x,.847,3.197),(x+s*.16,.795,3.6+.059*s*i),.081,25+s,6)


def beacon():
    deck()
    pot(0,.824,2,[(0,.426),(.37,.219),(2.262,.112)],20,8)
    for i in range(3):
        paint(0,.824,3.088+i*.431,[(0,.22),(.134,.328),(.359,.239),(.421,.19)],[[29],[27,23],[29]])
    pot(0,.824,4.311,[(0,.401),(.316,.055)],24,9)


def awning():
    deck()
    for x in (-1.183,1.183):
        box(x,.837,3.166,.182,.212,2.349,20)
        rod((x,.825,4.161),(x,-.497,4.372),.077,21,7)
    for i in range(-4,5):
        box(i*.33,.114,4.412,.33,2.305,.145,24+i%2)
        box(i*.33,-1.002,4.316,.33,.081,.211,27 if i%2 else 26)


def radio():
    deck()
    box(0,.801,2.431,1.816,.793,.899,21)
    box(0,.768,2.821,2.042,.876,.131,23)
    box(-.233,.793,3.179,1.078,.642,.613,17)
    box(-.367,.471,3.203,.653,.056,.394,26)
    for i in range(4):
        box(.172,.437,3.038+.091*i,.132,.084,.04,27)
    rod((-.573,.893,3.423),(-1.164,.873,4.621),.032,19,7)
    box(.645,.766,3.081,.342,.413,.456,16)
    for i in range(4):
        box(.645,.551,2.97+i*.074,.285,.044,.034,18)


def cistern():
    deck()
    for s in (-1,1):
        paint(s*.651,.829,2,[(0,.401),(.203,.46),(1.397,.46),(1.621,.314)],[[17],[24,25],[26]],10)
        for h in (2.227,3.311):
            pot(s*.651,.829,h,[(0,.482),(.086,.482)],27,10)
        pot(s*.651,.829,3.591,[(0,.152),(.245,.502)],19,10)
    box(0,.755,2.624,.575,.164,.166,17)


items={
    scope:("Canopy telescope","optics",None,(-3,2.66,0,0)),
    herbarium:("Herbarium","seed drawers",None,(0,2.66,0,0)),
    beacon:("Signal lanterns","stacked lamps",None,(3,2.66,0,0)),
    awning:("Striped shelter","awning",None,(-3,-2.66,0,0)),
    radio:("Field radio","antenna",None,(0,-2.66,0,0)),
    cistern:("Rain harvesters","water tanks",None,(3,-2.66,0,0)),
}
proxies={fn.__name__:[
    proxy(0,1.895,0,3,.21,2.6),proxy(0,.895,0,1.23,1.79,1.23),
    proxy(0,2.485,1.212,3,.97,.149),
] for fn in items}
for fn,w,h,d in [(scope,1.437,1.856,1.02),(herbarium,2.61,1.591,.749),(beacon,.788,2.595,.83),(radio,2.055,1.503,.913),(cistern,2.292,1.842,1.006)]:
    proxies[fn.__name__].append(proxy(0,2+h/2,-.824,w,h,d))
proxies["awning"]+=[proxy(s*1.183,3.17,-.837,.182,2.34,.212) for s in (-1,1)]+[proxy(0,4.412,-.114,2.97,.145,2.305)]
route=[(-5.827,0),(5.84,0)]
