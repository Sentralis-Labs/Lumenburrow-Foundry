from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["orchard","farm","nursery"]
category = "structure"


title = "Orchard Scion Storage and Records"


def twig(x,y,z,h):
    rod((x,y,z),(x,y,h+z),.023,17,6)
    for s in (-1,1):
        a=h*.66+z+h*.14*s
        rod((x,y,a),(x+.076*s,y-.04,a+.101),.019,18,5)
        pot(x+.07*s,y-.039,a+.087,[(0,.031),(.068,.012)],24,5)


def sandcase():
    box(0,0,.172,1.391,.796,.344,18)
    for i in (-1,0,1):
        x=i*.441
        box(x,0,.349,.389,.719,.047,21)
        for j in range(3):
            twig(x-.082+.073*j,(j-1)*.206,.361,.494+.091*((j-i)%3))
        box(x,-.409,.214,.249,.054,.121,24+i)
        box(x,-.439,.214,.141,.026,.067,22)


def vault():
    for x in (-.676,.676):
        box(x,0,.834,.167,.931,1.668,17)
    box(0,.403,.813,1.327,.122,1.621,18)
    for i in range(4):
        z=.203+.354*i
        box(0,0,z,1.303,.861,.102,20)
        y=-.303 if i==2 else -.067
        box(0,y,z+.127,1.158,.746,.183,24)
        for j in (-1,0,1):
            rod((j*.358,y-.37,z+.119),(j*.358,y-.429,z+.119),.047,29,8)
    box(0,0,1.716,1.674,1.027,.162,23)


def humid():
    pot(0,0,0,[(0,.317),(.083,.378),(.782,.432),(.917,.353)],18,10)
    for z,r in ((.212,.418),(.716,.451)):
        pot(0,0,z,[(0,r),(.067,r)],30,10)
    for i in range(7):
        x=(i-3)*.078
        twig(x,(i%2-.5)*.193,.906,.54+.119*(i%3))
    pot(0,0,1.137,[(0,.316),(.102,.299)],20,10)


def roll():
    box(0,0,.022,.834,.524,.044,24)
    rod((-.398,-.286,.084),(-.398,.283,.084),.081,23,8)
    for i in range(6):
        x=-.272+i*.118
        rod((x,-.209,.049),(x,.226,.049),.022,18,6)
        box(x,-.137,.084,.102,.114,.039,21 if i%2 else 20)
    box(.032,.08,.069,.736,.067,.027,17)


def book():
    box(0,0,.042,.482,.32,.084,17)
    box(0,0,.087,.447,.303,.042,21)
    for i in range(3):
        box(.019,-.111+i*.103,.11,.389,.019,.014,24)
    for i in range(4):
        box(.072*i-.12,.152,.096,.041,.054,.016,27+i%3)
    for y in (-.101,0,.101):
        rod((-.223,y,.063),(-.223,y,.128),.022,29,8)


def gauge():
    box(0,0,.102,1.392,.746,.204,19)
    for i in range(6):
        x=(i-2.5)*.217
        h=.401+.191*i
        box(x,.104,.18+h/2,.166,.131,h,23+i%2)
        for j in range(i+1):
            box(x,.032,.427+.174*j,.116,.026,.031,21)
        box(x,-.216,.287,.187,.287,.19,17)
        pot(x,-.228,.376,[(0,.042+i*.007),(.021,.042+i*.007)],29,8)


def dispatch():
    box(0,0,.127,1.392,.864,.254,17)
    for y in (-.33,0,.33):
        box(0,y,.446,1.312,.094,.656,18)
    for i in range(4):
        x=(i-1.5)*.327
        for y in (-.151,.151):
            box(x,y,.517,.286,.229,.562,21)
            box(x,y,.826,.289,.233,.076,24+i%3)
            rod((x-.081,y,.851),(x,y,.999),.024,17)
            rod((x+.081,y,.851),(x,y,.999),.024,17)


def register():
    for x in (-.69,.69):
        box(x,0,.103,.258,.813,.206,17)
        box(x,0,1.023,.104,.18,1.938,18)
    box(0,0,1.282,1.423,.167,1.128,24)
    for i in range(5):
        x=.264*(i-2)
        box(x,-.086,1.293,.215,.039,.924,21)
        for j in range(4):
            box(x,-.116,1.003+.174*j,.061+.037*((i+j)%3),.039,.061,18)
    box(0,0,1.942,1.631,.417,.118,23)



items = {
    sandcase: ("Moist sand cutting bins","hold",(1.39,1.08,0.84),(-3,2.18,0,0)),
    vault: ("Insulated scion drawers","cellar",(1.53,1.79,1.01),(-1,2.18,0,0)),
    humid: ("Bound cutting barrel","bundle",(0.86,1.7,0.86),(1,2.18,0,0)),
    gauge: ("Stem length comparator","grade",(1.39,1.55,0.74),(3,2.18,0,0)),
    dispatch: ("Tagged shipment caddy","ship",(1.39,1,0.86),(-3,-2.18,0,0)),
    register: ("Parent tree register","records",(1.48,2,0.44),(-1,-2.18,0,0)),
    roll: ("Cutting sample wrap","cloth",None,(1,-2.18,0,0)),
    book: ("Graft season notebook","notes",None,(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
