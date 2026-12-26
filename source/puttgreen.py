"""Modular Mini Golf Greens. Two metre scenery modules."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("202337 324364 586886 83a4ae c68c58 eec689 ffe9b5 fffbed 145453 217960 38a868 84c762 b43241 ed503d ff9e24 ffd84c".split())
theme=["classic","sports","golf"]


title="Modular Mini Golf Greens"
category="structure"


def green(left=True,right=True):
    box(0,0,.044,2,2,.088,17)
    box(0,0,.104,2,2,.032,26)
    for s,rail in [(-1,left),(1,right)]:
        if rail:
            box(s*.938,0,.182,.124,2,.124,22)
            for i in range(4):
                box(s*.938,i*.5-.749,.246,.119,.242,.006,29)


def tee():
    green()
    box(0,-.937,.182,1.752,.126,.124,22)
    box(0,-.254,.123,.863,.512,.006,25)
    box(0,-.011,.128,.855,.031,.005,23)
    pot(0,-.264,.126,[(0,.039),(.037,.056),(.08,.031)],23,9)
    for x in (-.627,.627):
        pot(x,-.14,.12,[(0,.11),(.097,.081)],31,9)


def bend():
    green(right=False)
    box(.062,.938,.182,1.876,.124,.124,22)
    rod((-.876,.033,.183),(-.035,.878,.183),.078,29,8)
    for i in range(3):
        box(.079+.171*i,.111,.124,.076,.19,.008,23)


def straight():
    green()
    for y in (-.486,0,.486):
        for s in (-1,1):
            rod((s*.201,y-.073,.121),(0,y+.058,.121),.023,27,6)


def bridge():
    green()
    for i in range(-5,6):
        box(0,.156*i,.154+.037*(5-abs(i)),1.124,.161,.075,20+i%2)
    for x in (-.524,.524):
        box(x,0,.208,.079,1.042,.181,20)
        for y in (-.624,0,.624):
            box(x,y,.292,.091,.094,.344,28)
        rod((x,-.638,.46),(x,.638,.46),.033,29,7)


def slalom():
    green()
    for i in range(3):
        x,y=(-1)**i*.331,(i-1)*.531
        pot(x,y,.12,[(0,.224),(.157,.224),(.191,.198)],29,12)
        pot(x,y,.31,[(0,.143),(.014,.136)],31,12)


def cup():
    green()
    box(0,.941,.183,1.752,.118,.126,22)
    pot(0,.203,.12,[(0,.198),(.012,.198)],23,16)
    pot(0,.203,.132,[(0,.143),(.009,.143)],16,16)
    rod((0,.203,.134),(0,.203,1.286),.026,23,8)
    loft([[(0,y,.952),(.501,y,1.11),(0,y,1.272)] for y in (.219,.187)],29)


items={
    tee:("Tee mat","start markers",(2,.12,2),(0,1.81,0,0)),
    bend:("Banked dogleg","diagonal bank",(2,.12,2),(0,3.81,0,0)),
    straight:("Arrow straight","aim line",(2,.12,2),(2,3.81,0,-90)),
    bridge:("Hump bridge","arched boards",(2,.12,2),(-2,-2.213,0,-90)),
    slalom:("Bumper slalom","offset discs",(2,.12,2),(0,-2.213,0,-90)),
    cup:("Flag finish","cup marking",(2,.12,2),(2,-2.213,0,-90)),
}
route=[(-4.716,0),(4.731,0)]
