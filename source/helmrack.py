"""Realism Helmet Fitting Stations. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["realism","outfit","equipment"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("19212b 273543 855b37 b07d47 e69d38 e3ebe5 25414d 456a70 f8b43d 596675 9daab0 bd5228".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def shell(h):
    box(0,0,.064,1.126,.531,.128,D)
    box(0,.269,(h+.109)/2,1.161,.044,h-.133,O)
    for i in sides:
        box(.575*i,0,(h+.111)/2,.036,.583,h-.135,I)
    for z in (.142,h-.022):
        box(0,0,z,1.19,.61,.044,B)


def latch(x,z):
    box(x,-.313,z,.069,.025,.157,O)
    rod((x,-.318,z+.041),(x,-.337,z+.041),.017,B,8)
    box(x,-.338,z-.031,.021,.041,.053,P)


def card(x,z):
    box(x,-.313,z,.139,.022,.054,D)
    box(x,-.324,z,.118,.008,.039,W)


def door(x,z,w,h,c):
    box(x,-.279,z,w,.052,h,c)
    for i in sides:
        box(x-w*.5+.019,-.308,z+i*h*.324,.017,.024,.091,B)
    card(x,z+h*.357)
    latch(x+w*.5-.057,z)


def grille(x,z,w,n):
    for i in range(n):
        box(x,-.307,z+i*.033,w,.015,.016,D)



categories = {k:"furniture" for k in ("gauge","visors","block","strap")}


def helmet(x,y,z,c,n=10):
    pot(x,y,z,[(0,.151),(.094,.154),(.169,.114),(.206,.059)],c,n)
    pot(x,y,z+.014,[(0,.163),(.026,.164)],O,n)
    box(x,y-.093,z+.081,.238,.124,.083,D)
    box(x,y-.156,z+.097,.205,.014,.026,F)
    for i in sides:
        rod((x+i*.136,y,z+.076),(x+i*.162,y,z+.076),.027,B,6)


def stand(x,y,z,h):
    pot(x,y,z,[(0,.072),(.034,.067)],I,8)
    pot(x,y,z+.029,[(0,.026),(h,.028)],B,8)
    pot(x,y,z+h,[(0,.095),(.044,.102)],D,8)

title = "Realism Helmet Fitting Stations"

def mirror():
    box(0,0,.063,.851,.579,.126,D)
    box(0,.119,.981,.774,.246,1.783,I)
    box(0,.001,1.403,.731,.064,.879,O)
    box(0,-.032,1.405,.636,.021,.802,B)
    box(0,-.116,.925,.928,.757,.061,H)
    for i in sides:
        box(.364*i,-.039,1.405,.032,.051,.794,W)
    stand(-.181,-.251,.952,.182)
    helmet(-.181,-.251,1.164,P)


def pairs():
    shell(1.544)
    for j in range(2):
        z=.177+j*.433
        box(0,0,z,1.146,.559,.044,B)
        for i in sides:
            x=i*.279
            stand(x,-.079,z+.019,.111)
            helmet(x,-.079,z+.157,P if j else I,8)
    box(0,0,1.053,1.147,.572,.037,B)
    box(0,-.227,1.262,1.139,.071,.384,D)
    for i in sides:
        door(.279*i,1.262,.55,.353,S)


def gauge():
    box(0,0,.026,.463,.414,.052,S)
    stand(0,0,.048,.146)
    pot(0,0,.225,[(0,.093),(.097,.116),(.17,.091),(.199,.056)],H,10)
    pot(0,0,.301,[(0,.124),(.042,.123)],B,12)
    for i in range(-2,3):
        box(.043*i,-.119+.008*i*i,.321,.012,.024,.029,D)
    box(.169,0,.227,.036,.087,.398,O)
    box(.1,0,.432,.217,.084,.025,P)


def visors():
    for i in sides:
        box(.179*i,0,.216,.032,.354,.432,I)
    for j in range(4):
        z=.031+.104*j
        box(0,0,z,.367,.361,.025,D)
        loft([[(-.123,.105,z+h),(-.123,-.071,z+h),(-.076,-.145,z+h),(.076,-.145,z+h),(.123,-.071,z+h),(.123,.105,z+h)]
              for h in (.011,.072)],F if j%2 else S)
        for i in sides:
            box(.119*i,-.132,z+.043,.042,.083,.062,O)
        box(0,-.181,z,.097,.031,.024,W)


def block():
    pot(0,0,0,[(0,.233),(.052,.228)],D,10)
    pot(0,0,.051,[(0,.143),(.221,.062)],T,10)
    pot(0,0,.253,[(0,.062),(.087,.115),(.212,.094)],H,10)
    box(0,-.082,.326,.106,.081,.067,T)
    helmet(0,0,.387,C)


def strap():
    box(0,0,.032,.722,.381,.064,O)
    for i in sides:
        box(.283*i,0,.184,.062,.207,.312,I)
        rod((.302*i,0,.302),(.128*i,0,.302),.031,B,8)
        rod((.127*i,-.018,.308),(.061*i,-.113,.154),.023,D)
    box(0,-.112,.164,.158,.064,.048,H)
    box(.023,-.14,.164,.067,.023,.059,P)
    helmet(0,0,.254,I)


def carousel():
    pot(0,0,0,[(0,.367),(.111,.319)],D,10)
    pot(0,0,.096,[(0,.066),(1.641,.057)],I,10)
    for j in range(3):
        z=.451+j*.471
        pot(0,0,z,[(0,.458),(.041,.455)],S,10)
        for i in sides:
            helmet(.244*i,-.066,z+.038,B if j else C,8)
        box(0,-.418,z+.019,.091,.067,.059,P)


def drying():
    box(0,0,.066,1.143,.481,.132,D)
    box(0,.176,.917,1.077,.192,1.684,I)
    for x in (-.361,0,.361):
        for j in range(3):
            z=.389+.471*j
            box(x,-.011,z,.091,.276,.056,S)
            pot(x,-.111,z,[(0,.041),(.161,.043)],B,6)
            for t in (.07,.109,.148):
                pot(x,-.111,z+t,[(0,.052),(.019,.054)],O,6)
            if j==2 and x:
                helmet(x,-.111,z+.16,P)


items = {
    mirror: ("Helmet fitting mirror","mirror",(.928,1.873,.951),(-4.5,1.967,0,0)),
    pairs: ("Paired helmet issue locker","locker",(1.19,1.544,.653),(-1.5,1.967,0,0)),
    gauge: ("Head circumference gauge","sizing",(.46,.446,.414),(1.5,1.967,0,0)),
    visors: ("Replacement visor trays","visor",(.39,.432,.39),(4.5,1.967,0,0)),
    block: ("Turned fitting head block","fitting",(.466,.594,.46),(-4.5,-1.967,0,0)),
    strap: ("Chin strap fixture","strap",(.722,.468,.38),(-1.5,-1.967,0,0)),
    carousel: ("Three tier helmet carousel","carousel",(.914,1.737,.92),(1.5,-1.967,0,0)),
    drying: ("Helmet liner drying frame","drying",(1.14,1.76,.56),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]

from source.collision import box as proxy

proxies = {"mirror":[proxy(0,.935,.102,.926,1.87,.783)]}
