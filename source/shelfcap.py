"""Natural wood decay details built as small, freestanding ground clusters."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "vegetation"
theme = ["forest","decay","habitat"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("2c1d23 523035 853d31 b55835 d97d3f e8a254 f2ce91 113832 236554 45846b 78b693 b8c767".split())
sides = (-1,1)

title = "Shelf Fungi and Rotting Wood Flora"


def fan(x,y,z,w,d,h,c):
    arc=[(-1,.181),(-.926,-.42),(-.473,-.867),(.153,-1),(.814,-.622),(.994,.014),(.437,.266)]
    loft([[(x+a*w*r,y+b*d*r,z+h*t) for a,b in arc]
          for t,r in [(0,.659),(.421,1),(1,.713)]],c)


def tail():
    # Nesting ochre bands on scalloped fans.
    box(0,.261,.193,1.37,.413,.386,D)
    for i in range(3):
        x=(i-1)*.444
        z=.073+.137*i
        fan(x,.116,z,.476,.604,.146,W)
        fan(x,.116,z+.055,.431,.545,.163,C)
        pot(x,-.021,z+.17,[(0,.189),(.097,.171)],H,4)


def hoof():
    pot(0,.231,0,[(0,.369),(.892,.316)],H,7)
    for i in range(3):
        r=.676-i*.117
        fan(0,.043,.149+i*.191,r,r,.316,[R,C,O][i])
        fan(0,.047,.131+i*.191,r+.008,r+.016,.096,W)
    pot(0,.135,.751,[(0,.273),(.24,.131)],I,6)


def teeth():
    # Staggered teeth beneath a pale bracket.
    box(0,.196,.506,.891,.366,1.012,H)
    fan(0,.039,.714,.791,.701,.333,M)
    for i in range(7):
        x=(i-3)*.168
        y=.62*x*x-.433
        h=.531-.171*cos(1.764*i)
        pot(x,y,.87-h,[(0,.019),(h,.074)],W,5)
    fan(0,.101,1.018,.471,.421,.103,K)


def ears():
    box(0,.11,.236,1.54,.319,.472,D)
    for i in range(4):
        x=(i-1.5)*.359
        z=.297+.117*sin(i*4.011)
        rod((x,.151,z),(x,-.192,z+.121),.208,C,8)
        rod((x,-.136,z+.109),(x,-.219,z+.136),.141,R,7)
        rod((x,-.197,z+.086),(x,-.283,z+.112),.081,H,4)


def cups():
    pot(0,0,0,[(0,.643),(.119,.519)],D,8)
    for i in range(5):
        a=i*2.4
        x,y=.371*cos(a),.373*sin(a)
        z=.291+.106*sin(i)
        pot(x,y,.081,[(0,.063),(z-.151,.086),(z,.253)],C,5)
        pot(x,y,.067+z,[(0,.198),(.05,.156)],H,6)


def coral():
    pot(0,0,0,[(0,.411),(.194,.347)],S,6)
    for i in range(4):
        a=i*2.4
        x,y=.343*cos(a),.343*sin(a)
        z=.412+.099*i
        rod((0,0,.099),(x,y,z),.094,M)
        for s in sides:
            u=x-.148*s*sin(a)
            v=y+.148*s*cos(a)
            rod((x,y,z-.044),(u,v,z+.245),.069,O)
            pot(u,v,z+.206,[(0,.078),(.196,.031)],W,4)


def moss():
    # Scattered capsules stand above a verdigris mound.
    pot(0,0,0,[(0,.752),(.172,.668)],H,7)
    for i in range(6):
        a=i*2.416
        x,y=.404*cos(a),.39*sin(a)
        pot(x,y,.102,[(0,.248),(.218,.312),(.322,.114)],T if i%2 else S,4)
        rod((x,y,.323),(x+.057,y,.647+.04*i),.026,O,3)
        pot(x+.057,y,.623+.04*i,[(0,.091),(.133,.061)],K,4)


def liver():
    # Forked thallus mat hugging split wood.
    box(0,0,.091,1.61,.758,.182,H)
    for i in range(4):
        x=(i-1.5)*.374
        pot(x,.044,.121,[(0,.174),(.141,.183)],S,6)
        for s in sides:
            rod((x,-.089,.241),(x+.103*s,-.388,.339+.039*(i%2)),.077,I,4)
            pot(x+.103*s,-.391,.31+.039*(i%2),[(0,.078),(.091,.086)],K if i%2 else T,4)


items = {
    tail: ("Banded turkey tails","fans",None,(-3.6,1.42,0,0)),
    hoof: ("Hoof bracket","conk",None,(-1.2,1.42,0,0)),
    teeth: ("Hanging tooth shelf","spines",None,(1.2,1.42,0,0)),
    ears: ("Rust jelly ears","cups",None,(3.6,1.42,0,0)),
    cups: ("Scarlet cup colony","bowls",None,(-3.6,-1.42,0,0)),
    coral: ("Ivory coral fungus","forks",None,(-1.2,-1.42,0,0)),
    moss: ("Moss capsule mound","spores",None,(1.2,-1.42,0,0)),
    liver: ("Forked liverwort mat","thallus",None,(3.6,-1.42,0,0)),
}
route = [(-4.8,0),(4.8,0)]
