"""Cereal Field Conditions and Harvest Aftermath. Original field sections."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("382825 5b382a 79503b b57e48 c99446 dca94f e8c376 f5daa1 525724 767435 9d9c43 9e452c 5a6064 54768b 9a998d eaddba".split())
theme = ["grain","farm","harvest"]


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Cereal Field Conditions and Harvest Aftermath"


def soil():
    box(0,0,.099,2,1.731,.198,17)
    for y in (-.586,0,.586):
        box(0,y,.202,2,.521,.061,18)


def furrows():
    soil()
    for j in range(5):
        x = (j-2)*.381
        loft([[(u,y,z) for u,z in [(x-.187,.198),(x-.061,.373),(x+.061,.373),(x+.187,.198)]]
              for y in (-.841,.841)],19)
        for i in range(5):
            pot(x,-.612+.302*i,.357,[(0,.049),(.074,.058)],21,5)


def washed():
    soil()
    for s in (-1,1):
        for i in range(7):
            x = (i-3)*.267
            y = s*(.438+.087*cos(i))
            pot(x,y,.186,[(0,.178),(.176,.164),(.319,.081)],19+i%2,5)
    for i in range(9):
        x = (i-4)*.19
        pot(x,.103*sin(i*1.33),.193,[(0,.191),(.087+.006*(i%2),.146)],29,7)


def lodged():
    soil()
    for i in range(5):
        for j in range(5):
            x,y = -.881+i*.273,-.622+j*.279
            rod((x,y,.193),(x+.196,y,.573),.031,25)
            rod((x+.179,y,.548),(x+.476,y+.101,.562),.029,20)
            rod((x+.453,y+.096,.56),(x+.689,y+.134,.469),.062,22,5)


def scorched():
    soil()
    for i in range(7):
        for j in range(5):
            x,y = (i-3)*.257,(j-2)*.319
            h = .42+.353*sin(i+j)**2
            if i+j<5:
                pot(x,y,.198,[(0,.188),(.07,.161)],16,6)
            rod((x,y,.199),(x+.052,y,h),.039,16 if i+j<6 else 20,5)
            rod((x+.042,y,h-.092),(x-.104,y+.037,h+.097),.024,16 if i+j<6 else 19)


def stubble():
    soil()
    for i in range(8):
        for j in range(5):
            x,y = (i-3.5)*.235,(j-2)*.321
            pot(x,y,.191,[(0,.059),(.137+.087*cos(i-j)**2,.039)],21,5)
    for i in range(9):
        x = (i-4)*.19
        rod((x,-.51,.218),(x+.153,.471,.292),.028,22)


def tracks():
    soil()
    for s in (-1,1):
        y = s*.419
        box(0,y,.224,2,.312,.059,16)
        for i in range(8):
            x = (i-3.5)*.241
            rod((x-.069,y-.142,.248),(x+.069,y+.142,.249),.048,19)
        for i in range(11):
            x = (i-5)*.171
            rod((x,s*.723,.213),(x-.061,s*.716,.529+.181*sin(i)),.047,21,5)


def windrow():
    soil()
    for i in range(13):
        y = (i-6)*.077
        z = .254+.269*(1-abs(i-6)/6)
        rod((-.932,y,z),(.941,y+.016,z+.024),.101,20+i%4,6)
    for i in range(11):
        x = (i-5)*.173
        for s in (-1,1):
            rod((x,s*.717,.198),(x-.131,s*.791,.396),.033,21)


def glean():
    soil()
    for i in range(12):
        x,y = .686*cos(i*2.31),.61*sin(i*1.43)
        rod((x-.203,y,.223),(x+.142,y+.077,.282),.023,20)
        rod((x+.127,y+.067,.272),(x+.269,y+.128,.258),.048,22,5)
    for x in (-.451,.143,.639):
        rod((x,.079,.213),(x,-.127,1.052),.031,25)
        rod((x,-.119,1.016),(x+.114,-.117,1.249),.068,21,5)


items = {
    furrows: ("Freshly drilled grain","seed bed",(2,.246,1.731),(-3,1.508,0,0)),
    washed: ("Washed field channel","rain damage",(2,.246,1.731),(-1,1.508,0,0)),
    lodged: ("Wind lodged cereal","crop lodging",(2,.246,1.731),(1,1.508,0,0)),
    scorched: ("Scorched grain margin","burn zone",(2,.246,1.731),(3,1.508,0,0)),
    stubble: ("Short cut stubble","harvest aftermath",(2,.246,1.731),(-3,-1.508,0,0)),
    tracks: ("Wheel compressed row","rut soil",(2,.246,1.731),(-1,-1.508,0,0)),
    windrow: ("Loose straw windrow","swath crop",(2,.246,1.731),(1,-1.508,0,0)),
    glean: ("Missed harvest heads","gleaning",(2,.246,1.731),(3,-1.508,0,0)),
}
route = [(-3.520,0),(3.520,0)]
