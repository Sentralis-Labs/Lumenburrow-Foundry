"""Gothic Herald Galleries. Original Foundry scenery."""
from source.collision import box as proxy
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["gothic","town","herald"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("191725 312d3d 50495d 696678 d6af69 f3dfb7 521e34 8b2535 f4c663 433f4e b7a69a c23f4d".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def point(x,y,z,w,h,c,r):
    bend([(x+w*t,y,z+h*v) for t,v in [(-1,0),(-.72,.54),(0,1),(.72,.54),(1,0)]],r,c)


def finial(x,y,z,h=.48):
    pot(x,y,z,[(0,.091),(.21*h,.134),(h,.018)],T,6)
    pot(x,y,z+.047,[(0,.139),(.054,.147)],P,6)


def platform():
    box(0,0,.06,3,2.214,.12,D)
    for i in range(5):
        box(0,(i-2)*.441,.133,3,.438,.054,I if i%2 else H)
    box(0,-.936,.281,2.992,.281,.258,O)


def shield(x,y,z,r,c):
    loft([[(x+r*u,v,z+r*t) for u,t in [(0,-1.23),(.861,-.41),(.861,.731),(-.861,.731),(-.861,-.41)]]
          for v in (y+.054,y-.061)],c)
    box(x,y-.064,z,r*.22,.043,r*1.518,P)
    box(x,y-.064,z+.174*r,r*1.323,.041,r*.211,P)

title = "Gothic Herald Galleries"

def proclaim():
    platform()
    for s in sides:
        box(s*.899,-.933,.667,1.057,.109,.603,I)
        point(s*.881,-1.021,.522,.376,.324,T,.061)
    box(0,-.849,.801,.786,.462,.931,O)
    box(0,-.876,1.313,.921,.574,.147,B)
    box(0,-.835,1.389,.733,.346,.042,W)
    shield(0,-1.114,.94,.313,F)


def trumpet():
    platform()
    box(0,-.93,.989,2.926,.115,.119,I)
    for i in range(4):
        x=(i-1.5)*.681
        box(x,-.948,.986,.131,.131,1.229,O)
        rod((x,-.934,1.038),(x,-.934,1.841),.053,P,8)
        pot(x,-.934,1.811,[(0,.077),(.286,.223)],G,8)
        pot(x,-.934,2.088,[(0,.174),(.019,.166)],S,8)
        shield(x,-1.043,1.362,.193,C if i%2 else F)


def scroll():
    platform()
    for x in sides:
        box(1.14*x,-.921,1.481,.163,.223,2.287,I)
        finial(1.14*x,-.921,2.592)
    box(0,-.914,1.681,2.229,.083,1.481,F)
    for z in (1.012,2.381):
        rod((-1.242,-1.027,z),(1.242,-1.027,z),.096,T,8)
    box(0,-.983,1.689,1.802,.055,1.307,W)
    for s in sides:
        rod((s*.626,-1.011,1.308),(s*.626,-1.073,1.308),.138,C,8)


def pennants():
    platform()
    box(0,-.906,.931,2.949,.139,.127,I)
    for i in range(5):
        x=(i-2)*.539
        z=2.963-abs(i-2)*.279
        rod((x,-.874,.359),(x,-.874,z),.061,T,8)
        finial(x,-.874,z-.221)
        box(x,-.913,z-.742,.453,.08,.949,F if i%2 else S)
        shield(x,-.982,z-1.213,.252,C)


def chime():
    platform()
    for s in sides:
        box(.869*s,-.879,1.146,.234,.278,1.599,H)
        finial(.869*s,-.879,1.911,.681)
    point(0,-.884,1.926,.884,1.096,O,.134)
    box(0,-.881,2.089,1.768,.136,.162,I)
    rod((0,-.887,1.754),(0,-.887,2.106),.067,P,8)
    pot(0,-.887,1.431,[(0,.288),(.341,.153)],P,10)
    pot(0,-.887,1.348,[(0,.315),(.097,.291)],G,10)
    rod((0,-.887,.998),(0,-.887,1.423),.031,T)
    box(0,-.886,.921,2.98,.139,.123,H)


def drape():
    platform()
    box(0,-.894,1.212,2.971,.216,.142,O)
    for i in range(13):
        x=(i-6)*.213
        z=.211+.055*abs(i-6)
        box(x,-1.034+.028*(i%2),(z+1.23)/2,.216,.117,1.23-z,F if i%2 else S)
        box(x,-1.04+.028*(i%2),z+.073,.217,.128,.071,P)
    for x in sides:
        box(1.339*x,-.884,.781,.141,.147,.871,T)
        finial(1.339*x,-.889,1.261)


def crest():
    platform()
    box(0,-.936,.943,2.856,.141,1.126,H)
    for x in sides:
        for j in range(3):
            point((.613+j*.287)*x,-1.047,.68,.127,.598,T,.043)
    shield(0,-1.016,1.131,.592,F)
    point(0,-.915,1.412,.602,.77,H,.073)


def beacon():
    platform()
    box(0,-.933,.716,2.917,.087,.658,I)
    for s in sides:
        x=1.194*s
        box(x,-.924,1.278,.197,.231,1.852,O)
        pot(x,-.929,2.153,[(0,.194),(.161,.232)],T,8)
        pot(x,-.929,2.301,[(0,.184),(.421,.161)],G,8)
        pot(x,-.929,2.71,[(0,.227),(.398,.043)],O,8)
    for i in range(3):
        shield((i-1)*.61,-1.019,.739,.216,F)


items = {
    proclaim: ("City proclamation desk","lectern",None,(-4.5,2.44,0,0)),
    trumpet: ("Fanfare horn mounts","brass",None,(-1.5,2.44,0,0)),
    scroll: ("Charter scroll display","notice",None,(1.5,2.44,0,0)),
    pennants: ("Standard gallery","flags",None,(4.5,2.44,0,0)),
    chime: ("Town crier bell bay","bell",None,(-4.5,-2.44,0,0)),
    drape: ("Scalloped state hanging","cloth",None,(-1.5,-2.44,0,0)),
    crest: ("Civic crest balcony","shield",None,(1.5,-2.44,0,0)),
    beacon: ("Twin lantern gallery","light",None,(4.5,-2.44,0,0)),
}
proxies = {fn.__name__:[proxy(0,.08,0,3,.16,2.214),proxy(0,.706,.91,2.974,1.092,.427)] for fn in items}
for fn in (trumpet,scroll,pennants,chime):
    proxies[fn.__name__].append(proxy(0,1.988,.928,2.722,1.451,.367))
proxies["beacon"].extend(proxy(1.194*s,2.105,.928,.412,1.773,.413) for s in sides)
route = [(-6.01,0),(6.01,0)]
