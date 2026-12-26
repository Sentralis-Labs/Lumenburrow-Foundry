"""Retro Robot Maintenance Bay. Tools and diagnostic stations."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
theme=["retro","robot","spaceport"]
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
title="Retro Robot Maintenance Bay"
category="structure"


def berth():
    box(0,0,.089,1.96,1.872,.178,17)
    box(0,.764,1.189,1.73,.323,2.342,18)
    for s in (-1,1):
        box(s*.709,.125,.237,.118,1.54,.171,24)
        box(s*.671,.534,1.318,.206,.221,1.616,19)
        for z in (.882,1.218,1.554):
            rod((s*.661,.522,z),(s*.661,.261,z),.102,27,8)
    box(0,.51,2.191,1.543,.226,.215,16)
    for i in range(7):
        box(-.591+i*.197,.379,2.192,.142,.049,.124,24 if i<5 else 22)


def cradle():
    box(0,0,.121,1.825,1.027,.242,17)
    for x in (-.761,.761):
        box(x,0,.743,.308,.511,1.486,19)
        rod((x,0,1.292),(x*.499,0,1.292),.138,31,8)
        rod((x*.576,0,1.292),(x*.414,0,1.292),.283,27,10)
    for y in (-.297,.297):
        box(0,y,.238,.993,.096,.073,28)


def welder():
    pot(0,0,0,[(0,.437),(.126,.462),(.217,.302),(.629,.271)],17,10)
    p=[(0,0,.591),(-.441,0,1.453),(.469,0,1.938),(.913,0,1.241)]
    for i,(a,b) in enumerate(zip(p,p[1:])):
        rod(a,b,.141-i*.023,27,8)
        x,y,z=a
        rod((x,-.207,z),(x,.209,z),.183,18,10)
        rod((x,-.204,z),(x,-.227,z),.104,28,10)
    rod(p[-1],(.913,0,.968),.072,24,7)


def scanner():
    box(0,0,.073,2.294,.904,.146,17)
    for s in (-1,1):
        box(1.034*s,0,1.158,.206,.631,2.316,18)
        for i in range(8):
            box(.929*s,-.077,.401+i*.201,.126,.373,.097,24)
    box(0,0,2.271,2.253,.623,.291,19)
    box(.163,-.173,2.056,.827,.249,.174,16)
    for x in (-.023,.313): rod((x,-.172,2.014),(x,-.172,1.91),.096,29,9)


def rack():
    box(0,.317,.949,1.401,.18,1.898,17)
    for i in range(3):
        z=.067+.589*i
        box(0,0,z,1.405,.812,.133,19)
        for j in range(3):
            x=(j-1)*.431
            box(x,-.031,z+.281,.382,.512,.438,18)
            box(x,-.297,z+.296,.297,.052,.177,16)
            for k in range((i+j)%3+1):
                box(x-.081+.081*k,-.33,z+.295,.054,.021,.099,24 if i!=1 else 28)


def parts():
    for x in (-.791,.791):
        box(x,0,.487,.199,.768,.974,18)
    box(0,0,.986,1.989,.897,.159,17)
    for i in range(4):
        x=-.696+i*.471
        box(x,.031,1.143,.439,.683,.178,22+i%2)
        for j in range(i+1):
            pot(x,-.182+j*.14,1.217,[(0,.064),(.136,.061)],27,7)
        box(x,-.322,1.134,.26,.029,.079,26)


items={
    berth:("Charging berth","contact pins",(1.919,1.635,1.811),(-3.337,2.067,0,0)),
    cradle:("Chassis cradle","rotary clamps",(1.778,1.274,.853),(.037,2.053,0,0)),
    welder:("Welding arm","three joints",(.89,1.481,.609),(3.31,1.998,0,0)),
    scanner:("Inspection arch","scan lights",None,(-3.46,-2.128,0,0)),
    rack:("Battery shelf","power cells",(1.386,1.889,.793),(.105,-2.014,0,0)),
    parts:("Spare parts bench","sorted sockets",(1.91,1.17,.814),(3.473,-2.121,0,0)),
}
proxies={"scanner":[proxy(0,.073,0,2.294,.146,.904),proxy(0,2.164,0,2.253,.503,.623)]+[
    proxy(s*1.001,1.158,0,.289,2.316,.631) for s in (-1,1)]}
route=[(-5.25,0),(5.313,0)]
