"""Painted Coastal Sailing Fleet. Waterline at zero, bow along positive X."""
from source.mesh import loft
from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


title="Painted Coastal Sailing Fleet"
theme=["painted","coastal","sail"]
category="vehicle"


def hull(l,w,h,c,y=0):
    def ring(s,z):
        return [(l*x*s,y+w*b*s,z*h) for x,b in [(-.5,-.31),(-.27,-.5),(.22,-.5),(.509,-.048),(.509,.048),(.22,.5),(-.27,.5),(-.5,.31)]]
    start=len(faces)
    loft([ring(.813,0),ring(.965,.618),ring(1,.854),ring(1,1)],22)
    for j,colors in enumerate(((20,21,20,21),(c,),(27,23))):
        for i in range(8):
            k=start+2+j*8+i
            faces[k]=(faces[k][0],colors[i%len(colors)])
    for i in range(-3,4):
        box(l*i*.091,y,h,l*.086,w*(.84 if i<3 else .68),.042,23 if i%3==0 else 22)


def sail(x,z,h,w,c,rake,top=.118,y=0):
    rod((x,y,z-.04),(x,y,z+h+.34),.061,20,7)
    box(x+.152,y,z+h+.228,.36,.048,.146,27)
    def edge(t):
        b=x+rake*t
        a=b-w*(1+(top-1)*t)
        return [(a,y-.048,z+.247+t*(h-.247)),(b,y-.048,z+.247+t*(h-.247)),
                (b,y+.048,z+.247+t*(h-.247)),(a,y+.048,z+.247+t*(h-.247))]
    start=len(faces)
    loft([edge(t) for t in (0,.09,.14,.44,.528,.865,1)],c)
    for j,color in enumerate((c,27,31,c,23,c)):
        for i in (1,3):
            k=start+2+j*4+i
            faces[k]=(faces[k][0],color)
    rod((x-w-.078,y,z+.241),(x+.085,y,z+.241),.056,21,6)
    rod((x,y,z+.256),(x+rake,y,z+h),.052,20,5)


def skiff():
    hull(3.19,1.246,.47,25)
    sail(.424,.47,2.76,1.81,25,0)
    rod((.428,0,3.142),(1.49,0,.458),.023,20,5)


def ketch():
    hull(5.42,1.854,.882,28)
    sail(-1.382,.882,2.452,1.038,28,.074,.58)
    sail(.885,.882,3.914,2.108,29,.14,.353)
    for s in (-1,1):
        for i in range(5):
            box(-1.312+i*.612,s*.889,.603,.263,.094,.131,16)
        rod((.885,0,4.671),(2.515,s*.16,.86),.027,21,5)


def ferry():
    hull(4.96,1.683,.638,24)
    sail(1.21,.638,2.922,1.405,24,-.197,.641)
    for s in (-1,1):
        for x in (-1.97,-.658):
            box(x,s*.529,1.14,.086,.087,1.05,20)
        box(-1.315,s*.486,.845,1.62,.179,.406,21)
    box(-1.321,0,1.672,1.715,1.35,.107,25)
    for i in range(4):
        box(-1.975+.419*i,0,1.727,.189,1.36,.046,31)


def twin():
    for y in (-.853,.853):
        hull(3.815,.518,.456,30,y)
    for i in range(8):
        box(-1.28+i*.324,0,.55,.301,1.893,.158,22 if i%2 else 21)
    sail(.776,.628,3.457,2.245,30,-1.094)
    rod((.776,0,3.954),(1.117,-.866,.45),.029,20,5)
    rod((.776,0,3.954),(1.117,.866,.45),.029,20,5)


def trader():
    hull(5.8,2.113,.944,17)
    sail(-.12,.944,4.176,.961,17,-.756,1.942)
    for x in (.63,1.46):
        for y in (-.453,.453):
            paint(x,y,.941,[(0,.294),(.134,.345),(.623,.347),(.762,.302)],[(20,),(21,22),(20,)],8)
    box(-1.894,0,1.213,1.286,1.425,.526,20)
    box(-1.894,0,1.524,1.415,1.496,.131,27)
    for i in range(3):
        box(-2.248+i*.359,-.715,1.214,.216,.054,.227,26)


def cutter():
    hull(4.428,1.484,.689,27)
    sail(.062,.689,3.562,2.041,29,0,.291)
    sail(1.946,.689,2.635,1.581,25,-1.293,.145)
    rod((1.236,0,.682),(2.86,0,1.043),.061,21,6)
    rod((2.845,0,1.041),(.061,0,4.261),.026,20,5)


items={
    skiff:("Lagoon skiff","dinghy sail",(2.88,.47,1.095),(-6.42,2.57,0,0)),
    ketch:("Ruby ketch","twin mast",(4.95,.882,1.681),(0,2.57,0,0)),
    ferry:("Canopy ferry","passenger deck",(4.46,.638,1.526),(6.42,2.57,0,0)),
    twin:("Sunset catamaran","twin hull",(3.27,.628,2.117),(-6.42,-2.57,0,0)),
    trader:("Barrel trader","merchant cargo",(5.33,.944,1.924),(0,-2.57,0,0)),
    cutter:("Gold reef cutter","bowsprit jib",(4.012,.689,1.323),(6.42,-2.57,0,0)),
}
route=[(-9.885,0),(9.953,0)]
