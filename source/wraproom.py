"""Cheese Wrapping and Labeling Stations. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["mountain","dairy","cheese"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("352e32 614836 956b43 b68d60 f3c654 fcefc9 152a4c 305078 f0b04c 686b6d b5b6ad b14c37".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def wheel(x,y,z,r,c):
    pot(x,y,z,[(0,r*.909),(.026,r),(.161,r),(.188,r*.916)],c,12)

title = "Cheese Wrapping and Labeling Stations"

def roll():
    for s in sides:
        box(.626*s,0,.081,.211,.741,.162,I)
        box(.626*s,.103,.657,.134,.164,1.224,F)
        box(.626*s,-.144,.84,.111,.548,.086,H)
    rod((-.754,.106,1.183),(.754,.106,1.183),.077,H,8)
    rod((-.533,.106,1.183),(.533,.106,1.183),.262,W,12)
    box(0,-.16,.986,.994,.037,.399,W)
    box(0,-.265,.814,.996,.244,.035,W)
    box(0,-.387,.872,1.342,.068,.095,I)
    for i in range(-6,7):
        box(.095*i,-.393,.929,.045,.058,.056,B)


def fold():
    pot(0,0,0,[(0,.49),(.138,.452)],I,8)
    box(0,0,.481,.351,.381,.742,H)
    box(0,0,.883,1.416,1.212,.147,T)
    box(0,0,.967,.931,.894,.049,W)
    wheel(0,0,.98,.357,P)
    for i in range(4):
        a=pi*i/2
        loft([[(u*cos(a)-v*sin(a),u*sin(a)+v*cos(a),z)
              for u,v in [(x-w,-d),(x+w,-d),(x+w,d),(x-w,d)]]
              for x,w,d,z in [(.37,.053,.222,.966),(.489,.043,.131,1.297)]],W)
    stud(0,-.598,.89,.06)


def twine():
    pot(0,0,0,[(0,.359),(.196,.293)],F,8)
    box(0,0,.921,.147,.134,1.571,O)
    for z in (.375,1.023):
        rod((-.516,0,z+.212),(.516,0,z+.212),.061,I)
        for s in sides:
            x=.29*s
            rod((x-.146,0,z+.212),(x+.146,0,z+.212),.229,S,10)
            for i in range(5):
                a=x-.112+i*.046
                rod((a,0,z+.212),(a+.047,0,z+.212),.247,P if s>0 else W,10)


def knot():
    box(0,0,.346,.831,.782,.692,H)
    box(0,0,.713,.914,.884,.121,S)
    wheel(0,0,.764,.399,W)
    for s in sides:
        box(s*.513,0,.832,.108,.145,.386,T)
        box(s*.509,0,1.032,.123,.17,.052,I)
        rod((s*.513,0,.994),(0,0,.96),.024,F)
        bend([(0,0,.961),(.097*s,0,1.109),(.191*s,0,1.058),(0,0,.961)],.029,F)
    box(0,-.389,.496,.089,.046,.193,T)


def seal():
    pot(0,0,0,[(0,.497),(.091,.458),(.61,.277)],I,8)
    pot(0,0,.59,[(0,.363),(.119,.413)],F,10)
    pot(0,0,.704,[(0,.349),(.024,.35)],C,10)
    rod((0,0,.723),(.331,.16,1.154),.032,O)
    pot(.011,.011,.702,[(0,.105),(.066,.096)],C,8)
    rod((.226,.103,1.016),(.417,.206,1.277),.071,H,8)
    for i in (-1,0,1):
        box(.117*i,-.389,.267,.044,.124,.133,D)


def bands():
    box(0,0,.14,.901,.677,.28,S)
    for x,c in [(-.253,F),(0,C),(.253,P)]:
        box(x,0,.716,.092,.136,.946,O)
        for i in range(5):
            y=-.277+i*.099
            rod((x,y,.866),(x,y+.072,.866),.113,c,10)
        rod((x,-.312,.866),(x,.246,.866),.051,H,8)
        box(x,-.209,.618,.157,.046,.526,c)
        box(x,-.23,.467,.112,.026,.107,W)


def date():
    box(0,0,.413,.879,.443,.826,O)
    box(0,0,.847,1.067,.604,.12,H)
    for j in range(2):
        for i in range(5):
            x,y=(i-2)*.194,j*.258-.129
            box(x,y,.934,.174,.182,.066,I)
            pot(x,y,.956,[(0,.066),(.132,.063)],T,8)
            pot(x,y,1.074,[(0,.082),(.066,.088)],F if j else S,8)
            for n in range(i+1):
                box(x+(n-i/2)*.025,y,1.14,.012,.04,.013,W)
    box(0,-.231,.582,.623,.052,.139,F)
    stud(0,-.241,.583,.052)


def parcels():
    box(0,0,.126,1.451,1.141,.252,I)
    for j in range(3):
        for s in sides:
            x,z=.331*s,.385+.288*j
            box(x,0,z,.612,.843,.28,W)
            box(x,0,z,.086,.874,.291,F)
            box(x,-.426,z,.266,.041,.168,T)
            stud(x,-.439,z,.061)
    for s in sides:
        box(.681*s,0,.656,.064,1.018,.982,H)
    box(0,.429,1.164,1.412,.161,.117,O)


items = {
    roll: ("Cheese paper dispenser","roll",(1.332,1.304,.65),(-4.5,1.967,0,0)),
    fold: ("Open cloth folding board","wrapping",(1.343,1.124,1.142),(-1.5,1.967,0,0)),
    twine: ("Four reel cord tree","string",(.824,1.501,.585),(1.5,1.967,0,0)),
    knot: ("Wheel tying jig","parcel",(.981,.915,.861),(4.5,1.967,0,0)),
    seal: ("Sealing wax warmer","ladle",(.813,.733,.817),(-4.5,-1.967,0,0)),
    bands: ("Sleeve band dispenser","labels",(.773,1.126,.541),(-1.5,-1.967,0,0)),
    date: ("Batch marking blocks","date stamp",(.911,1.03,.517),(1.5,-1.967,0,0)),
    parcels: ("Tagged parcel cradle","stack",(1.404,1.105,1.014),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
