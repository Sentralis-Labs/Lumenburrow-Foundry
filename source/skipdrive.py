"""Static vertical haulage machinery. Meter coordinates with Z up."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

palette.extend("27232d 3e3840 5a5460 87868b b4aba0 634034 905237 bf7040 36536b 487492 7397a7 9e4127 df782c f5b944 673131".split())
title = "Ore Skip Tipping Machinery"
theme = ["mine", "ore", "shaft", "tipping"]
category = "structure"


def axle(x,y,z,length,r,c,n=10):
    rod((x-length/2,y,z),(x+length/2,y,z),r,c,n)


def weigh():
    # Four pads connect a static weigh plate to a floor chassis.
    box(0,0,.061,1.741,1.397,.122,17)
    for x in (-.611,.611):
        for y in (-.458,.458):
            pot(x,y,.094,[(0,.157),(.063,.157),(.086,.107),(.227,.107),
                          (.251,.144),(.296,.144)],19,8)
            pot(x,y,.199,[(0,.119),(.048,.119)],28,8)
    box(0,0,.417,1.536,1.314,.126,24)
    box(0,-.542,.238,.641,.211,.281,16)
    box(0,-.657,.239,.552,.042,.167,20)
    for i in range(7):
        box((i-3)*.071,-.682,.242,.019,.02,.069 if i%2 else .124,27 if i==4 else 17)


def cylinder():
    # Sloped bottom shutter with a clamped cylindrical shell above it.
    pot(0,0,0,[(0,.411),(.11,.411),(.348,.552),(1.77,.552),
               (1.809,.573),(1.86,.573)],24,12)
    for z in (.41,1.578):
        pot(0,0,z,[(0,.589),(.097,.589)],19,12)
    for i in range(8):
        a = i*tau/8
        box(.542*cos(a),.542*sin(a),1.038,.067,.067,1.461,17)
    axle(0,0,.741,1.498,.121,16)
    for side in (-1,1):
        axle(side*.674,0,.741,.101,.173,28)
        rod((side*.601,0,.728),(side*.372,-.283,.144),.041,22)
    box(0,-.426,.124,.624,.109,.146,18)
    box(0,-.491,.13,.235,.044,.091,29)
    pot(0,0,1.834,[(0,.363),(.038,.363)],16,12)


def bail():
    for side in (-1,1):
        box(side*.483,0,.073,.176,.317,.146,18)
        rod((side*.483,0,.127),(side*.147,0,.631),.089,25)
        rod((side*.481,.142,.089),(side*.481,-.186,.089),.051,28,8)
    box(0,0,.622,.588,.235,.139,16)
    for side in (-1,1):
        box(side*.117,0,.783,.067,.132,.279,19)
    axle(0,0,.873,.418,.042,29,8)
    axle(0,0,.873,.166,.082,17,10)


def skip():
    # A rectangular side-dump body suspended between guide shoes.
    box(0,0,.064,1.27,1.03,.128,16)
    box(0,.467,1.129,1.163,.119,2.112,24)
    for side in (-1,1):
        box(side*.564,0,1.133,.097,.916,2.123,25)
        box(side*.587,-.445,1.128,.119,.122,2.136,17)
        box(side*.649,0,1.157,.09,.116,2.131,18)
        for z in (.376,1.927):
            box(side*.716,0,z,.149,.442,.226,16)
            axle(side*.799,0,z,.115,.15,19)
        rod((side*.559,0,2.125),(side*.191,0,2.523),.066,18)
    box(0,0,2.507,.586,.176,.172,27)
    box(0,-.412,1.469,1.127,.094,1.411,24)
    box(0,-.459,.446,1.048,.11,.667,27)
    for i in range(5):
        box((i-2)*.206,-.519,.426,.054,.047,.523,28)
    axle(0,-.503,.774,1.341,.087,19)
    for side in (-1,1):
        box(side*.343,-.471,1.483,.093,.061,1.127,25)
    box(0,-.49,1.859,.437,.08,.254,16)
    box(0,-.533,1.861,.287,.031,.066,29)


def cam():
    # Rollers follow a curved kick-out path near the discharge level.
    box(0,0,.068,1.632,.936,.136,17)
    box(-.566,.04,1.233,.218,.318,2.296,24)
    rod((.545,.04,.089),(-.535,.04,1.531),.106,25)
    path=[(-.544,.212),(-.544,1.282),(-.431,1.736),(-.189,2.062),
          (.196,2.274),(.666,2.307)]
    for a,b in zip(path,path[1:]):
        rod((a[0],-.19,a[1]),(b[0],-.19,b[1]),.111,18)
    for x,z in path:
        rod((x,-.096,z),(x,-.302,z),.114,27,10)
        rod((x,-.28,z),(x,-.319,z),.052,29,8)
    box(.598,.007,1.685,.122,.182,1.302,17)
    rod((.542,.003,1.097),(-.534,.003,1.633),.074,19)
    box(.589,-.068,2.293,.229,.277,.131,16)


def cradle():
    for x in (-.694,.694):
        box(x,0,.067,.227,1.312,.134,17)
        for side in (-1,1):
            rod((x,side*.529,.092),(x,0,1.046),.11,25)
        axle(x,0,1.051,.256,.164,17)
        axle(x,0,1.051,.326,.088,29)
        rod((x,-.345,1.276),(x,.373,.797),.098,22)
    box(0,.484,.132,1.391,.18,.133,18)
    for x in (-.623,.623):
        box(x,.193,.238,.161,.379,.319,27)
    for y,z in [(-.345,1.276),(.373,.797)]:
        axle(0,y,z,1.505,.081,19)
        for x in (-.531,.531):
            axle(x,y,z,.134,.128,28)


def dogs():
    box(0,0,.079,1.514,.953,.158,16)
    axle(0,0,.584,1.651,.107,18,12)
    for x in (-.57,.57):
        box(x,0,.383,.219,.363,.591,24)
        axle(x,0,.584,.246,.198,17)
        axle(x*1.385,0,.584,.08,.133,29)
        rod((x,0,.594),(x,-.342,1.043),.097,27)
        rod((x,-.333,1.029),(x,-.143,1.139),.093,28)
        rod((x,0,.58),(x,.317,.375),.058,19)
        box(x,.339,.381,.244,.241,.303,18)
    box(0,-.273,.216,.547,.259,.193,22)
    rod((0,-.274,.265),(0,0,.598),.074,29)


def spout():
    # Layered impact strips across the chute bed.
    for x in (-.689,.689):
        box(x,.387,.716,.115,.12,1.432,24)
        box(x,-.516,.333,.115,.114,.666,24)
        box(x,0,.073,.195,1.321,.146,17)
        rod((x,-.659,.507),(x,.542,1.474),.157,18)
        rod((x,-.611,.687),(x,.494,1.594),.059,28)
    box(0,.387,.936,1.437,.133,.111,25)
    for i in range(8):
        box(0,-.567+.144*i,.49+.116*i,1.356,.193,.136,20 if i%2 else 19)


items = {
    weigh: ("Suspension weigh plate", "load plate suspension", (1.728,.48,1.39),(-2,2,0,0)),
    cylinder: ("Bottom release shaft skip", "cylinder closure", (1.32,1.86,1.112),(-2,2,.48,0)),
    bail: ("Detachable skip bail", "suspension shackle", (1.028,.89,.241),(-2,2,2.34,0)),
    skip: ("Side discharge ore skip", "release trunnions shoes", (1.556,2.468,1.044),(0,2,0,0)),
    cam: ("Curved tipping guide", "cam track rollers", (1.521,2.369,.876),(2,2,0,0)),
    cradle: ("Rocking skip cradle", "pivot bearings", (1.579,1.249,1.282),(-2,-2,0,0)),
    dogs: ("Paired trip dogs", "trip linkage", (1.523,1.067,.921),(0,-2,0,0)),
    spout: ("Replaceable impact chute", "liner spout", (1.543,1.505,1.288),(2,-2,0,0)),
}
route = [(-3.441,0),(3.441,0)]
