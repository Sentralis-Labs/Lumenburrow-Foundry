"""Trade wharf receiving lane with physical commodity standards."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["dock","shipping","warehouse"]
D, O, H, T, S, F, B, W, G, K, I, C = range(len(palette),len(palette)+12)
palette.extend("30242a 684035 96572f bd7836 164749 327474 b78b4d e3cca4 e6b95c 94835d 464458 b74932".split())
sides = (-1,1)

title = "Bulk Cargo Gauges and Receiving Stations"


def strike():
    # A brass bar strikes across the mouth of a bushel tub.
    pot(0,0,0,[(0,.563),(.16,.557),(.204,.487)],D,10)
    pot(0,0,.177,[(0,.413),(.722,.568)],T,10)
    for z,r in [(.243,.462),(.819,.592)]:
        pot(0,0,z,[(0,r),(.097,r)],S,10)
    pot(0,0,.883,[(0,.497),(.048,.491)],G,10)
    pot(-.527,0,.79,[(0,.059),(.335,.059)],O,8)
    box(.057,0,.968,1.416,.119,.078,B)
    rod((.707,0,.949),(.707,0,1.277),.053,H)
    for i in range(4):
        box(0,-.443-.023*i,.347+.118*i,.158 if i%2 else .272,.079,.032,W)


def caliper():
    # Fixed and sliding jaws bracket a log's end grain.
    for s in sides:
        box(s*.439,0,.16,.212,1.444,.32,D)
        rod((s*.61,-.621,.247),(s*.453,-.621,1.271),.072,H)
    rod((0,-.623,.672),(0,.791,.672),.433,O,11)
    for r,c,y in [(.379,T,-.63),(.272,B,-.649),(.147,H,-.664)]:
        rod((0,y+.017,.672),(0,y-.031,.672),r,c,11)
    box(0,-.621,1.321,1.85,.137,.102,S)
    for s in sides:
        box(.471*s,-.661,1.337,.193,.214,.223,G)
        box(.472*s,-.642,.929,.091,.193,.809,T)
    for i in range(17):
        box((i-8)*.101,-.695,1.314,.032,.026,.095 if i%4==0 else .05,W)


def liquid():
    # Narrow necks and graduated side strips distinguish measure sizes.
    box(0,0,.103,1.816,.828,.206,H)
    for i in range(3):
        x=(i-1)*.574
        h=.597+i*.397
        pot(x,0,.177,[(0,.215),(h,.243),(h+.18,.093)],S if i%2 else F,10)
        pot(x,0,.312+h,[(0,.089),(.163,.089),(.224,.152)],G,8)
        box(x,-.222,.203+h*.5,.095,.081,h-.061,O)
        for j in range(3+2*i):
            box(x,-.263,.328+j*.184,.129,.027,.041,W)
        rod((x+.157,0,.164+h),(x+.254,0,.372+h),.039,T)
        rod((x+.254,0,.372+h),(x+.054,0,.403+h),.039,T)


def dip():
    # Fanned cask probes with graduated grip bands.
    pot(0,0,0,[(0,.392),(.197,.39),(.292,.276)],D,8)
    pot(0,0,.229,[(0,.201),(.559,.338)],S,8)
    pot(0,0,.751,[(0,.359),(.094,.359)],B,8)
    for i in range(-2,3):
        x,h=i*.409,2.384-.189*abs(i)
        rod((0,0,.371),(x,0,h),.048,T if i%2 else H,6)
        for j in range(3):
            t=.71+.083*j
            rod((t*x,0,.371+t*(h-.371)),((t+.029)*x,0,.371+(t+.029)*(h-.371)),.059,W,6)
        rod((x,0,h-.037),(x,0,h+.137),.079,G,6)


def sieve():
    # Grading deck and three stone size samples.
    for s in sides:
        box(.746*s,0,.494,.156,.884,.988,H)
        box(.746*s,0,.114,.266,1.174,.228,O)
    box(0,0,.931,1.821,1.041,.151,S)
    for i in range(3):
        x=(i-1)*.558
        box(x,0,1.019,.518,.913,.074,D)
        for j in range(5-i):
            box(x-.213+.426*j/(4-i),0,1.076,.037,.929,.057,B)
        for j in range(7-2*i):
            box(x,-.391+.782*j/(6-2*i),1.081,.518,.041,.059,T)
        for j in range(3):
            r=.058+.034*i
            pot(x-.091+j*.096,.113-j*.213,1.09,[(0,.9*r),(r,r),(1.47*r,.33*r)],K if j==1 else I,5)
        box(x,-.522,.933,.298,.056,.138,F)
    box(0,.457,1.241,1.818,.126,.472,O)
    for x,r in [(-.558,.061),(0,.108),(.558,.163)]:
        rod((x,.422,1.249),(x,.359,1.249),r,G,6)


def core():
    # Sliding sample drawers beneath a side-cut inspection tube.
    box(0,0,.117,1.098,.882,.234,D)
    box(0,0,.562,.954,.709,.689,H)
    for i,c in enumerate((I,G,C)):
        box(0,-.347-i*.091,.338+.231*i,.767,.409,.178,S)
        box(0,-.397-i*.091,.414+.231*i,.677,.222,.083,c)
    pot(0,.087,.842,[(0,.349),(.188,.313)],B,10)
    for i,c in enumerate((I,G,C)):
        pot(0,.087,1.019+i*.338,[(0,.216),(.343,.212)],c,8)
        pot(0,.087,1.328+i*.338,[(0,.244),(.071,.244)],S,8)
    for s in sides:
        box(s*.216,.098,1.569,.081,.131,1.224,O)
    pot(0,.087,2.06,[(0,.274),(.157,.153)],T,8)


def hopper():
    # Paired intake chutes deliver to separate removable tuns.
    box(0,0,.119,2.112,1.118,.238,D)
    for x in (-.931,0,.931):
        box(x,.312,1.066,.144,.201,1.928,O)
        rod((x,-.381,.214),(x,.318,1.371),.069,H)
    for s in sides:
        x=.462*s
        pot(x,-.054,.21,[(0,.322),(.616,.379)],T,10)
        pot(x,-.054,.727,[(0,.391),(.108,.391)],I,10)
        pot(x,-.054,.833,[(0,.343),(.059,.229)],K if s<0 else G,9)
        pot(x,0,1.092,[(0,.127),(.267,.128),(.742,.518)],H,8)
        pot(x,0,1.778,[(0,.543),(.138,.543)],S if s<0 else F,8)
        rod((x,0,1.317),(x,-.383,1.317),.041,B)
        box(x,-.361,1.317,.329,.088,.112,G)
    box(0,.348,1.967,2.161,.207,.153,D)


def sacks():
    # Sack mouth held open by the receipt frame, separate chute closed.
    box(0,0,.074,1.44,1.179,.148,O)
    for s in sides:
        box(.512*s,0,.773,.129,.132,1.423,H)
        rod((.516*s,-.461,.097),(.516*s,0,.739),.049,T)
        rod((.512*s,-.324,1.238),(.512*s,.324,1.238),.044,G)
        for t in sides:
            rod((.512*s,.288*t,1.239),(.253*s,.193*t,1.016),.026,B)
    pot(0,0,.117,[(0,.334),(.298,.446),(.668,.385),(.897,.283),(1.004,.353)],W,9)
    pot(0,0,1.083,[(0,.29),(.059,.293)],K,9)
    box(0,-.404,.496,.33,.094,.276,S)
    rod((-.108,-.461,.499),(.108,-.461,.499),.031,G)
    box(0,.02,1.497,1.332,.321,.133,F)
    box(0,0,1.39,.513,.302,.146,D)
    box(.443,.011,1.716,.09,.139,.383,I)
    box(.574,.015,1.887,.346,.179,.088,C)


items = {
    strike: ("Grain strike measure","bushel",(1.158,1.067,1.106),(-4.5,1.967,0,0)),
    caliper: ("Log jaw gauge","diameter",(1.352,1.342,1.463),(-1.5,1.967,0,0)),
    liquid: ("Liquid measure standards","graduated flasks",(1.741,1.604,.682),(1.5,1.967,0,0)),
    dip: ("Cask dipstick fan","volume probes",(1.108,2.139,.711),(4.5,1.967,0,0)),
    sieve: ("Ballast grading deck","stone screens",(1.824,1.224,1.115),(-4.5,-1.967,0,0)),
    core: ("Core sample column","layers",(1.068,2.089,.976),(-1.5,-1.967,0,0)),
    hopper: ("Twin receipt chutes","discharge",(2.095,2.001,1.108),(1.5,-1.967,0,0)),
    sacks: ("Sack filling frame","intake",(1.283,1.563,1.106),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
