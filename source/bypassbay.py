from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("202334 343d4b 455967 6b8182 96a49b b8b393 533629 a76b37 e0ad52 257172 419697 7e4233".split())
theme = ["fantasy","waterworks","underground"]
category = "structure"


title = "Bypass Inspection Galleries"


def gallery():
    box(0,0,.09,2,2,.18,18)
    for i in range(5):
        box(.4*(i-2),-.234,.197,.392,1.51,.052,19+i%2)
    rod((-1,.54,1.32),(1,.54,1.32),.262,25,12)
    for x in (-.851,.851):
        box(x,.57,.722,.186,.286,1.17,17)
        box(x,.57,.343,.275,.419,.317,18)
        rod((x-.069,.54,1.32),(x+.069,.54,1.32),.328,23,12)


def lens():
    gallery()
    rod((0,.54,1.32),(0,.094,1.32),.429,18,12)
    rod((0,.12,1.32),(0,.048,1.32),.364,24,12)
    rod((0,.063,1.32),(0,.03,1.32),.301,11,12)
    for i in range(3):
        box(0,.026,1.32+.119*(i-1),.491,.04,.032,20)


def diverter():
    gallery()
    pot(0,.54,.16,[(0,.36),(.19,.36),(.26,.197),(1.12,.197)],23)
    rod((0,.52,1.32),(0,.15,1.32),.224,17,8)
    rod((0,.14,1.32),(.417,.14,1.736),.074,24)
    box(.422,.141,1.731,.157,.146,.162,10)


def ventstack():
    gallery()
    for i in range(3):
        x=(i-1)*.431
        h=.711-.144*i
        pot(x,.541,1.493,[(0,.093),(h,.093),(h+.041,.171),(h+.092,.171)],23,8)
        pot(x,.54,1.55+h,[(0,.12),(.083,.12),(.167,.041)],20,8)


def patch():
    gallery()
    for i in (-1,0,1):
        rod((i*.26-.076,.54,1.32),(i*.26+.076,.54,1.32),.319,27,10)
    for z in (1.19,1.45):
        box(0,.218,z,.894,.15,.119,22)
        for x in (-.26,0,.26):
            rod((x,.193,z),(x,.089,z),.055,24,6)


def sampler():
    gallery()
    box(0,.429,.52,1.23,.576,.207,18)
    for x in (-.381,0,.381):
        pot(x,.296,.61,[(0,.121),(.22,.141),(.28,.084)],26,8)
        rod((x,.528,1.27),(x,.296,.959),.071,24,8)
        rod((x,.296,.977),(x,.296,.823),.042,20,8)
    box(0,.46,.303,.62,.38,.308,17)


def bellows():
    gallery()
    for i in range(7):
        x=.151*(i-3)
        rod((x-.044,.54,1.32),(x+.044,.54,1.32),.383,19 if i%2 else 20,12)
    for z in (.941,1.699):
        box(0,.54,z,1.169,.162,.086,23)


def riser():
    gallery()
    pot(0,.54,1.223,[(0,.319),(.349,.314),(.429,.176),(.966,.176),(1,.271),(1.116,.271)],25)
    rod((0,.54,2.11),(0,.122,2.11),.142,23,10)
    box(0,.181,2.109,.491,.198,.078,24)


def hatch():
    gallery()
    box(0,.403,1.32,1.061,.541,.709,18)
    box(0,.118,1.32,.891,.109,.573,19)
    for x in (-.322,.322):
        for z in (1.15,1.49):
            box(x,.048,z,.087,.082,.089,24)
    for x in (-.161,.161):
        box(x,.031,1.32,.061,.133,.089,22)
    box(0,-.031,1.32,.381,.062,.082,23)


proxies={name:[proxy(0,.11,0,2,.22,2),proxy(0,(h+.22)/2,-.527,2,h-.22,.939)]
         for name,h in zip("lens diverter ventstack patch sampler bellows riser hatch".split(),(1.74,1.82,2.41,1.64,1.65,1.74,2.34,1.69))}


items = {
    lens: ("Sight glass station","port",None,(-3,2.18,0,0)),
    diverter: ("Drop leg diverter","redirect",None,(-1,2.18,0,0)),
    ventstack: ("Staggered air vents","exhaust",None,(1,2.18,0,0)),
    patch: ("Bolted pipe splint","repair",None,(3,2.18,0,0)),
    sampler: ("Three sample draws","testing",None,(-3,-2.18,0,0)),
    bellows: ("Expansion coupling","flex",None,(-1,-2.18,0,0)),
    riser: ("High relief branch","discharge",None,(1,-2.18,0,0)),
    hatch: ("Rectangular cleanout","service",None,(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
