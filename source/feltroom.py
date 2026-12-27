from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("2e2434 582f32 81402a a95737 cc7541 e19e53 efc578 ffe5b4 122f5a 22518c 487abc 8a1e2b ad352e d84932 e18b22 fff1d9".split())
category="structure"
theme=["painted","felt","caravan"]


title="Painted Felt Room Furnishings"


def band(x,y,z,w,c,n=6):
    box(x,y,z,w,.083,.216,c)
    for i in range(n):
        X=x+w*((i+.5)/n-.5)
        rod((X,y-.068,z),(X,y-.021,z),min(.127,w/n*.47),23 if i%2 else 30,4)


def rail():
    for x in (-1.092,1.092):
        box(x,0,.073,.197,.791,.146,17)
        pot(x,0,.067,[(0,.086),(1.933,.074),(2.107,.126)],18,6)
    box(0,0,2.022,2.391,.131,.127,20)


def fringe():
    rail()
    box(0,0,1.157,2.024,.078,1.746,21)
    for z in (.424,1.823):
        band(0,-.071,z,2.037,24)
    for i in range(10):
        box((i-4.5)*.197,0,.236,.147,.082,.204,28)
    rod((0,-.059,1.129),(0,-.006,1.129),.417,29,8)


def slit():
    rail()
    for s in (-1,1):
        x=s*.598
        box(x,0,1.159,.968,.076,1.788,28)
        band(x,-.071,.414,.962,25,3)
        box(x,-.057,1.282,.146,.078,1.352,23)
    band(0,-.073,1.948,2.326,24)


def pocket():
    rail()
    box(0,0,1.168,2.077,.092,1.793,23)
    for i in range(3):
        for x in (-.652,0,.652):
            z=.518+i*.474
            box(x,-.159,z,.593,.237,.376,25 if i%2 else 28)
            band(x,-.286,z+.089,.614,18,2)


def cradle():
    for x in (-.761,.761):
        pot(x,0,0,[(0,.338),(.143,.29),(.261,.109),(.965,.107)],18,6)
    rod((-.956,0,.835),(.96,0,.835),.078,17,8)
    for x in (-.601,.601):
        for s in (-1,1):
            rod((x,0,.839),(x,s*.392,.533),.051,20)
    box(0,0,.461,1.296,.822,.249,23)
    band(0,-.44,.493,1.361,28)


def bolster():
    box(0,0,.251,2.313,1.032,.502,24)
    band(0,-.546,.319,2.281,29,8)
    for x in (-.976,.976):
        rod((x,-.488,.681),(x,.487,.681),.216,21,10)
    box(0,0,.552,1.618,.933,.131,23)


def pouf():
    pot(0,0,0,[(0,.613),(.276,.732),(.487,.632)],28,8)
    pot(0,0,.448,[(0,.676),(.116,.581)],23,8)
    for i in range(8):
        a=tau*i/8
        rod((0,0,.568),(.52*cos(a),.52*sin(a),.568),.086,24 if i%2 else 29)


def trunk():
    box(0,0,.329,1.581,.887,.658,18)
    rod((-.789,0,.643),(.79,0,.643),.443,28,10)
    band(0,-.463,.372,1.572,24,5)
    for x in (-.514,.514):
        rod((x-.072,0,.653),(x+.071,0,.653),.476,20,10)


def rolls():
    box(0,0,.123,1.842,.947,.246,17)
    band(0,-.479,.146,1.843,24)
    for i in range(5):
        x=(i-2)*.331
        h=1.538-.183*(i%3)
        pot(x,0,.221,[(0,.157),(h,.156)],(21,28,25)[i%3],8)
        for z in (.457,1.041):
            pot(x,0,z,[(0,.168),(.113,.168)],23,8)


items={
    fringe:("Sun fringe partition","tassels",(2.232,2.061,.476),(-4.5,1.8,0,0)),
    slit:("Split felt divider","panel",(2.233,2.061,.462),(-1.5,1.8,0,0)),
    pocket:("Hanging pocket wall","cloth",(2.211,2.073,.651),(1.5,1.8,0,0)),
    rolls:("Bound felt stand","bolts",(1.799,1.54,.814),(4.5,1.8,0,0)),
    bolster:("Bolster settle","rolled arms",(2.231,.742,.963),(-4.5,-1.8,0,0)),
    cradle:("Suspended felt crib","slings",(1.842,.849,.747),(-1.5,-1.8,0,0)),
    trunk:("Felt travel coffer","curved lid",(1.526,.912,.872),(1.5,-1.8,0,0)),
    pouf:("Sunray floor cushion","round",(1.184,.558,1.159),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
