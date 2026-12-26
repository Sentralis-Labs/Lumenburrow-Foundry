from source.mesh import loft,pot,rod,box,faces,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8 4b3275 7650a1 ad76ce d8a3ef 6b973f a9ba52 d65b39 f6a55d".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


theme=["painted","crocus","saffron"]

title="Painted Saffron Crocus Farm"
category="structure"


def furrow():
    box(0,0,.069,2,2,.138,20)
    for s in (-1,1):
        box(s*.578,0,.177,.844,2,.078,21)
        box(s*.168,0,.181,.063,2,.081,22)
    box(0,0,.147,.294,2,.02,26)


def bloom(x,y,h):
    rod((x,y,.209),(x,y,h),.023,36,4)
    for j in range(5):
        a=2*pi*j/5
        rod((x,y,h-.011),(x+.112*cos(a),y+.112*sin(a),h+.173),.073,33+j%3,4)
    pot(x,y,h+.038,[(0,.041),(.176,.038)],30,5)
    for s in (-1,1):rod((x,y,.208),(x+s*.145,y+.091,h+.021),.028,37,4)


def rows():
    furrow()
    for j in range(4):
        for s in (-1,1):bloom(.561*s,(j-1.5)*.476,.389+.068*sin(j*s))


def buds():
    furrow()
    for s in (-1,1):
        for j in range(5):
            x,y=s*(.501+.128*(j%2)),(j-2)*.373
            for k in range(3):
                rod((x,y,.213),(x+.12*(k-1),y+.082*(k%2),.442+.051*cos(k)),.036,36+k%2,4)
            if j%2:paint(x,y,.401,[(0,.043),(.127,.097),(.231,.017)],[(32,33),(33,34)],6)


def weir():
    furrow()
    for x in (-.288,.288):
        box(x,0,.471,.103,.152,.592,20)
        box(x,0,.669,.139,.208,.084,27)
    box(0,0,.744,.815,.174,.084,21)
    box(0,0,.512,.482,.062,.331,22)
    pot(0,0,.626,[(0,.037),(.341,.037)],17,6)
    box(0,0,.965,.411,.063,.053,27)
    for y in (-.631,.631):
        for s in (-1,1):box(s*.597,y,.275,.788,.294,.119,18)


def bridge():
    furrow()
    for x in (-.609,.609):box(x,0,.273,.134,1.133,.114,20)
    for j in range(7):
        y=(j-3)*.151
        box(0,y,.367,1.773,.146,.079,21+j%2)
    for s in (-1,1):
        for x in (-.797,.797):box(x,s*.481,.626,.098,.106,.603,20)
        box(0,s*.481,.896,1.802,.107,.084,24)


def stool():
    for s in (-1,1):
        box(.292*s,0,.246,.101,.407,.492,21)
        box(.292*s,0,.053,.145,.491,.106,20)
    box(0,0,.239,.609,.085,.076,22)
    box(0,0,.494,.847,.588,.093,20)
    box(0,0,.588,.803,.543,.133,24)
    for j in range(3):box((j-1)*.15,0,.658,.043,.535,.022,27)


def basket():
    paint(0,0,0,[(0,.264),(.367,.42),(.433,.429)],[(21,22),(20,21)],10)
    for z in (.14,.273,.414):
        r=.281+.41*z
        pot(0,0,z,[(0,r),(.033,r+.01)],23,10)
    for i in range(9):
        a=i*pi/9
        rod((.403*cos(a),0,.397+.491*sin(a)),(.403*cos(a+pi/9),0,.397+.491*sin(a+pi/9)),.033,21,5)
    for i in range(12):
        a=i*pi/6
        paint(.276*cos(a),.276*sin(a),.411,[(0,.086),(.086,.109),(.159,.052)],[(33,34),(34,35)],5)
    pot(0,0,.418,[(0,.201),(.172,.118)],33,7)


items={
    rows:("Blooming crocus bed","flowers",(2,.216,2),(-2.836,2.371,0,0)),
    buds:("Emerging crocus shoots","shoots",(2,.216,2),(0,2.371,0,0)),
    weir:("Hand sluice bed","weir",None,(2.836,2.371,0,0)),
    bridge:("Picker footbridge","bridge",None,(-2.836,-2.371,0,0)),
    stool:("Striped picking stool","seat",(.822,.653,.558),(0,-2.371,0,0)),
    basket:("Full petal basket","basket",(.766,.559,.764),(2.836,-2.371,0,0)),
}
proxies={
    "weir":[proxy(0,.108,0,2,.216,2),proxy(0,.51,0,.766,.588,.182)],
    "bridge":[proxy(0,.108,0,2,.216,2),proxy(0,.311,0,1.774,.191,1.076)]+[proxy(0,.671,y,1.769,.532,.106) for y in (-.48,.48)],
}
route=[(-4.183,0),(4.189,0)]
