from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","moth","sanctuary"]


title="Gothic Stained Glass Moths"
category="equipment"


def torso(h):
    pot(0,0,0,[(0,.177),(.049,.171),(.082,.075)],18,8)
    pot(0,0,.073,[(0,.043),(h-.068,.022)],29,6)
    pot(0,0,h-.206,[(0,.021),(.232,.057),(.391,.034)],16,7)
    pot(0,0,h+.137,[(0,.039),(.051,.062),(.097,.026)],29,6)
    for s in (-1,1):
        rod((0,0,h+.19),(s*.094,0,h+.313),.009,21,4)


def panel(points,c,trim=29):
    # Convex outline in the XZ plane. The taper leaves a lead border.
    x=sum(u for u,v in points)/len(points)
    z=sum(v for u,v in points)/len(points)
    for s in (-1,1):
        area=sum(a*d-b*c for (a,b),(c,d) in zip(points,points[1:]+points[:1]))
        def ring(r,y):
            return [(s*(x+r*(u-x)),y,z+r*(v-z)) for u,v in points[::s if area>0 else -s]]
        loft([ring(1,.018),ring(1,-.018)],trim)
        loft([ring(.846,-.018),ring(.564,-.042)],c)


def eye(x,z,r,c,depth=.051):
    for s in (-1,1):
        rod((s*x,-.024,z),(s*x,-depth,z),r,c,6)


def luna():
    torso(.447)
    panel([(.019,.478),(.353,.518),(.479,.758),(.25,.719),(.028,.565)][::-1],31)
    panel([(.023,.463),(.269,.491),(.208,.283),(.068,.318)],32)
    for s in (-1,1):rod((s*.171,0,.341),(s*.236,0,.112),.019,29,4)
    eye(.259,.607,.042,29)


def ruby():
    torso(.372)
    panel([(.019,.383),(.057,.501),(.226,.689),(.341,.566),(.31,.429)],27,18)
    panel([(.014,.378),(.259,.41),(.368,.268),(.202,.126),(.052,.194)],26,18)
    eye(.181,.283,.058,29)


def comet():
    torso(.532)
    panel([(.023,.577),(.039,.668),(.348,.759),(.465,.674),(.211,.532)],34)
    panel([(.026,.503),(.191,.516),(.153,.279),(.089,.097),(.041,.282)],35)
    eye(.243,.65,.052,32)


def ember():
    torso(.412)
    panel([(.027,.428),(.034,.507),(.132,.751),(.261,.634),(.187,.469)],28,16)
    panel([(.019,.415),(.195,.456),(.42,.477),(.379,.328),(.188,.27),(.037,.319)],27,16)
    eye(.161,.585,.043,23)


def frost():
    torso(.421)
    panel([(.026,.429),(.079,.589),(.338,.681),(.445,.541),(.33,.451)],32,20)
    panel([(.016,.412),(.305,.432),(.269,.271),(.073,.17)],34,20)
    eye(.229,.541,.071,16)
    eye(.229,.541,.036,23,.059)


def dusk():
    torso(.375)
    panel([(.019,.438),(.063,.548),(.393,.581),(.456,.473),(.29,.411)],35,18)
    panel([(.018,.412),(.157,.398),(.231,.252),(.169,.101),(.061,.202)],30,18)
    eye(.307,.504,.039,28)


items={
    luna:("Moon streamer","luna",(.728,.658,.247),(-1.527,1.257,0,0)),
    ruby:("Ruby emperor","emperor",(.671,.596,.236),(0,1.257,0,0)),
    comet:("Comet swallowtail","comet",(.536,.747,.233),(1.527,1.257,0,0)),
    ember:("Ember hawk","ember",(.589,.636,.219),(-1.527,-1.257,0,0)),
    frost:("Frost eyespot","frost",(.701,.615,.245),(0,-1.257,0,0)),
    dusk:("Twilight pennant","dusk",(.582,.566,.226),(1.527,-1.257,0,0)),
}
route=[(-2.291,0),(2.292,0)]
