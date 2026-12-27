"""Ward laundry with sorting slings, a paddle drum and outdoor airers."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["medieval","infirmary","village"]
D, O, H, T, M, P, W, S, F, J, K, R, C, G, I, A = range(len(palette),len(palette)+16)
palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
sides = (-1,1)

title = "Infirmary Laundry and Drying Fixtures"


def sling():
    # The two suspended hampers separate dyed and pale linens.
    for x in (-.717,0,.717):
        box(x,0,.069,.161,.903,.138,O)
        box(x,0,.686,.082,.129,1.261,H)
        box(x,0,1.283,.106,.791,.096,T)
    box(0,.303,1.289,1.579,.107,.063,G)
    for x,c in [(-.357,F),(.357,K)]:
        pot(x,0,.296,[(0,.175),(.192,.344),(.581,.31),(.73,.219)],c,8)
        pot(x,0,.946,[(0,.277),(.097,.272)],S,8)
        for s in sides:
            for t in sides:
                rod((x+s*.152,t*.172,.97),(x+s*.363,t*.311,1.312),.028,P,6)
            box(x+.076*s,0,1.061,.132,.326,.124+.078*s,W if s>0 else J)


def drum():
    # An open paddle drum rests between low masonry races.
    for s in sides:
        box(.61*s,0,.084,.276,1.156,.168,O)
        box(.61*s,0,.401,.217,.372,.727,H)
        rod((.61*s,-.492,.112),(.61*s,0,.711),.064,T)
    rod((-.776,0,.739),(.862,0,.739),.089,G,8)
    for s in sides:
        x = s*.424
        rod((x-.063,0,.739),(x+.063,0,.739),.509,O,12)
        rod((x-.077,0,.739),(x+.077,0,.739),.404,T,12)
    for i in range(9):
        a = i*2*pi/11
        y,z = .411*sin(a),.739+.411*cos(a)
        rod((-.404,y,z),(.404,y,z),.112,H if i%2 else T,6)
    for s in sides:
        box(0,.17*s,.747,.613,.279,.422,J if s>0 else W)
    rod((.821,0,.74),(.821,.195,1.046),.044,S)
    rod((.816,.195,1.046),(1.12,.195,1.046),.056,H)


def steam():
    box(0,0,.225,1.141,.958,.45,M)
    box(0,-.486,.203,.638,.07,.298,D)
    for x in range(-2,3):
        box(.114*x,-.522,.208,.033,.041,.28,S)
    box(0,0,1.108,.998,.843,1.344,P)
    box(0,-.417,1.08,.769,.095,1.131,F)
    for z in (.616,1.513):
        box(0,-.476,z,.831,.053,.078,H)
    for i in range(4):
        box(0,-.468,1.106+i*.068,.551,.029,.034,S)
    rod((.27,-.438,.894),(.27,-.584,.894),.047,G)
    box(0,0,1.803,1.181,.982,.144,H)
    pot(0,0,1.85,[(0,.418),(.298,.161),(.607,.159)],T,8)
    pot(0,0,2.424,[(0,.227),(.106,.227)],G,8)


def tenter():
    # Tension lacing keeps the border flat without a clothesline.
    for s in sides:
        box(s*1.143,0,.078,.178,.884,.156,O)
        box(s*1.143,0,1.13,.114,.137,2.139,H)
        rod((s*1.143,-.381,.122),(s*1.143,0,.762),.045,T)
        for z in (.61,1.143,1.61):
            rod((s*1.132,0,z),(s*.916,0,z+.081),.023,G)
    for z in (.338,2.064):
        box(0,0,z,2.431,.096,.134,H)
    box(0,0,1.201,1.883,.054,1.398,W)
    for s in sides:
        box(0,-.023,1.201+.602*s,1.881,.022,.086,J)
        for i in range(-2,3):
            rod((i*.396,0,1.201+s*.682),(i*.396+.064,0,1.201+s*.862),.024,T)


def reel():
    # Wide strip wound from the lower feed spindle.
    for s in sides:
        box(.49*s,0,.067,.207,.988,.134,H)
        rod((s*.49,-.39,.081),(s*.49,0,1.221),.067,T)
        rod((s*.49,.39,.081),(s*.49,0,1.221),.067,T)
    for z,r,y in [(1.167,.277,0),(.408,.118,-.155)]:
        rod((-.637,y,z),(.631,y,z),.068,G)
        for s in sides:
            x = .361*s
            rod((x-.038,y,z),(x+.038,y,z),r+.072,S,10)
        rod((-.316,y,z),(.316,y,z),r,P,12)
    box(0,-.266,.754,.518,.034,.753,W)
    for x in (-.191,.191):
        box(x,-.282,.754,.032,.02,.752,F)


def crown():
    # Slatted towel wheel, with pairs of hanging hems along each axis.
    pot(0,0,0,[(0,.544),(.191,.438),(.3,.186)],H,8)
    pot(0,0,.228,[(0,.092),(1.973,.092)],O,8)
    pot(0,0,2.134,[(0,.158),(.093,.16),(.342,.036)],G,8)
    for s in sides:
        rod((0,0,1.962),(.931*s,0,1.962),.06,T)
        rod((0,0,1.783),(0,.931*s,1.783),.06,T)
        for y,c,h in [(-.072,J,1.176),(.072,F,.781)]:
            box(.571*s,y,2-h/2,.528,.062,h,c)
            box(.571*s,y,2.054-h,.536,.071,.071,K)
            box(y,.557*s,1.838-h/2,.064,.464,h-.096,P)
        box(.571*s,0,2.02,.528,.192,.065,J)
        box(0,.557*s,1.847,.193,.465,.073,P)


def boots():
    box(0,0,.081,1.624,.746,.162,H)
    for i in range(5):
        x = (i-2)*.309
        h = .816+.191*(i%2)
        rod((x,0,.132),(x,0,h),.055,G)
        if i<4:
            pot(x,0,h-.478,[(0,.123),(.087,.128),(.365,.082),(.525,.102)],F if i<2 else O,8)
            box(x,-.091,h,.192,.337,.154,T)
            box(x,-.102,h+.101,.206,.367,.066,D)
            pot(x,0,h-.423,[(0,.136),(.049,.132)],M,8)
    for s in sides:
        box(0,s*.343,.163,1.68,.084,.133,S)


def bundles():
    # Low dispatch sled loaded with bound, folded sheets.
    for s in sides:
        box(0,s*.331,.076,1.746,.136,.152,O)
        rod((.818,s*.331,.061),(1.074,s*.331,.314),.059,H)
    box(0,0,.19,1.638,.881,.101,T)
    rod((1.061,-.417,.301),(1.061,.417,.301),.049,G)
    for x,n in [(-.393,5),(.367,3)]:
        for j in range(n):
            box(x,.019*(j%2),.296+.111*j,.664,.732,.117,W if j%2 else J)
        for s in sides:
            box(x+.19*s,0,.229+.055*n,.065,.811,.045+.11*n,F)
    rod((-.801,-.371,.215),(-.801,-.371,1.259),.041,H)
    box(-.642,-.371,1.122,.31,.029,.229,R)


items = {
    sling: ("Sorting slings","laundry collection",(1.55,1.308,.792),(-4.5,1.967,0,0)),
    drum: ("Open paddle drum","crank wash",(1.474,1.219,1.018),(-1.5,1.967,0,0)),
    steam: ("Steaming cupboard","hood furnace",(1.079,2.102,.953),(1.5,1.967,0,0)),
    tenter: ("Sheet tenter frame","stretch",(2.403,2.151,.283),(4.5,1.967,0,0)),
    reel: ("Bandage winding reel","strip feed",(1.06,1.431,.782),(-4.5,-1.967,0,0)),
    crown: ("Courtyard towel wheel","airing",(1.542,2.119,1.554),(-1.5,-1.967,0,0)),
    boots: ("Inverted boot dryers","pegs",(1.595,1.018,.594),(1.5,-1.967,0,0)),
    bundles: ("Fresh linen sled","bundled laundry",(1.747,.814,.883),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
