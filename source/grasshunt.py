"""Savanna Predators and Birds. Grounded static poses."""
from source.mesh import pot,rod,box,loft,palette,faces
from math import cos,sin,pi
palette.extend("1a1822 332526 59362a 995932 ca7943 e7a454 ffd686 ffefcc 434659 656677 929099 c4b7a9 9e5336 b67d55 e38659 fff4df".split())
theme=["classic","savanna","wildlife"]
category="animal"


def oval(y,z,w,d,h,c,n=10):
    loft([[(w*r*cos(i*2*pi/n),y+d*r*sin(i*2*pi/n),z+h*k) for i in range(n)]
          for k,r in ((-1,.409),(-.374,.959),(.396,1),(.97,.514))],c)


def legs(h,w,d,r,c,step=.032,paw=17):
    for s in (-1,1):
        for t in (-1,1):
            x=s*w
            y=t*d
            foot=y+s*t*step
            knee=(x,foot*.52+y*.48+t*r*.45,h*.444)
            pot(x,foot-.22*r,0,[(0,r*1.073),(.92*r,.996*r)],paw,7)
            rod((x,foot,r*.417),knee,r*.712,c,7)
            rod(knee,(x*.83,y,h),r,c,7)


def eyes(y,z,r,c):
    for s in (-1,1):
        rod((s*r*.433,y-.505*r,z+.114*r),(s*r*.756,y-.814*r,z+.114*r),r*.139,16,6)
        rod((s*r*.581,y+.013*r,z+.469*r),(s*r*1.03,y+.21*r,z+.968*r),r*.227,c,6)


def tail(d,h,r,c):
    rod((0,.746*d,h),(.12*r,d+.252*r,h-.737*r),.083*r,c,5)
    rod((.12*r,d+.252*r,h-.737*r),(.277*r,d+.447*r,h-1.086*r),.122*r,17,5)

title="Savanna Predators and Birds"


def muzzle(y,z,r,c):
    oval(y,z,r,r*1.081,r*.974,c)
    eyes(y,z,r,c)
    rod((0,y-.716*r,z-.068*r),(0,y-1.541*r,z-.346*r),.462*r,23,7)
    rod((0,y-1.479*r,z-.281*r),(0,y-1.616*r,z-.332*r),.251*r,16,6)


def lion():
    legs(.724,.208,.463,.108,21,.099,21)
    oval(0,.771,.354,.756,.347,21)
    oval(-.612,.953,.443,.373,.511,18)
    for i in range(10):
        a=i*pi/5
        x,z=.339*cos(a),.975+.38*sin(a)
        rod((x,-.671,z),(x,-.91,z-.068),.127,19 if i%2 else 18,6)
    muzzle(-.956,.971,.271,21)
    tail(.756,.871,.626,21)


def hyena():
    legs(.586,.161,.348,.078,19,.073)
    oval(.026,.581,.241,.576,.249,29)
    oval(-.32,.695,.268,.329,.317,29)
    rod((0,-.104,.794),(0,-.572,.967),.088,18,7)
    muzzle(-.634,.814,.211,19)
    for s in (-1,1):
        for j in range(5):
            y=.172*j-.379
            x=(.253,.27,.237,.218,.193)[j]
            for z in (.546,.686):
                rod((s*x*.481,y,z),(s*x,y,z),.044,18,6)
    tail(.602,.623,.486,18)


def jackal():
    legs(.413,.111,.234,.049,21,.048,18)
    oval(0,.464,.151,.42,.161,29)
    oval(.031,.529,.145,.323,.132,24)
    rod((0,-.204,.429),(0,-.394,.649),.107,29,6)
    muzzle(-.426,.661,.141,19)
    for s in (-1,1):
        pot(.094*s,-.398,.733,[(0,.071),(.188,.013)],18,5)
    rod((0,.344,.444),(0,.565,.228),.075,19,7)
    rod((0,.536,.258),(0,.752,.177),.055,17,6)


def bird(w,h,r,d,c,foot):
    for s in (-1,1):
        box(w*s,-.056,.026,.086,.234,.052,foot)
        rod((w*s,0,.038),(w*s,.078,h*.553),w*.287,foot,6)
        rod((w*s,.078,h*.542),(w*.696*s,0,h),w*.319,foot,7)
        for i in range(4):
            a=(s*r*.747,-.18*d,h+.117*r-i*.107*r)
            b=(s*r*.832,d*(1.216-.168*i),h-r*.142-i*.133*r)
            rod(a,b,r*.294,c if i<3 else 23,6)
    oval(0,h,r,d,r*.963,c)


def bill(y,z,r,length,c,tip):
    oval(y,z,r,r*1.172,r*.893,c)
    for s in (-1,1):
        rod((.529*r*s,y-.358*r,z+.085*r),(.921*r*s,y-.49*r,z+.085*r),.161*r,16,6)
    rod((0,y-r*.729,z),(0,y-length-r*.612,z-r*.194),.316*r,tip,6)


def ostrich():
    bird(.174,1.194,.462,.708,16,29)
    rod((0,-.381,1.453),(0,-.673,1.911),.108,29,7)
    rod((0,-.658,1.832),(0,-.612,2.297),.079,29,7)
    bill(-.633,2.321,.14,.172,27,30)
    for j in (-1,0,1):
        rod((0,.482,1.222),(j*.177,.796,1.62),.128,31,6)


def crane():
    bird(.094,.771,.193,.312,25,24)
    rod((0,-.19,.846),(0,-.302,1.143),.069,26,8)
    bill(-.316,1.172,.101,.18,16,24)
    pot(0,-.328,1.046,[(0,.025),(.085,.046)],30,6)
    for i in range(9):
        a=2*pi*i/9
        rod((0,-.287,1.227),(.149*cos(a),-.227+.118*sin(a),1.399),.023,22,5)


def eagle():
    bird(.1,.328,.244,.328,18,21)
    oval(-.086,.528,.163,.178,.205,23)
    bill(-.151,.693,.139,.12,18,21)
    rod((0,-.324,.68),(0,-.351,.61),.034,21,6)
    for s in (-1,1):
        for i in range(5):
            rod((s*.132,-.128+.075*i,.45),(s*(.986-.049*i),.056+.111*i,.668),.077,18 if i%2 else 17,6)


items={
    lion:("Maned lion","pride cat",(.892,1.421,1.926),(-2.884,2.331,0,0)),
    hyena:("Spotted hyena","carnivore scavenger",(.562,1.006,1.516),(0,2.331,0,0)),
    jackal:("Black backed jackal","canid hunter",(.327,.866,1.036),(2.884,2.331,0,0)),
    ostrich:("Plume tailed ostrich","runner bird",(.958,1.831,1.547),(-2.884,-2.331,0,0)),
    crane:("Crowned crane","wading bird",(.394,1.197,.748),(0,-2.331,0,0)),
    eagle:("Displaying eagle","raptor wings",(.541,.816,.758),(2.884,-2.331,0,0)),
}
route=[(-4.526,0),(4.526,0)]
