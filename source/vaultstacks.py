from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

palette.extend("241925 412336 643849 8f5348 a46b35 cb9747 f5cf79 33234e 543573 8750a3 c689e0 f3ead0 35605e 558d7d 84404a".split())
category = "structure"
theme = ["library", "magic", "vault", "medieval"]


def stud(x,y,z,r,color=21):
    rod((x,y+.031,z),(x,y-.044,z),r,color,8)
    rod((x,y-.028,z),(x,y-.072,z),r*.55,26,4)


def oak(x,y,h):
    box(x,y,h/2,.122,.127,h,17)
    for z in (.089,h-.121):
        box(x,y,z,.155,.16,.093,20)
    pot(x,y,h-.067,[(0,.089),(.093,.089),(.166,.028)],21,6)

title = "Restricted Vault Stacks and Access"


def shutter():
    # Brass bands restrain the stack behind an oak roller front.
    for x in (-.738,.738):
        oak(x,0,2.387)
        box(x,.241,1.146,.113,.523,2.265,18)
    box(0,.437,1.167,1.423,.131,2.299,17)
    for z in (.102,.66,1.261,1.839,2.274):
        box(0,.213,z,1.539,.651,.079,19)
    for i in range(8):
        x=(i-3.5)*.158
        box(x,.108,1.519,.144,.372,.424+(i%3)*.037,23+i%3)
        box(x,-.084,1.396,.141,.017,.046,21)
    for i in range(9):
        box(0,-.121,.133+i*.123,1.391,.098,.114,18+i%2)
    for side in (-1,1):
        box(side*.429,-.177,1.095,.099,.032,2.147,20)
        stud(side*.429,-.193,1.131,.063)
    rod((-.761,-.091,2.111),(.761,-.091,2.111),.138,23,10)
    box(0,-.208,1.072,.239,.087,.319,16)
    stud(0,-.259,1.063,.084)


def drum():
    # Segmented storage carousel with a single brass port surround.
    pot(0,0,0,[(0,.736),(.143,.736),(.205,.626),(2.002,.626)],17,10)
    for i in range(10):
        a= tau*i/10
        x,y=.602*cos(a),.602*sin(a)
        pot(x,y,.221,[(0,.089),(1.811,.089)],20,6)
    for z in (.205,1.015,1.954):
        pot(0,0,z,[(0,.721),(.099,.721)],21,10)
    pot(0,0,2.024,[(0,.758),(.213,.507),(.318,.152)],24,10)
    pot(0,0,2.321,[(0,.112),(.124,.146),(.292,.021)],26,6)
    box(0,-.614,1.528,.521,.166,.731,16)
    for i in range(3):
        box((i-1)*.126,-.691,1.49,.105,.082,.511-i*.041,23+i)
    for x in (-.226,.226):
        box(x,-.714,1.526,.068,.079,.724,21)
    box(0,-.621,.633,.307,.151,.421,23)
    stud(0,-.681,.633,.133)


def brace():
    box(0,0,.089,1.687,.736,.178,16)
    for x in (-.71,.71):
        oak(x,0,1.863)
    box(0,.101,.984,1.452,.237,1.653,17)
    for j in range(5):
        z=.349+j*.305
        rod((-.649,-.113,z),(.649,-.113,z),.119,23+j%3,8)
        for x in (-.554,.554):
            rod((x-.051,-.113,z),(x+.051,-.113,z),.137,21,8)
    for x in (-.531,.531):
        rod((x,-.224,.182),(-x,-.224,1.794),.081,20)
    box(0,-.286,.984,.34,.107,.422,16)
    stud(0,-.342,.984,.132)


def iris():
    # Radial locking pins surround a jewel-set octagonal door.
    box(0,0,.094,1.717,.654,.188,17)
    box(0,.046,1.061,1.386,.293,1.872,18)
    for r,y,c in [(.916,-.147,20),(.829,-.207,16),(.736,-.255,23)]:
        rod((0,y+.086,1.125),(0,y-.051,1.125),r,c,12)
    for i in range(8):
        a=i*tau/8
        x,z=cos(a),sin(a)
        rod((.264*x,-.326,1.125+.264*z),(.723*x,-.326,1.125+.723*z),.065,21)
        stud(.728*x,-.337,1.125+.728*z,.069,22)
    rod((0,-.281,1.125),(0,-.437,1.125),.351,20,10)
    stud(0,-.462,1.125,.249)


