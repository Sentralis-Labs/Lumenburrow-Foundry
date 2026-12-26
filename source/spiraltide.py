from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","beach","shell"]


palette.extend("166777 36a8b4 7adace c6f6da f2a184 c96878 79345b 201634".split())


def pebble(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,r*.428),(.817*h,r),(1.525*h,.842*r),(2*h,.333*r)],c,n)


def swirl(x,y,z,r,c):
    rod((x,y+.31*r,z),(x,y-.33*r,z),r,c,12)
    for k in range(20):
        def point(j):
            a=j*.531
            d=r*(.92-.04*j)
            return x+d*cos(a),y-.335*r,z+d*sin(a)
        rod(point(k),point(k+1),r*(.11-.002*k),23,5)

title="Stylized Shell Beach"
category="structure"


def sand(w,d,h):
    for a,b,c,u,v in [(0,.718,21,.917,1),(.698,1,22,.99,.845)]:
        loft([[(w*r*cos(k*pi/6),d*r*sin(k*pi/6),h*t) for k in range(12)] for t,r in ((a,u),(b,v))],c)


def scallop():
    sand(1.121,.743,.217)
    for j in range(-4,5):
        a=.274*j
        p=(.923*sin(a),.047+.198*cos(a),.242+.932*cos(a))
        rod((0,-.125,.149),p,.152,36 if j%2 else 30,8)
        pebble(*p,.157,.174,31 if j%2 else 36)
    pebble(0,-.338,.353,.236,.224,23,10)


def spiral():
    sand(.956,.674,.174)
    swirl(.164,.114,.785,.676,37)
    for x in (-.564,-.325,-.099):
        pebble(x,-.174,.239,.207,.131,36 if x<-.37 else 20)


def glass():
    sand(.883,.683,.196)
    for j in range(9):
        a=j*2.42
        d=.23+.047*j
        h=1.185-.107*j
        x,y=d*cos(a),.741*d*sin(a)
        loft([[(x+.121*t*cos(a)+r*cos(k*pi/3),y+.132*t*sin(a)+r*sin(k*pi/3),.139+t*h) for k in range(6)]
              for t,r in [(0,.177),(.753,.146),(1,.038)]],32+j%4)
        pebble(x,y,.209,.181,.116,23)


def stacks():
    sand(1.19,.817,.242)
    for x,y,w,h in [(-.544,.104,.461,1.187),(.23,.213,.531,1.735),(.62,-.255,.349,.656)]:
        for j in range(5):
            r=w*(1-.105*j+.074*(j%2))
            pot(x+j*.022,y,.184+.191*h*j,[(0,.941*r),(.149*h,r),(.208*h,r*.863)],[17,18,19,20,22][j],7)
    for k in range(5):pebble(-.543+.196*k,-.398,.264,.156,.112,36+k%2)


def conch():
    sand(.913,.717,.171)
    for k in range(6):
        r=.437-.061*k
        x=-.226+.169*k
        h=.509+.114*k
        pebble(x,0,h,r,r,36 if k%2 else 23,10)
        for s in (-1,1):rod((x,s*r*.66,h),(x-.116,s*r*1.196,h+.117),.061,37,5)
    rod((-.252,-.176,.428),(-.297,-.527,.351),.294,31,10)
    rod((-.297,-.51,.351),(-.303,-.564,.346),.229,38,10)


def atoll():
    sand(1.233,.948,.232)
    pot(0,0,.214,[(0,.699),(.037,.698)],33,12)
    for k in range(12):
        a=k*pi/6
        pebble(.857*cos(a),.677*sin(a),.258,.255,.137+(k%3)*.067,18+k%3,7)
    for k in range(3):pebble(.317*cos(2*k),.352*sin(2*k),.251,.108,.086,35,6)


items={
    scallop:("Pearl scallop","shell",(1.573,1.091,.918),(-3,2.388,0,0)),
    spiral:("Spiral fossil","fossil",(1.374,1.253,.743),(0,2.388,0,0)),
    glass:("Sea glass cluster","glass",(1.19,.895,1.001),(3,2.388,0,0)),
    stacks:("Ochre sea stacks","cliffs",(1.838,1.493,1.232),(-3,-2.388,0,0)),
    conch:("Spined conch","conch",(1.346,.954,1.002),(0,-2.388,0,0)),
    atoll:("Turquoise tide pool","pool",(2.175,.421,1.647),(3,-2.388,0,0)),
}
route=[(-5.28,0),(5.28,0)]
