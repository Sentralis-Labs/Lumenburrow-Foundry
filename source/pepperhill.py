"""Original tropical black pepper yard, static architecture and field implements."""
from math import cos, sin, pi
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

title = "Pepper Vine Harvest Equipment"
theme = ["tropical", "black pepper", "spice farm"]
category = "structure"
D, T, H, W, F, G, L, R, O, M, B, J = range(len(palette), len(palette)+12)
palette.extend("583628 976036 d9994d f8d993 145044 37854d 8cbf45 dc3637 f08225 3b3542 328d92 98d7bb".split())
sides = (-1, 1)


def leaf(x, y, z, a, length, color):
    # Faceted leaf with broad shoulders and a tapering drip tip.
    def section(t, width, drop):
        return [(x+length*(t*cos(a)-u*sin(a)), y+length*(t*sin(a)+u*cos(a)), z+length*(h-drop))
                for u,h in [(-width,0),(0,-.025),(width,0),(0,.077)]]
    loft([section(0,.089,0),section(.39,.38,.1014),section(1,.021,.26)], color)


def berry(x, y, z, r, color):
    pot(x, y, z-r, [(0,r*.411),(r,r),(r*2,.411*r)], color, 4)


def spike(x, y, z, size, count, ripe):
    rod((x,y,z),(x,y,z-size*count*1.39),size*.291,F)
    for k in range(count):
        shade = (O if k%3==0 else R) if ripe else (G if k%2 else L)
        berry(x+(-1)**k*size*.42,y-.124*size,z-size*(1.09+1.39*k),size,shade)


def standard():
    pot(0,0,0,[(0,.165),(.427,.131),(2.64,.093)],T,8)
    for s in sides:
        rod((0,0,2.14),(.246*s,.041,2.819),.091,D,6)
        leaf(.246*s,.041,2.819,pi if s<0 else 0,.36,L)
    last = (.107,0,.136)
    for i in range(14):
        a = i*1.481+.19
        z = .661+i*.151
        x,y = .121*cos(a),.121*sin(a)
        rod(last,(x,y,z),.033,F,5)
        last = (x,y,z)
        leaf(x,y,z,a,.457+.041*(i%3),(F,G,L)[i%3])
        if i in (2,4,7,8,11,12):
            length = .449 if i%2 else .409
            end = (length*cos(a),length*sin(a),z-.027)
            rod(last,end,.023,G)
            spike(*end,.046,5,i not in (4,8))
    for z in (.39,1.53,2.427):
        pot(0,0,z,[(0,.157),(.042,.157)],W,8)


def runners():
    # A lowered lateral runner held in a row of rooting holes.
    box(0,0,.109,1.91,.656,.218,D)
    for s in sides:
        box(0,.321*s,.24,1.967,.054,.103,H)
        box(.942*s,0,.222,.049,.689,.167,T)
    rod((-.843,.016,.248),(.841,.016,.248),.037,F,6)
    for i in range(5):
        x = (i-2)*.361
        for s in sides:
            box(x,s*.081,.257,.034,.034,.151,H)
        box(x,0,.329,.036,.193,.031,H)
        rod((x,.016,.248),(x+.081,.061,.532),.024,G)
        leaf(x+.071,.061,.525,-.97,.273,G)
        leaf(x+.071,.061,.525,2.25,.307,L)
        leaf(x+.043,.033,.429,-2.27,.203,F)
    for s in sides:
        rod((-.822,s*.23,.204),(-.822,s*.23,.422),.028,T)
        box(-.822,s*.23,.437,.116,.076,.068,W)


