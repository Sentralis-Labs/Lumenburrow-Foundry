from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("1c2428 344349 4c6269 64787c 86989d afbbbb 183a36 26554b 397264 5e9184 9c5229 c7822f e6ad51 d4ba8e e9d4ab f8eed5".split())
category="structure"
theme=["archive","tubes","dispatch"]


title="Map Tube Storage and Dispatch"


def upright(x,y,h):
    pot(x,y,.074,[(0,.137),(h,.135)],29,9)
    pot(x,y,h,[(0,.146),(.136,.144)],27,9)


def grid():
    box(0,0,.054,1.649,1.012,.108,22)
    for i in range(5):
        x=(i-2)*.344
        for j in range(3):
            if (i+j)%4:
                upright(x,(j-1)*.323,1.092+.215*j+.115*(i%2))
    for y in (-.454,.454):
        box(0,y,.506,1.667,.087,.833,24)
    for x in (-.788,.788):
        box(x,0,.589,.077,.968,1.039,23)


def comb():
    box(0,0,.063,1.203,1.406,.126,17)
    box(0,.538,1.08,1.109,.102,2.104,22)
    for i in range(5):
        z=.211+i*.438
        box(0,-.024,z,1.134,1.222,.086,24)
        for j in (-1,0,1):
            if (i+j)%3:
                x=j*.356
                rod((x,-.739,z+.176),(x,.494,z+.176),.151,30,8)
                rod((x,-.811,z+.176),(x,-.697,z+.176),.16,26+i%3,8)


def bundle():
    box(0,0,.122,2.047,.98,.244,23)
    for i in range(3):
        for j in range(3-i):
            y=(j-1+i/2)*.311
            z=.369+i*.251
            rod((-.92,y,z),(.93,y,z),.164,29+j,8)
    for x in (-.639,.639):
        for s in (-1,1):
            box(x,s*.505,.172,.106,.263,.13,17)
            rod((x,s*.596,.182),(x,s*.109,1.063),.061,17)
        box(x,0,1.066,.101,.281,.089,17)


def sleeve():
    pot(0,0,0,[(0,.633),(.132,.63),(.241,.503),(1.103,.519)],22,10)
    for i in range(6):
        a=tau*i/6
        upright(.319*cos(a),.319*sin(a),1.221+.169*(i%3))
    for z in (.302,1.01):
        pot(0,0,z,[(0,.542),(.111,.542)],25,10)


def bench():
    for x in (-.82,.82):
        box(x,0,.435,.152,.86,.87,23)
    box(0,0,.863,2.147,1.046,.139,19)


def cradle():
    bench()
    for x in (-.673,.682):
        for y in (-.161,.161):
            box(x,y,1.028,.185,.143,.224,22)
    rod((-.915,0,1.144),(.734,0,1.144),.168,29,10)
    rod((.699,0,1.144),(.993,0,1.144),.142,31,10)
    box(0,.418,1.171,1.983,.127,.507,24)


def caps():
    bench()
    for i in range(5):
        x=(i-2)*.381
        pot(x,.148,.897,[(0,.078),(.763,.078)],21,7)
        for j in range(2+i%3):
            pot(x,.148,.927+.129*j,[(0,.163),(.136,.162)],26+j%3,8)
    box(0,-.446,.999,2.084,.089,.181,23)


def chute():
    for x in (-.732,.732):
        box(x,0,.694,.151,1.24,1.388,22)
        rod((x,-.611,.661),(x,.579,1.516),.141,24)
    for i in range(4):
        y=.432-.286*i
        z=1.514-.204*i
        rod((-.988,y,z),(.988,y,z),.177,29+i%2,10)
    box(0,-.583,.863,1.773,.132,.486,18)


def returnslot():
    box(0,0,.726,1.467,1.22,1.452,23)
    box(0,0,1.431,1.534,1.281,.108,22)
    for x in (-.411,.411):
        rod((x,-.734,1.104),(x,-.586,1.104),.261,28,10)
        rod((x,-.753,1.104),(x,-.708,1.104),.193,16,10)
    box(0,-.612,.467,1.137,.084,.652,24)
    box(0,-.681,.667,.411,.083,.086,21)


items={
    grid:("Upright tube grid","partition",(1.61,1.476,.967),(-4.5,1.8,0,0)),
    comb:("Horizontal roll cubbies","caps",(1.109,2.109,1.294),(-1.5,1.8,0,0)),
    sleeve:("Circular map quiver","sleeve",(1.061,1.457,1.06),(1.5,1.8,0,0)),
    bundle:("Strapped dispatch pallet","tube stack",(1.927,.886,.872),(4.5,1.8,0,0)),
    cradle:("Sleeving cradle","insert",(2.04,1.169,.993),(-4.5,-1.8,0,0)),
    caps:("End cap spindles","closures",(2.06,1.391,.977),(-1.5,-1.8,0,0)),
    chute:("Gravity dispatch chute","queue",(1.748,1.372,1.193),(1.5,-1.8,0,0)),
    returnslot:("Double tube return","drop ports",(1.424,1.427,1.204),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
