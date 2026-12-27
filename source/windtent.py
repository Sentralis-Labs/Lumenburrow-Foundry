from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("2e2434 582f32 81402a a95737 cc7541 e19e53 efc578 ffe5b4 122f5a 22518c 487abc 8a1e2b ad352e d84932 e18b22 fff1d9".split())
category="structure"
theme=["painted","caravan","tent"]


title="Painted Guest Tents and Windbreaks"


def band(x,y,z,w,c,n=6):
    box(x,y,z,w,.083,.216,c)
    for i in range(n):
        X=x+w*((i+.5)/n-.5)
        rod((X,y-.068,z),(X,y-.021,z),min(.127,w/n*.47),23 if i%2 else 30,4)


def posts(h):
    for x in (-1.164,1.164):
        for y in (-.746,.746):
            pot(x,y,0,[(0,.117),(.18,.115),(.28,.073),(h,.072)],18,6)


def pavilion():
    posts(2.15)
    loft([[(s*w,t*d,z) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
          for z,w,d in ((1.942,1.382,.914),(2.151,1.352,.875),(2.921,.183,.122))],28)
    band(0,-.911,2.013,2.763,25,8)
    for x in (-1.16,1.16):
        box(x,0,1.037,.089,1.534,1.951,23)
    box(0,.74,1.11,2.357,.12,2.061,21)


def ridge():
    posts(1.412)
    for s in (-1,1):
        loft([[(-1.34,s*y,z),(1.34,s*y,z),(1.34,s*y,z+.156),(-1.34,s*y,z+.156)]
              for y,z in (((.913,1.125),(0,2.589)) if s>0 else ((0,2.589),(.913,1.125)))],23)
        box(0,s*.744,.586,2.456,.091,1.172,25)
    band(0,-.812,.841,2.422,28,8)
    rod((-1.419,0,2.688),(1.418,0,2.688),.107,18,6)


def bell():
    pot(0,0,0,[(0,.934),(1.422,.754),(2.422,.087)],21,10)
    for z,r in ((.19,.92),(1.296,.797)):
        pot(0,0,z,[(0,r),(.157,r-.018)],28,10)
    for i in range(10):
        a=tau*i/10
        rod((.771*cos(a),.771*sin(a),1.39),(0,0,2.48),.048,23)
    box(0,-.793,.692,.582,.182,1.383,24)
    band(0,-.902,1.243,.582,28,3)


def guest():
    posts(2.256)
    for i in range(8):
        x=(i-3.5)*.331
        box(x,0,2.235,.337,1.837,.144,28 if i%2 else 23)
    band(0,-.917,2.181,2.668,24,8)
    for x in (-.938,.938):
        box(x,.746,1.175,.543,.112,2.036,24)
        box(x,.116,.256,.627,1.331,.512,18)
        box(x,.116,.547,.65,1.337,.125,29)
    box(0,.751,.551,1.533,.12,.881,21)


def shield():
    box(0,0,.097,2.394,.161,.194,17)
    for i in range(5):
        x=(i-2)*.56
        y=.09*(i-2)**2-.214
        box(x,y,.068,.306,.891,.136,18)
        box(x,y,.881,.583,.108,1.718,23 if i%2 else 29)
        band(x,y-.079,1.448,.579,25,2)
        rod((x,y+.384,.083),(x,y,1.432),.077,17)


def stake():
    for x in (-1.127,0,1.127):
        box(x,0,.061,.169,1.318,.122,17)
        rod((x,-.553,.063),(x,.512,1.932),.084,18)
        rod((x,.554,.072),(x,.324,1.58),.065,18)
    for i in range(6):
        y=-.519+.171*i
        z=.234+.297*i
        box(0,y,z,2.297,.202,.326,24 if i%2 else 25)
    band(0,-.063,1.121,2.369,29,8)


def rest():
    posts(1.761)
    box(0,.732,.917,2.397,.108,1.793,28)
    box(0,0,.229,2.404,1.583,.458,18)
    box(0,0,.474,2.437,1.584,.122,23)
    for x in (-1.113,1.113):
        box(x,0,1.091,.148,1.573,1.176,21)
    band(0,-.798,.282,2.411,24,8)


def screen():
    for x in (-1.157,1.157):
        box(x,0,.073,.218,1.437,.146,17)
        pot(x,0,.102,[(0,.113),(2.226,.094)],18,8)
    box(0,0,2.039,2.53,.167,.195,20)
    for i in range(7):
        x=(i-3)*.307
        h=1.808-.107*abs(i-3)
        box(x,0,2.044-h/2,.294,.103,h,28+i%2)
        band(x,-.082,2.209-h,.296,24,1)


items={
    pavilion:("Ceremonial guest tent","pyramid",(2.523,2.417,1.626),(-4.5,1.8,0,0)),
    bell:("Round steppe tent","radial",(1.591,2.173,1.647),(-1.5,1.8,0,0)),
    ridge:("Long ridge shelter","slope",(2.597,2.006,1.624),(1.5,1.8,0,0)),
    guest:("Striped reception shade","benches",(2.513,2.184,1.689),(4.5,1.8,0,0)),
    shield:("Faceted gust screen","props",(2.651,1.622,.937),(-4.5,-1.8,0,0)),
    stake:("Raked wind baffle","stripes",(2.222,1.656,1.076),(-1.5,-1.8,0,0)),
    rest:("Open sky rest booth","platform",(2.322,1.471,1.462),(1.5,-1.8,0,0)),
    screen:("Hanging wind strips","beam",(2.371,2.071,.71),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