def apron():
    # Three woven catch panels with a rear opening around a vine standard.
    for s in sides:
        box(s*.506,.02,.487,.555,1.281,.053,W)
        box(s*.793,.02,.527,.068,1.348,.133,T)
        box(s*.241,.039,.519,.049,1.23,.081,H)
        for y in (-.537,.592):
            box(s*.667,y,.246,.091,.089,.492,D)
            rod((s*.665,y,.133),(s*.286,y,.472),.037,T)
        for j in range(6):
            box(s*.496,.153*j-.416,.514,.457,.028,.016,H)
    box(0,-.482,.485,.489,.291,.052,W)
    box(0,-.621,.533,1.606,.066,.123,T)
    box(0,-.341,.526,.491,.038,.086,H)
    for i in range(8):
        berry(.302+.149*(i%3),-.338+.167*(i//3),.547,.043,R if i%3 else O)


def picker():
    # A reed reach pole with a cord-operated jaw above a cloth pocket.
    box(0,0,.042,.587,.424,.084,D)
    box(0,.051,.196,.198,.202,.268,T)
    rod((0,0,.257),(.141,0,2.128),.041,H,8)
    for z in (.431,.853,1.751):
        x = (z-.257)*.075
        pot(x,0,z,[(0,.058),(.092,.058)],F,8)
    box(.179,-.021,2.047,.179,.113,.137,D)
    rod((.256,-.095,2.069),(.256,.069,2.069),.053,B,8)
    rod((.252,-.012,2.076),(.162,-.017,2.318),.039,M)
    rod((.251,-.025,2.071),(.409,-.027,2.279),.037,M)
    rod((.405,-.026,2.277),(.313,-.023,2.352),.037,M)
    rod((.245,-.039,2.039),(-.123,-.032,.617),.013,W)
    box(-.037,-.029,.605,.238,.072,.089,B)
    pot(.337,0,1.419,[(0,.086),(.391,.206)],W,8)
    pot(.337,0,1.772,[(0,.231),(.067,.231)],B,8)
    pot(.337,0,1.827,[(0,.188),(.019,.188)],D,8)
    spike(.317,-.199,1.802,.039,4,True)


def comb():
    # A fixed comb with a clear working edge above the receiving chute.
    for x in (-.599,.599):
        for y in (-.318,.318):
            box(x,y,.466,.088,.086,.932,D)
        box(x,.019,.673,.109,.813,.091,T)
    box(0,.144,.915,1.366,.461,.089,H)
    box(0,-.129,.962,1.23,.117,.116,F)
    for i in range(15):
        x = (i-7)*.079
        rod((x,-.153,.969),(x,-.246,1.189),.019,W)
    for x in (-.588,.588):
        box(x,-.087,.761,.059,.731,.184,H)
    box(0,-.079,.681,1.184,.704,.047,T)
    box(0,-.427,.704,1.21,.051,.108,D)
    for i in range(3):
        x = -.346 + .316*i
        rod((x,.319,.979),(x,-.209,1.109),.019,F)
        spike(x,-.209,1.109,.038,5,i!=1)
    for i in range(11):
        berry((i-5)*.074,-.289-.052*(i%2),.737,.038,R if i%3 else O)


def treadle():
    # Paired husking cylinders and a stepped foot linkage.
    for s in sides:
        x = s*.461
        box(x,0,.057,.146,1.106,.114,D)
        box(x,.063,.447,.11,.161,.832,T)
        box(x,.074,.827,.143,.632,.162,H)
        box(x,.116,1.037,.078,.074,.349,D)
    for y in (-.073,.211):
        rod((-.559,y,.84),(.559,y,.84),.049,M,8)
        rod((-.421,y,.84),(.421,y,.84),.144,B if y<0 else F,12)
        for j in range(5):
            x = (j-2)*.151
            rod((x-.016,y,.84),(x+.016,y,.84),.154,W,10)
    loft([[(x*u,y*v+.071,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for u,v,z in [(.328,.093,.994),(.593,.381,1.361)]],T)
    box(0,.071,1.362,1.069,.668,.023,D)
    for j in range(8):
        berry((j%4-1.5)*.208,.083+.129*(-1)**j,.413+1,.061,M)
    rod((.532,-.067,.831),(.532,-.201,.677),.029,O)
    rod((.532,-.201,.677),(.531,-.477,.246),.023,M)
    rod((-.542,-.448,.112),(.561,-.448,.112),.038,M,8)
    for x in (-.222,.222,.531):
        rod((x,-.45,.106),(x,-.655,.299),.041,T)
    box(.102,-.639,.304,.961,.192,.068,H)
    box(0,-.113,.413,.922,.339,.066,W)


def flume():
    # Float wash channel with a skimming paddle and overflow spout.
    for s in sides:
        box(s*.682,0,.173,.162,.788,.346,D)
        box(0,s*.355,.526,1.931,.082,.446,T)
        box(0,s*.355,.714,1.988,.092,.074,H)
        box(s*.899,0,.489,.084,.704,.392,T)
        box(-.331,s*.351,.893,.11,.141,.369,B)
    box(0,0,.329,1.854,.699,.069,D)
    box(0,0,.565,1.772,.661,.114,J)
    rod((-.331,-.497,.991),(-.331,.489,.991),.052,H,8)
    for i in range(8):
        a = pi*i/4
        x = -.331 + .366*cos(a)
        z = .991 + .366*sin(a)
        rod((-.331,0,.991),(x,0,z),.034,D)
        rod((x,-.274,z),(x,.274,z),.078,F,4)
    rod((-.332,-.471,.993),(-.115,-.471,.821),.032,O)
    rod((-.115,-.471,.821),(-.115,-.623,.821),.044,D,8)
    for i in range(14):
        berry(.221+.142*(i%5),.186*sin(i*2.342),.637,.038,R if i%3 else L)
    box(.986,0,.58,.322,.236,.081,H)
    for s in sides:
        box(1.041,s*.118,.649,.274,.049,.122,T)


def winnower():
    # Hand fan and vertical grain flue, with two outlets for different weights.
    box(0,0,.059,1.253,.673,.118,D)
    box(.271,.035,.843,.418,.389,1.571,H)
    for s in sides:
        box(.276+s*.216,.018,.814,.047,.443,1.504,T)
    for i in range(3):
        box(.267,-.173,.714+i*.194,.269,.042,.099,F)
    box(-.191,.018,1.133,.69,.446,.151,T)
    rod((-.407,-.257,1.15),(-.407,.222,1.15),.454,D,12)
    rod((-.407,-.281,1.15),(-.407,-.242,1.15),.387,M,12)
    for i in range(6):
        a = pi*i/3
        def blade(t,r):
            return (-.407+cos(a+t)*r,1.15+sin(a+t)*r)
        loft([[(x,y,z) for x,z in [blade(0,.043),blade(.052,.341),blade(.58,.313),blade(.486,.048)]]
              for y in (-.272,-.304)],B if i%2 else J)
    rod((-.407,-.373,1.15),(-.407,-.264,1.15),.089,O,8)
    rod((-.407,-.352,1.15),(-.489,-.356,.937),.029,H)
    rod((-.489,-.356,.937),(-.489,-.511,.937),.042,D,6)
    pot(.271,.035,1.55,[(0,.143),(.287,.391)],T,8)
    pot(.271,.035,1.824,[(0,.353),(.029,.353)],M,8)
    for i in range(9):
        berry(.259+.136*(i%3-1),.035+.131*(i//3-1),1.877,.055,M)
    for s in sides:
        box(.269+s*.101,-.269,.343+.172*s,.159,.317,.079,D)
        box(.269+s*.101,-.317,.385+.172*s,.129,.169,.038,O)


items = {
    standard: ("Climbing pepper standard", "ripe peppercorn spikes", (.304,2.634,.291), (-2.943,1.634,0,0)),
    apron: ("Split berry catch apron", "woven collar", None, (-2.943,1.634,0,0)),
    picker: ("Corded spike picker", "clipping jaw pole", (.406,2.263,.303), (-1.641,1.577,0,0)),
    winnower: ("Peppercorn air separator", "fan flue", (1.254,1.716,.661), (.035,1.544,0,0)),
    flume: ("Floating berry wash flume", "paddle skimmer", (1.936,.752,.734), (2.371,1.528,0,0)),
    runners: ("Pepper runner layering bed", "ground pegs vine", (1.946,.321,.624), (-2.283,-1.418,0,0)),
    comb: ("Pepper spike stripping comb", "stripper teeth berries", (1.316,1.074,.739), (.084,-1.381,0,0)),
    treadle: ("Pepper husking treadle", "rollers pedal", (1.097,1.308,1.128), (2.245,-1.487,0,0)),
}
proxies = {
    "apron": [proxy(s*.516,.269,-.026,.586,.538,1.268) for s in sides]
             + [proxy(0,.251,.475,.443,.502,.32)]
}
route = [(-4.161,0),(4.161,0)]
