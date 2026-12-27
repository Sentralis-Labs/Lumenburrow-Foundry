"""Fare Review and Ticket Control. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["public","transit","passenger"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("202934 364454 526375 98a4ac f3ce6c efead9 156366 229b9a fbb935 636d74 b3bfc1 b95847".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)

title = "Fare Review and Ticket Control"

def review():
    box(0,.238,.634,.212,.113,1.268,I)
    pot(0,.168,.014,[(0,.435),(.127,.367)],D,8)
    box(0,0,.044,.611,.638,.088,I)
    box(0,0,1.193,.814,.721,.177,F)
    box(0,0,1.304,.698,.492,.063,D)
    box(.114,-.131,1.346,.316,.156,.024,W)
    bend([(-.303,.176,1.332),(-.303,.176,1.661),(0,.176,1.738)],.045,B)
    box(.048,.029,1.723,.267,.386,.148,I)
    box(.066,-.116,1.642,.193,.091,.041,G)


def zones():
    box(0,0,.087,1.312,.527,.174,D)
    box(0,0,1.13,.191,.127,2.152,I)
    box(0,0,1.511,1.838,.141,1.477,B)
    for i in range(5):
        for j in range(5):
            x,z=.287*(i-2),1.512+.228*(j-2)
            box(x,-.081,z,.273,.071,.211,(S,F,T,P,G)[abs(j-i)])
            for n in range(abs(j-i)+1):
                box(x+(n-abs(j-i)*.5)*.04,-.126,z,.021,.026,.069,W)


def tester():
    box(0,0,.453,.45,.425,.906,I)
    box(0,-.073,.982,.595,.633,.164,D)
    box(0,-.186,1.079,.387,.312,.057,G)
    box(-.038,-.229,1.121,.257,.169,.036,W)
    box(0,.126,1.326,.598,.271,.596,F)
    box(0,0,1.417,.488,.053,.267,D)
    for s in sides:
        box(.127*s,-.032,1.422,.158,.039,.166,C if s<0 else W)
    box(0,0,.085,.597,.645,.17,S)


def compare():
    for s in sides:
        x=.491*s
        box(x,0,.092,.191,.524,.184,D)
        box(x,0,.671,.117,.091,1.222,B)
        box(.327*s,0,1.193,.644,.208,.836,S if s<0 else F)
        for i in range(3):
            z=.984+i*.226
            box(.327*s,-.108,z,.484,.068,.201,W)
            box(.327*s,-.153,z,.431,.028,.064,G if s<0 else D)
    box(0,0,1.629,1.374,.199,.091,I)
    box(0,-.098,1.244,.072,.055,.726,B)


def tray():
    box(0,0,.432,.772,.628,.864,S)
    box(0,0,.878,.911,.754,.098,B)
    for i in range(-2,3):
        x=i*.161
        box(x,0,1.037,.151,.529,.23,D)
        for j in range(5):
            box(x,(j-2)*.091,1.153+.032*j,.139,.039,.303,G if (j+i)%3 else W)
        box(x,-.266,1.033,.121,.041,.081,F)


def refund():
    box(0,0,.654,.951,.707,1.308,F)
    for i in range(3):
        z=.243+.411*i
        y=-.301 if i!=1 else -.541
        box(0,y,z,.848,.548,.283,I)
        box(0,y-.27,z,.842,.051,.309,D)
        box(0,y-.31,z,.373,.074,.076,B)
    for i in range(-2,3):
        x=.147*i
        pot(x,-.694,.787,[(0,.052),(.101-.026*abs(i),.054)],P if i%2 else T,10)
    box(0,0,1.334,1.012,.777,.112,S)


def appeal():
    pot(0,0,0,[(0,.379),(.12,.359)],I,8)
    rod((0,0,.102),(0,0,.903),.112,D,8)
    box(0,0,1.139,.793,.482,.701,F)
    box(0,-.24,1.248,.651,.081,.117,S)
    box(0,-.279,1.246,.569,.038,.063,D)
    box(0,-.368,1.247,.363,.213,.017,W)
    box(0,-.248,1.041,.387,.044,.119,W)
    stud(.299,-.236,.896)
    box(0,0,1.512,.857,.53,.113,G)


def expired():
    pot(0,0,0,[(0,.321),(.857,.41)],T,10)
    pot(0,0,.831,[(0,.429),(.122,.452)],D,10)
    pot(0,0,.936,[(0,.429),(.165,.276)],S,10)
    box(0,0,1.102,.443,.143,.069,I)
    for i in range(3):
        x=(i-1)*.119
        box(x,0,1.163+i*.029,.106,.039,.204,W if i%2 else G)
    for s in sides:
        rod((s*.117,-.342,.307),(-s*.117,-.378,.584),.049,C)


items = {
    review: ("Ticket review light","evidence",(.732,1.468,.658),(-4.5,1.967,0,0)),
    zones: ("Fare zone matrix","comparison",(1.647,2.142,.417),(-1.5,1.967,0,0)),
    tester: ("Pass status reader","card",(.553,1.539,.588),(1.5,1.967,0,0)),
    compare: ("Paired ticket examples","exhibit",(1.218,1.614,.421),(4.5,1.967,0,0)),
    tray: ("Retained pass sorter","records",(.852,1.263,.668),(-4.5,-1.967,0,0)),
    refund: ("Open refund drawer","coin",(.951,1.341,1.104),(-1.5,-1.967,0,0)),
    appeal: ("Appeal letter slot","deposit",(.715,1.489,.591),(1.5,-1.967,0,0)),
    expired: ("Expired ticket bin","discard",(.788,1.132,.774),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
