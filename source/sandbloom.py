from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","mesa","desert"]


title="Stylized Desert Succulents"
category="vegetation"


def blade(x,y,z,a,h,w,r,c):
    rings=[]
    for k,t,d in [(0,.046,.24),(.634,.366,1),(1,1,.046)]:
        rings.append([(x+(t*r+v)*cos(a)-u*sin(a),y+(t*r+v)*sin(a)+u*cos(a),z+h*k)
                      for v,u in [(w*d*.471,0),(0,w*d),(-w*d*.38,0),(0,-w*d)]])
    loft(rings,c)


def agave():
    pot(0,0,0,[(0,.157),(.131,.176)],24,7)
    for j in range(10):
        blade(0,0,.077,2.4*j,.434+.071*j,.179,.719-.063*j,25+j%3)


def prickly():
    for x,z,r,h in [(0,0,.221,.583),(-.181,.39,.172,.424),(.197,.446,.211,.523),(.39,.811,.131,.326)]:
        pot(x,0,z,[(0,r*.424),(.53*h,r),(.871*h,.77*r),(h,.417*r)],26 if x<=0 else 25,7)
    for x,z in [(-.181,.799),(.39,1.114)]:
        pot(x,0,z,[(0,.046),(.093,.108),(.172,.047)],30,6)


def barrel():
    pot(0,0,0,[(0,.226),(.367,.431),(.736,.378),(.92,.162)],25,10)
    for j in range(8):
        a=j*pi/4
        rod((.349*cos(a),.349*sin(a),.261),(.352*cos(a),.352*sin(a),.763),.057,27,5)
    for j in range(4):
        blade(0,0,.871,pi*j/2,.156,.089,.211,30)
    pot(0,0,.898,[(0,.096),(.166,.076)],22,6)


def spear():
    pot(0,0,0,[(0,.128),(.312,.084),(1.703,.038)],25,6)
    for j in range(7):blade(0,0,.036+j*.136,j*2.412,.68-j*.036,.132,.447-.016*j,26+j%2)
    for j in range(4):
        pot(0,0,1.366+j*.143,[(0,.097),(.172,.154-.016*j)],29+j%3,6)


def jade():
    pot(0,0,0,[(0,.127),(.654,.074)],17,6)
    for j in range(4):
        a=j*1.74
        x,y=.29*cos(a),.29*sin(a)
        h=.599+.148*j
        rod((0,0,.325+j*.076),(x,y,h),.042,18,5)
        for s in (-1,1):
            blade(x,y,h-.032,a+s*1.17,.216,.136,.213,25+j%3)


def giant():
    pot(0,0,0,[(0,.22),(.241,.278),(2.334,.212),(2.551,.088)],25,8)
    for s in (-1,1):
        z=1.242+.363*s
        rod((0,0,z),(s*.614,0,z),.151,26,7)
        pot(s*.573,0,z-.11,[(0,.14),(.177,.177),(.644,.12),(.751,.047)],26,7)
        pot(s*.573,0,z+.619,[(0,.058),(.12,.109)],30,6)
    pot(0,0,2.498,[(0,.081),(.141,.178),(.192,.098)],22,6)


items={
    agave:("Spiraling agave","rosette",(.537,.686,.516),(-2.492,1.976,0,0)),
    prickly:("Ruby paddle pear","pads",(.657,.964,.316),(0,1.976,0,0)),
    barrel:("Crowned barrel cactus","ribs",(.786,.893,.782),(2.492,1.976,0,0)),
    spear:("Sunset aloe spire","aloe",(.326,1.363,.317),(-2.492,-1.976,0,0)),
    jade:("Branching jade","bush",(.484,.987,.498),(0,-1.976,0,0)),
    giant:("Blooming saguaro","cactus",(.508,2.452,.491),(2.492,-1.976,0,0)),
}
route=[(-3.794,0),(3.808,0)]
