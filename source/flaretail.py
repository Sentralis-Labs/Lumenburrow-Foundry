"""Cartoon Racing Dragons. Static flight at the racecourse datum."""
from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","dragon","racing"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)


title="Cartoon Racing Dragons"
category="animal"


def racer(c,d,h,w,sweep,reach,nose,crest,tail):
    ball(0,0,.444,.352,c,8)
    ball(0,-.147,.377,.267,d,6)
    rod((0,-.131,.449),(0,-.48,h),.233,c,7)
    ball(0,-.485,h,.341,c,9)
    box(0,-.743-nose/2,h-.078,.437,nose+.211,.245,d)
    for s in (-1,1):
        ball(s*.164,-.769,h+.141,.117,23)
        ball(s*.182,-.859,h+.143,.069,16,5)
        box(.102*s,-.83-nose,h-.016,.061,.043,.038,16)
        rod((s*.166,.126,.324),(s*.274,.293,.107),.105,c,6)
        box(s*.274,.288,.065,.182,.248,.13,d)
        rod((s*.161,-.165,.435),(s*.258,-.486,.279),.099,c,6)
        ball(s*.248,-.497,.268,.118,d,5)
        def rib(x,y,z,width,r):
            return [(x*s,y+j*width,z+k*r*s) for j,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        loft([rib(.195,.069,.541,.159,.072),rib(w*.692,.055+sweep*.5,.704,.357,.066),
              rib(w,sweep,.704+reach,.053,.033)],d)
        rod((s*.19,-.074,.541),(s*w*.692,sweep*.5-.302,.721),.069,c,5)
        rod((s*w*.692,sweep*.5-.302,.721),(s*w,sweep-.033,.709+reach),.061,c,5)
        if crest=="horn":
            rod((s*.18,-.386,h+.173),(s*.301,-.176,h+.481),.079,22,5)
        if crest=="fin":
            rod((s*.194,-.449,h+.119),(s*.499,-.166,h+.213),.109,d,5)
    if crest=="mohawk":
        for j in range(4):
            pot(0,-.61+.109*j,h+.221,[(0,.113),(.366-j*.044,.018)],19,5)
    if crest=="sprout":
        for s in (-1,1):
            ball(s*.143,-.443,h+.356,.141,26)
        ball(0,-.467,h+.443,.119,22)
    if crest=="crown":
        pot(0,-.485,h+.25,[(0,.151),(.168,.205)],21,7)
        for i in (-1,0,1):
            ball(i*.148,-.504,h+.454,.078,22,5)
    if crest=="bolt":
        rod((0,-.623,h+.188),(0,-.861,h+.433),.088,25,5)
    rod((0,.128,.443),(.113,.666,.349),.146,c,6)
    rod((.113,.617,.345),(tail,1.064,.632),.094,c,6)
    if tail<0:
        ball(tail,1.059,.642,.145,d,5)
    else:
        pot(tail,1.065,.53,[(0,.053),(.128,.181),(.311,.022)],d,5)


def ember():
    racer(19,21,.694,1.057,.211,.331,.185,"horn",.21)


def tide():
    racer(28,27,.584,1.212,.411,-.139,.089,"fin",-.26)


def coal():
    racer(16,29,.709,.919,.157,.473,.222,"mohawk",.4)


def bud():
    racer(25,26,.606,.871,.533,.106,.056,"sprout",-.403)


def royal():
    racer(29,30,.788,1.079,.339,.058,.136,"crown",-.174)


def spark():
    racer(21,22,.527,1.283,.092,.283,.159,"bolt",.317)


items={
    ember:("Ember sprinter","twin horns",(.791,1.03,1.488),(-3.327,2.386,0,0)),
    tide:("Tide glider","side fins",(.841,.898,1.476),(0,2.386,0,0)),
    coal:("Coal streak","red mane",(.732,1.157,1.548),(3.327,2.386,0,0)),
    bud:("Spring bud","leaf crest",(.773,.96,1.466),(-3.327,-2.386,0,0)),
    royal:("Orchid royal","gold diadem",(.754,1.168,1.512),(0,-2.386,0,0)),
    spark:("Lemon bolt","single horn",(.756,.939,1.481),(3.327,-2.386,0,0)),
}
route=[(-5.279,0),(5.384,0)]
