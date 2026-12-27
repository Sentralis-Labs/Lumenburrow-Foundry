"""Small Grain Stands and Seed Heads. Original field sections."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "vegetation"
palette.extend("382825 5b382a 79503b b57e48 c99446 dca94f e8c376 f5daa1 525724 767435 9d9c43 9e452c 5a6064 54768b 9a998d eaddba".split())
theme = ["grain","farm","harvest"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Small Grain Stands and Seed Heads"


def field():
    box(0,0,.057,1.12,.934,.114,17)
    box(0,0,.114,1.116,.898,.039,18)


def stem(x,y,z,c):
    rod((x,y,.109),(x,y,z),.023,c,3)
    rod((x,y,z*.438),(x+.121,y-.183,z*.788),.035,c,3)


def barley():
    field()
    for i in range(4):
        x,y,z = (i-1.5)*.207,(-1)**i*.136,.761+.087*sin(i*3)
        stem(x,y,z,25)
        rod((x,y,z-.074),(x+.084,y,z+.182),.064,21,4)
        for s in (-1,0,1):
            rod((x+.048,y,z+.071),(x+.092+s*.09,y,z+.421),.013,22,3)


def wheat():
    field()
    for i in range(4):
        x,y,z = (i-1.5)*.226,(-1)**i*.116,.846+.138*sin(i*2)
        stem(x,y,z,21)
        for j in range(4):
            pot(x+(-1)**j*.021,y,z-.053+j*.052,[(0,.053),(.087,.041)],22+j%2,4)


def oats():
    field()
    for i in range(3):
        x,y,z = (i-1)*.342,(-1)**i*.098,.962+.141*cos(i*3)
        stem(x,y,z,25)
        for j in range(3):
            u,v = x+.153*cos(j*tau/3),y+.151*sin(j*tau/3)
            rod((x,y,z-.19+j*.084),(u,v,z+.061+j*.039),.014,22,3)
            pot(u,v,z-.076+j*.039,[(0,.019),(.138,.061)],23,4)


def millet():
    field()
    for i in range(5):
        x,y,z = (i-2)*.183,(-1)**i*.139,.919+.273*sin(i*2)
        stem(x,y,z,24)
        rod((x,y,z-.067),(x+.069,y,z+.253),.085,20+i%2,6)
        rod((x,y,z*.315),(x-.113,y+.173,z*.777),.052,25,3)


def rye():
    field()
    for i in range(6):
        x,y,z = (i-2.5)*.142,(-1)**i*.158,1.219+.119*cos(i*2)
        stem(x,y,z,26)
        rod((x,y,z-.078),(x-.136,y,z+.234),.047,19+i%3,5)
        rod((x-.111,y,z+.187),(x-.159,y,z+.353),.012,22,3)


def teff():
    field()
    for i in range(4):
        x,y,z = (i-1.5)*.203,(-1)**i*.092,.599+.122*sin(i)
        stem(x,y,z,25)
        for j in range(3):
            u = x+.119*(j-1)
            rod((x,y,z-.098),(u,y,z+.141),.018,26,3)
            rod((u,y,z+.114),(u+.063,y-.021,z+.247),.028,20+j,3)


def foxtail():
    field()
    for i in range(4):
        x,y,z = (i-1.5)*.21,(-1)**i*.14,.79+.183*cos(i*2)
        stem(x,y,z,24)
        rod((x,y,z-.043),(x,y-.127,z+.104),.072,19,5)
        rod((x,y-.11,z+.089),(x-.063,y-.19,z-.125),.079,20,5)


def spelt():
    field()
    for i in range(3):
        x,y,z = (i-1)*.311,(-1)**i*.088,1.128+.134*cos(i*3)
        stem(x,y,z,21)
        for j in range(5):
            u = x+.031*j
            rod((u,y,z-.044+j*.061),(u+.072,y+(-1)**j*.051,z+.071+j*.061),.041,20+j%3,4)


items = {
    barley: ("Long awned barley","beard grain",(1.12,.134,.934),(-1.68,1.129,0,0)),
    wheat: ("Plump wheat heads","kernel spike",(1.12,.134,.934),(-0.56,1.129,0,0)),
    oats: ("Hanging oat panicles","branched seeds",(1.12,.134,.934),(0.56,1.129,0,0)),
    millet: ("Pearl millet candles","club grain",(1.12,.134,.934),(1.68,1.129,0,0)),
    rye: ("Tall rye stand","slender ears",(1.12,.134,.934),(-1.68,-1.129,0,0)),
    teff: ("Teff seed spray","branching grains",(1.12,.134,.934),(-0.56,-1.129,0,0)),
    foxtail: ("Foxtail millet tassels","hooked ear",(1.12,.134,.934),(0.56,-1.129,0,0)),
    spelt: ("Jointed spelt spikes","grain florets",(1.12,.134,.934),(1.68,-1.129,0,0)),
}
route = [(-1.971,0),(1.971,0)]
