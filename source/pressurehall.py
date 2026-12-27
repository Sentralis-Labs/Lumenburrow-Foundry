from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("202334 343d4b 455967 6b8182 96a49b b8b393 533629 a76b37 e0ad52 257172 419697 7e4233".split())
theme = ["fantasy","waterworks","underground"]
category = "structure"


title = "Hydraulic Puzzle Consoles"


def block():
    box(0,0,.107,1.342,.788,.214,18)
    box(0,0,.523,1.168,.657,.682,25)
    box(0,0,.882,1.284,.738,.128,21)
    for x in (-.489,.489):
        box(x,-.327,.527,.074,.071,.614,23)
    for x in (-.226,0,.226):
        rod((x,-.24,.499),(x,-.395,.499),.091,24,8)


def chord():
    block()
    for i in range(5):
        x=.231*(i-2)
        rod((x,.23,.92),(x,.23,1.115),.069,22,8)
        box(x,-.032,1.13,.206,.613,.086,24 if i in (1,3) else 17)
        box(x,-.261,1.178,.118,.061,.032,8)


def plugs():
    block()
    for x,z in [(-.341,1.19),(.341,1.19),(0,1.524)]:
        rod((x,.197,.932),(x,.197,z),.126,18,8)
        rod((x,.221,z),(x,-.174,z),.224,23,8)
        rod((x,-.154,z),(x,-.224,z),.165,17,8)
        rod((x,-.245,z),(x+.219,-.245,z+.139),.047,24)


def flags():
    block()
    for i in range(4):
        x=(i-1.5)*.286
        h=1.88-.214*(i%3)
        pot(x,0,.927,[(0,.114),(.279,.114),(.302,.046),(h-.927,.046)],23,8)
        box(x,0,h,.231,.163,.319,(26,24,10,21)[i])
        box(x,-.092,h,.123,.046,.114,17)


def chime():
    block()
    for x in (-.568,.568):
        box(x,0,1.48,.092,.174,1.102,22)
    box(0,0,2.012,1.279,.221,.122,23)
    for i in range(3):
        x=.347*(i-1)
        z=1.267+i*.157
        pot(x,0,z,[(0,.167),(.092,.14),(.274,.086),(.311,.03),(2-z,.026)],24,10)
        rod((x,-.233,.929),(x,-.109,z),.044,19,8)


def shutter():
    block()
    box(0,.19,1.419,1.123,.172,.983,17)
    for i in range(3):
        x=.327*(i-1)
        box(x,.091,1.425,.259,.049,.803,26)
        for j in range(i+1):
            box(x,.013,1.151+.242*j,.302,.129,.195,23)


def crossover():
    block()
    for s in (-1,1):
        y=.123*s
        rod((.467*s,y,.921),(-.467*s,y,1.708),.103,23,8)
        box(-.467*s,y,1.698,.184,.247,.327,27 if s>0 else 26)
    rod((0,-.339,1.315),(0,.316,1.315),.174,24,10)


def timing():
    block()
    pot(0,0,.912,[(0,.282),(.184,.291),(.427,.069),(.509,.069),(.806,.311),(.881,.311)],26,10)
    for x in (-.396,.396):
        pot(x,0,.924,[(0,.077),(.911,.077)],23,8)
    box(0,0,1.817,.986,.561,.107,22)


def lockbar():
    block()
    for x in (-.498,.498):
        box(x,0,1.259,.153,.386,.641,18)
    rod((-.66,0,1.326),(.66,0,1.326),.084,24,8)
    for i in range(4):
        x=(i-1.5)*.192
        rod((x-.079,0,1.326),(x+.079,0,1.326),.247,23 if i%2 else 19,8)
        for j in range(1+i%3):
            box(x,-.23,1.249+j*.063,.083,.047,.036,8)



items = {
    chord: ("Five key chord bank","keyboard",(1.34,1.2,0.79),(-3,2.18,0,0)),
    plugs: ("Triangular plug array","rotation",(1.34,1.75,0.79),(-1,2.18,0,0)),
    flags: ("Pressure code flags","signal",(1.34,2.04,0.79),(1,2.18,0,0)),
    chime: ("Hydraulic bell trio","alarm",(1.34,2.08,0.79),(3,2.18,0,0)),
    shutter: ("Sequence shutter display","solution",(1.34,1.91,0.79),(-3,-2.18,0,0)),
    crossover: ("Crossfeed selector","flow",(1.34,1.87,0.79),(-1,-2.18,0,0)),
    timing: ("Drain timer vessel","countdown",(1.34,1.87,0.79),(1,-2.18,0,0)),
    lockbar: ("Rotary tumbler bolt","cipher",(1.34,1.59,0.79),(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
