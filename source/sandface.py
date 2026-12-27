"""Wind Carved Coastal Dune Faces. Three metre square tiles."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("483031 7d4233 a75136 c67a4d c5996d deb586 ebc89a f6dcb6 fcede2 363e4b 606574 8e9597 345967 59828a 89b2ad b6cec1".split())
theme = ["coast","sand","dunes"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Wind Carved Coastal Dune Faces"


def sand():
    box(0,0,.093,3,3,.186,20)
    box(0,0,.237,2.998,2.998,.126,22)


def bank(x,y,h,w,d,lean=0,c=21):
    rings([(x,y,.275,w,d),(x+lean*.58,y,h*.64+.102,w*.67,d*.66),
           (x+lean,y,h,w*.28,d*.29)],c,7)


def comb():
    sand()
    for i in range(7):
        x = (i-3)*.408
        for s in (-1,1):
            bank(x,s*.997,.571+.173*cos(i+s),.241,.473,.112,21+i%2)


def notch():
    sand()
    for s in (-1,1):
        bank(-.574,s*.98,1.077,.893,.49,.128)
        bank(.871,s*.99,.715,.61,.47,-.226)
        for j in range(3):
            x = s*.173+j*.093
            pot(x,s*.691,.279,[(0,.159),(.132,.068)],25+j,6)


def crescent():
    sand()
    for i in range(9):
        a = tau*i/16
        bank(1.146*cos(a),.741+.497*sin(a),.412+.48*sin(a),.335,.214,0,21+i%2)
    for i in range(3):
        bank((i-1)*.822,-.849,.522,.564,.303,.231,23)


def fins():
    sand()
    for s in (-1,1):
        for i in range(4):
            x = (i-1.5)*.631
            rib(x,s*.986,i)


def rib(x,y,i):
    loft([[(u,y+t,z) for t,z in [(-.463,.266),(.465,.266),(.318,.911),(-.331,.416)]]
          for u in (x-.146,x+.147)],17+i%2)
    bank(x,y,.686,.464,.412,.12,21)


def star():
    sand()
    for i in range(6):
        a = i*tau/6
        for j in range(3):
            r = .307+j*.417
            bank(r*cos(a),r*sin(a),1.581-j*.438,.57-j*.116,.543-j*.107,0,21+i%2)


def blowout():
    sand()
    for i in range(13):
        a = .647+i*.409
        bank(1.071*cos(a),1.044*sin(a),.832-.309*cos(a),.429,.414,.11,21+i%3)
    for x in (.275,.773,1.081):
        pot(x,.073,.283,[(0,.281),(.133,.172)],26,5)


def slip():
    sand()
    for j in range(6):
        x = (j-2.5)*.478
        h = 1.221+.221*cos(j*.944)
        loft([[(u,y,z) for y,z in [(-1.331,.272),(1.493,.272),(.566,h),(.417,h)]]
              for u in (x-.239,x+.239)],21+j%2)
    for i in range(7):
        bank((i-3)*.395,-1.149,.483,.276,.316,.02,23)


def lee():
    sand()
    for i in range(3):
        y = (i-1)*.923
        pot(-.842,y,.276,[(0,.436),(.611,.378),(.843,.181)],25+i,6)
        for j in range(4):
            bank(-.34+j*.477,y,.842-j*.142,.51-j*.071,.406-j*.074,.173,21+i%3)


items = {
    comb: ("Raked ripple passage","foredune comb",None,(-4.5,0,0,0)),
    notch: ("Rocky dune notch","wind gap",None,(-1.5,0,0,0)),
    crescent: ("Crescent sand arms","horseshoe track",None,(1.5,0,0,0)),
    fins: ("Ironstone dune ribs","wind fins",None,(4.5,0,0,0)),
    star: ("Star dune spurs","radiating sand",(3,0.3,3),(-4.5,3,0,0)),
    blowout: ("Horseshoe blowout","erosion bowl",(3,0.3,3),(-1.5,3,0,0)),
    slip: ("Steep lee face","slip slope",(3,0.3,3),(1.5,3,0,0)),
    lee: ("Sheltered sand tails","stone shadows",(3,0.3,3),(4.5,3,0,0)),
}
proxies = {fn.__name__: [proxy(0,0.15,0,3,0.3,.96)]+
           [proxy(0,0.15,s*.99,3,0.3,1.02) for s in (-1,1)] for fn in list(items)[:4]}
for fn in list(items)[:4]:
    proxies[fn.__name__].extend(proxy(0,.478,s*.999,2.961,.356,.838) for s in (-1,1))
proxies["star"] = [proxy(0,.528,0,2.297,1.056,2.086)]
proxies["blowout"] = [proxy(0,.391,0,2.687,.782,2.711)]
proxies["slip"] = [proxy(0,.551,.019,2.865,1.102,2.26)]
proxies["lee"] = [proxy(-.667,.448,0,1.297,.896,2.658),proxy(.664,.283,0,1.31,.566,2.413)]
route = [(-5.629,0),(5.629,0)]
route_height = 1.210
