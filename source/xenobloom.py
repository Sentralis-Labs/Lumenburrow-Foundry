"""Painted Alien Garden. Striped stems, spotted bracts and radial blossoms."""
from source.mesh import pot,rod,faces,palette
from math import sin,cos,pi
palette.extend("211936 453361 694aa0 9976ce 1b4657 187877 38beb2 9ff7ce 772557 b5336e ed5580 ff9484 ffd257 fff2bc 99d454 427553".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


title="Painted Alien Garden"
category="vegetation"
theme=["painted","alien","garden"]


def bell():
    paint(0,0,0,[(0,.22),(.21,.101),(1.44,.062)],[[20],[21,22]])
    for s,h in [(-1,1.63),(1,1.291)]:
        rod((0,0,h-.28),(.398*s,0,h),.061,22,6)
        paint(.406*s,0,h-.581,[(0,.281),(.134,.206),(.439,.207),(.599,.063)],[[28,29],[25,26],[24,26]],9)
        pot(.406*s,0,h-.686,[(0,.041),(.12,.083)],28,6)


def curl():
    path=[(0,.07),(-.19,.71),(-.12,1.1),(.241,1.27),(.544,1.029),(.463,.753),(.296,.734)]
    pot(0,0,0,[(0,.217),(.186,.134)],20,7)
    for i,(a,b) in enumerate(zip(path,path[1:])):
        rod((a[0],0,a[1]),(b[0],0,b[1]),.131-i*.011,[21,22,23,22,21,20][i],6)
    paint(.244,0,.619,[(0,.049),(.114,.139),(.238,.078)],[[26,27],[28]],7)


def rosette():
    for i in range(7):
        t=i*2*pi/7
        x,y=.345*cos(t),.345*sin(t)
        paint(x,y,.046,[(0,.071),(.121,.222),(.269,.081)],[[24,25],[26,27,28]],6)
    paint(0,0,0,[(0,.214),(.24,.221),(.397,.163),(.43,.07)],[[20],[28,29],[28]],8)


def fan():
    pot(0,0,0,[(0,.251),(.28,.115)],21,6)
    for i in range(-2,3):
        x,z=.29*i,1.06-.109*i*i
        rod((0,0,.17),(x,0,z),.068,20+i%3,4)
        paint(x,0,z-.12,[(0,.053),(.156,.159),(.308,.04)],[[18,19],[22,23]],6)
        rod((x,-.055,z+.03),(x,-.173,z+.03),.073,28,5)


def bulbs():
    for i,(x,y,h,r) in enumerate([(0,0,1.2,.289),(-.348,-.091,.783,.202),(.326,-.161,.575,.224),(.121,.323,.904,.18)]):
        paint(x,y,0,[(0,r*.41),(.32*h,r),(.69*h,r*.94),(.91*h,r*.39),(h,r*.27)],[[17,18],[18,19],[25,26],[28]],8)


def horn():
    paint(0,0,0,[(0,.252),(.37,.146),(1.04,.099),(1.351,.245),(1.553,.58),(1.682,.647)],[[20],[21,22],[22,23],[25,26],[27,28]],12)
    pot(0,0,1.681,[(0,.531),(.005,.531)],24,12)
    for i in range(5):
        t=2*pi*i/5
        pot(.29*cos(t),.29*sin(t),1.68,[(0,.045),(.19,.062),(.245,.027)],28,6)


items={
    bell:("Lantern bells","hanging twin",(.284,1.35,.267),(-2.38,1.68,0,0)),
    curl:("Fiddle tendril","curl bud",(.42,1.07,.216),(0,1.61,0,0)),
    rosette:("Sunspot rosette","spreading petals",(.818,.29,.811),(2.4,1.68,0,0)),
    fan:("Watchful fan","eye fronds",(.509,.901,.289),(-2.32,-1.6,0,0)),
    bulbs:("Dusk bulbs","cluster violet",(.729,.78,.618),(0,-1.64,0,0)),
    horn:("Trumpet tree","stamen crown",(.321,1.49,.32),(2.421,-1.67,0,0)),
}
route=[(-4.2,0),(4.22,0)]
