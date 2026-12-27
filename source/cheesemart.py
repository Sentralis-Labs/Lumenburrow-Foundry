"""Mountain Dairy Market Fixtures. Original Classic scenery."""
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

title = "Mountain Dairy Market Fixtures"

def canopy():
    box(0,0,.431,1.893,.851,.862,O)
    for i in range(11):
        box((i-5)*.168,-.446,.447,.159,.066,.746,H if i%3 else T)
    box(0,0,.888,2.032,1.033,.12,I)
    for s in sides:
        box(s*.88,.344,1.463,.119,.122,1.962,O)
        wheel(.51*s,0,.934,.331,P if s>0 else C)
        rod((.875*s,.347,1.478),(.875*s,-.641,2.093),.061,O)
    for i in range(9):
        x=(i-4)*.247
        c=F if i%2==0 else W
        loft([[(x+u,y,.231*y+z) for u,y in [(-.123,-.74),(.123,-.74),(.123,.612),(-.123,.612)]]
              for z in (2.239,2.319)],c)
        box(x,-.718,1.991,.247,.073,.228,c)
    box(0,.51,2.397,2.23,.114,.089,S)


def sampler():
    pot(0,0,0,[(0,.439),(.142,.361)],I,8)
    pot(0,0,.123,[(0,.144),(.689,.138)],H,8)
    pot(0,0,.796,[(0,.591),(.102,.626)],F,12)
    pot(0,0,.889,[(0,.529),(.035,.545)],W,12)
    for i in range(9):
        t=2*pi*i/9
        x,y=.366*cos(t),.366*sin(t)
        box(x,y,.974,.135,.144,.12,P if i%2 else G)
        rod((x,y,1.022),(1.17*x,1.17*y,1.224),.017,O)
    pot(0,0,.914,[(0,.103),(.323,.137)],C,8)


def sign():
    box(-.281,0,.102,.789,.717,.204,I)
    box(-.462,0,1.154,.164,.188,2.181,H)
    box(0,0,2.171,1.461,.199,.159,S)
    rod((-.482,0,1.752),(-.087,0,2.168),.062,T)
    for x in (.122,.439):
        box(x,0,1.891,.043,.047,.487,I)
    rod((.267,.091,1.414),(.267,-.102,1.414),.411,P,12)
    for x,z in ((.211,1.253),(.131,1.491),(.442,1.407),(.291,1.601)):
        stud(x,-.084,z,.058)


def prize():
    pot(0,0,0,[(0,.447),(.251,.43)],I,8)
    pot(0,0,.229,[(0,.373),(.648,.258)],S,8)
    pot(0,0,.848,[(0,.451),(.111,.463)],T,10)
    for i in range(3):
        wheel(0,0,.948+i*.182,.378-i*.066,[C,W,P][i])
    for s in sides:
        rod((0,-.364,.874),(.091*s,-.382,.573),.073,F)
    for j,c in enumerate((G,C,P)):
        rod((0,-.346-.052*j,.873),(0,-.404-.052*j,.873),.161-j*.043,c,10)


def wedges():
    box(0,0,.097,1.217,.669,.194,H)
    for i in range(-3,4):
        x=i*.157
        z=1.24-.09*abs(i)
        box(x,.066,z/2,.14,.401,z,F if i%2 else S)
        loft([[(x+u,y,h) for u,y in [(-.066,-.174),(.066,-.174),(0,.247)]]
              for h in (z-.024,z+.221)],P if i%2 else W)
        box(x,-.134,z-.124,.102,.043,.089,B)


def orders():
    for s in sides:
        box(.522*s,0,.071,.172,.653,.142,I)
        box(.522*s,0,.733,.107,.103,1.454,T)
    box(0,0,1.123,1.102,.153,.833,S)
    for i in range(-2,3):
        for j in range(2):
            x,z=.209*i,.959+.381*j
            rod((x,-.059,z),(x,-.196,z),.034,G,8)
            if (i+j)%3:
                box(x,-.143,z-.086,.16,.046,.268,W if j else C)
    box(0,0,1.562,1.236,.21,.086,O)


def baskets():
    for x in sides:
        box(.521*x,0,.057,.151,.889,.114,O)
        for s in sides:
            rod((.524*x,.38*s,.067),(.524*x,-.373*s,1.016),.068,H)
        stud(.521*x,-.044,.546,.062)
    box(0,0,.993,1.188,.877,.128,F)
    for x in (-.289,.289):
        pot(x,0,1.043,[(0,.182),(.257,.27)],T,8)
        pot(x,0,1.252,[(0,.268),(.06,.283)],O,8)
        wheel(x,0,1.292,.239,W)
        bend([(x-.237,0,1.27),(x-.193,0,1.618),(x+.193,0,1.618),(x+.237,0,1.27)],.038,H)


def till():
    box(0,0,.476,.821,.622,.952,F)
    box(0,0,.973,.942,.761,.109,T)
    box(0,-.319,.864,.748,.551,.162,O)
    box(0,-.588,.866,.783,.061,.223,H)
    stud(0,-.612,.873,.051)
    for i in range(-2,3):
        pot(.129*i,-.492,.928,[(0,.052),(.077-.015*abs(i),.052)],G if i%2 else B,8)
    box(0,.068,1.132,.617,.371,.242,S)
    box(0,-.122,1.155,.379,.04,.113,W)
    for i in range(-1,2):
        box(.092*i,-.147,1.151,.052,.021,.072,D)


items = {
    canopy: ("Striped wheel stall","counter",(1.91,1.041,.901),(-4.5,1.967,0,0)),
    sampler: ("Tasting picks stand","sample",(1.016,.898,1.014),(-1.5,1.967,0,0)),
    sign: ("Hanging cheese round","sign",(1.013,1.97,.546),(1.5,1.967,0,0)),
    prize: ("Prize cheese plinth","ribbon",(.853,1.365,.812),(4.5,1.967,0,0)),
    wedges: ("Wedge fan display","portion",(1.116,1.183,.584),(-4.5,-1.967,0,0)),
    orders: ("Market order pegs","tags",(1.137,1.526,.394),(-1.5,-1.967,0,0)),
    baskets: ("Folding basket stall","gifts",(1.124,1.407,.824),(1.5,-1.967,0,0)),
    till: ("Open coin till","payment",(.828,1.13,.871),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