def hatch():
    # Split double gate for handing scrolls to an authorized reader.
    for x in (-.711,.711):
        box(x,0,.059,.235,.728,.118,17)
        oak(x,0,2.178)
    for z in (.862,1.841):
        box(0,0,z,1.54,.582,.107,19)
    box(0,0,.446,1.409,.148,.838,23)
    for x in (-.411,.411):
        box(x,0,1.369,.461,.133,.946,18)
        for i in range(3):
            box(x+(i-1)*.115,-.078,1.357,.054,.05,.823,20)
    for x in (-.142,0,.142):
        box(x,0,1.611,.043,.042,.437,21)
    box(0,0,1.396,.389,.062,.071,21)
    box(0,-.154,.966,.776,.676,.084,24)
    stud(0,-.096,.435,.197)
    box(0,0,2.063,1.431,.191,.202,17)
    for i in range(3):
        stud((i-1)*.327,-.097,2.061,.078)

def tumbler():
    box(0,0,.067,1.161,.762,.134,16)
    for x in (-.441,.441):
        oak(x,0,1.016)
    rod((-.523,0,.763),(.523,0,.763),.102,17,10)
    for i in range(3):
        x=(i-1)*.232
        rod((x-.119,0,.763),(x+.119,0,.763),.312,23+i,8)
        for j in range(8):
            a=j*tau/8
            pot(x,.287*cos(a),.763+.287*sin(a),[(0,.044),(.06,.044)],22 if j==i+3 else 20,6)
    box(0,-.324,.48,.944,.087,.095,21)
    for x in (-.421,.421):
        rod((x,0,.238),(x,-.326,.478),.044,20)
    box(0,-.352,.533,.073,.051,.106,26)


def port():
    # Return drawer on two deep telescoping sleeves.
    box(0,0,.072,1.447,.812,.144,16)
    box(0,.132,.661,1.233,.648,1.061,18)
    box(0,.115,1.194,1.372,.734,.125,17)
    for side in (-1,1):
        box(side*.545,-.327,.819,.128,.871,.241,20)
        box(side*.6,-.193,.669,.054,.082,.917,24)
    box(0,-.403,.771,1.143,.632,.079,19)
    box(0,-.714,.842,1.157,.092,.233,17)
    box(0,-.243,.496,.883,.137,.456,23)
    stud(0,-.328,.504,.146)
    for x in (-.381,.381):
        stud(x,-.762,.851,.047)


def comb():
    # Rising access comb shown locked flush with a floor rail.
    box(0,0,.061,1.856,.671,.122,16)
    for x in (-.824,.824):
        oak(x,0,1.118)
        stud(x,-.069,.861,.071)
    for i in range(7):
        x=(i-3)*.212
        h=1.324-.131*abs(i-3)
        pot(x,0,.113,[(0,.057),(h,.057)],20,6)
        pot(x,0,h+.065,[(0,.048),(.113,.096),(.294,.009)],24,4)
    for z in (.316,.749):
        box(0,0,z,1.734,.122,.072,17)
    box(0,-.079,.614,.28,.13,.443,21)
    stud(0,-.17,.619,.093)


items = {
    shutter: ("Band locked shutter stack", "access shutter shelf", (1.551,2.356,.704),(-3,2,0,0)),
    iris: ("Radial vault lock", "door bolt pin", (1.689,1.967,.667),(-1,2,0,0)),
    drum: ("Single port rotary archive", "rotating access", (1.431,2.279,1.377),(1,2,0,0)),
    hatch: ("Screened handoff window", "grille pass", (1.446,2.098,.453),(3,2,0,0)),
    brace: ("Crossbar scroll cell", "scroll restraint", (1.621,1.808,.659),(-3,-2,0,0)),
    port: ("Quarantine return drawer", "deposit screening", (1.404,1.225,.801),(-1,-2,0,0)),
    tumbler: ("Cipher spindle bank", "combination lock", (1.108,1.058,.727),(1,-2,0,0)),
    comb: ("Rising access comb", "floor lock teeth", (1.781,1.372,.604),(3,-2,0,0)),
}
route = [(-4.44,0),(4.44,0)]
