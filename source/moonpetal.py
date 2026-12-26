from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","thornwood","garden"]



title="Gothic Night Garden Plants"
category="vegetation"


def leaf(x,y,z,a,r,h,c):
    u,v=cos(a),sin(a)
    def ring(t,w):
        return [(x+u*r*t+v*s*w,y+v*r*t-u*s*w,z+h*t+k*w*.53) for s,k in [(0,1),(1,0),(0,-1),(-1,0)]]
    loft([ring(0,.027),ring(.491,.112),ring(1,.008)],c)


def moonflower():
    rod((0,0,.067),(0,0,.801),.044,30,6)
    pot(0,0,0,[(0,.118),(.118,.08)],30,5)
    for i in range(6):
        a=i*pi/3
        leaf(0,0,.764,a,.352,.195,22+i%2)
        leaf(0,0,.079,a+.437,.411,.267+i%2*.131,30+i%2)
    pot(0,0,.748,[(0,.077),(.139,.143),(.214,.072)],29,5)


def bells():
    pot(0,0,0,[(0,.123),(.232,.053),(1.169,.031)],30,6)
    for i in range(5):
        a=2*pi*i/5
        h=.499+.153*i
        x,y=.241*cos(a),.241*sin(a)
        rod((0,0,h),(x,y,h+.081),.029,31,5)
        pot(x,y,h-.152,[(0,.143),(.073,.103),(.254,.049)],34+i%3,6)
        leaf(0,0,.097,a,.312,.28,31)


def thorn():
    pot(0,0,0,[(0,.139),(.592,.11),(1.387,.031)],24,6)
    for j in range(6):
        a=j*pi*.762
        z=.138+j*.196
        x,y=.372*cos(a),.372*sin(a)
        rod((0,0,z),(x,y,z+.163),.049,25,5)
        pot(x,y,z+.127,[(0,.077),(.195,.009)],26,5)
    pot(0,0,1.29,[(0,.081),(.143,.145),(.299,.058)],27,6)


def urn():
    pot(0,0,0,[(0,.133),(.257,.281),(.627,.184),(.704,.214)],35,8)
    pot(0,0,.686,[(0,.183),(.029,.176)],16,8)
    for i in range(8):
        a=i*pi/4
        leaf(.161*cos(a),.161*sin(a),.662,a,.283,.18 if i%2 else -.132,36 if i%2 else 34)
    rod((0,0,.683),(.071,0,1.006),.037,29,6)


def pods():
    pot(0,0,0,[(0,.184),(.226,.07)],30,6)
    for i in range(4):
        a=i*pi/2
        x,y=.24*cos(a),.24*sin(a)
        h=.416+i*.174
        rod((0,0,.116),(x,y,h),.041,30,5)
        pot(x,y,h-.039,[(0,.067),(.146,.161),(.356,.038)],25+i%3,6)
        pot(x,y,h+.079,[(0,.164),(.046,.168)],29,6)


def fern():
    pot(0,0,0,[(0,.133),(.244,.062)],30,6)
    rod((0,0,.106),(.217,0,1.184),.04,31,6)
    for j in range(6):
        t=j/6
        for s in (-1,1):
            leaf(t*.217,0,.134+t*1.074,s*1.529,.496-.27*t,.249,31+j%2)


items={
    moonflower:("Ivory moonflower","petals",(.446,.326,.467),(-2.071,1.883,0,0)),
    bells:("Vesper bells","bellflower",(.37,.825,.37),(0,1.883,0,0)),
    thorn:("Carmine thorn","spines",(.32,1.237,.331),(2.071,1.883,0,0)),
    urn:("Pitcher bloom","pitcher",(.427,.714,.434),(-2.071,-1.883,0,0)),
    pods:("Lantern pods","seed",(.576,1.012,.612),(0,-1.883,0,0)),
    fern:("Silver fern","frond",(.239,.782,.493),(2.071,-1.883,0,0)),
}
route=[(-4,0),(4,0)]
