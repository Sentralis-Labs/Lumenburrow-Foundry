from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("181932 29335c 464777 6f63a4 9b92d8 d0e2fa 144453 147775 41d0b3 89f7cb 497846 96c851 e7f576 ffbc47 f06970 ffeccb".split())
theme=["stylized","moonlit","fen"]


title="Stylized Pond Amphibians"
category="animal"


def bulb(x,y,z,w,d,h,c,n=7):
    loft([[(x+w*r*cos(j*2*pi/n),y+d*r*sin(j*2*pi/n),z+t*h) for j in range(n)]
          for t,r in ((-1,.52),(-.19,1),(.581,.821),(.957,.438))],c)


def feet(w,d,h,c,bend=.064):
    for s in (-1,1):
        for t in (-1,1):
            heel=(s*w,t*d,.019)
            knee=(s*(w+.014),t*d+bend,h*.72)
            rod((s*w*.352,t*d*.51,h),knee,.033 if t==1 else .021,c,6)
            rod(knee,heel,.021,c,5)
            bulb(s*w,t*d,.016,.037,.049,.016,c,6)


def face(y,z,r,c,eyes):
    bulb(0,y,z,r,.728*r,.553*r,c,8)
    for s in (-1,1):
        x=s*.646*r
        bulb(x,y-.307*r,z+.428*r,.312*r,.291*r,.323*r,eyes,6)
        bulb(x,y-.548*r,z+.446*r,.147*r,.116*r,.226*r,16,6)


def singer():
    feet(.134,.091,.128,26)
    bulb(0,.021,.141,.126,.145,.083,27)
    face(-.096,.214,.136,27,29)
    bulb(0,-.165,.114,.103,.094,.091,28)


def toad():
    feet(.165,.079,.083,18,.046)
    bulb(0,.024,.103,.162,.172,.091,19)
    face(-.116,.123,.142,18,28)
    for i in range(7):
        a=i*pi*2/7
        bulb(.099*cos(a),.036+.079*sin(a),.169,.028,.023,.026,20,5)


def tree():
    feet(.116,.076,.102,24,.047)
    bulb(0,.017,.116,.089,.126,.064,23)
    face(-.081,.147,.106,24,30)
    for s in (-1,1):
        for j in range(3):
            bulb(.088*s,.004+j*.033,.133,.017,.014,.029,28,5)


def tail(path,c):
    loft([[(x+r*cos(j*pi/3),y,z-r*sin(j*pi/3)) for j in range(6)] for x,y,z,r in path],c)


def newt():
    feet(.091,.086,.077,20,.028)
    bulb(0,0,.082,.071,.161,.051,19)
    face(-.145,.095,.089,19,25)
    tail([(0,.093,.074,.048),(.042,.216,.078,.037),(.108,.274,.053,.018),(.174,.293,.037,.004)],19)
    for j in range(4):
        bulb(.037*(-1)**j,.057*j-.077,.122,.018,.023,.016,29,5)


def salamander():
    feet(.127,.122,.089,17,.039)
    bulb(0,0,.092,.101,.182,.069,16)
    face(-.17,.107,.113,17,29)
    tail([(0,.126,.097,.056),(-.083,.223,.069,.041),(-.185,.252,.054,.024),(-.218,.283,.059,.004)],17)
    for s in (-1,1):
        for j in range(3):
            bulb(s*.056,-.079+.073*j,.144,.023,.047,.021,29,5)


def gills():
    feet(.119,.101,.072,20,.025)
    bulb(0,.016,.083,.101,.166,.059,21)
    face(-.114,.099,.132,21,19)
    for s in (-1,1):
        for j in range(3):
            end=(s*(.166+.021*j),-.139+.057*j,.198-.034*j)
            rod((s*.078,-.088,.108),end,.021,30,6)
            bulb(*end,.026,.023,.031,30,5)
    bulb(0,.193,.086,.038,.113,.067,20)


items={
    singer:("Calling pool frog","call",(.299,.265,.376),(-1.147,1.298,0,0)),
    toad:("Pebble toad","toad",(.374,.178,.357),(0,1.298,0,0)),
    tree:("Red eyed reed frog","climber",(.267,.209,.298),(1.147,1.298,0,0)),
    newt:("Spotted newtlet","juvenile",(.225,.141,.412),(-1.147,-1.298,0,0)),
    salamander:("Gold stripe salamander","salamander",(.277,.172,.456),(0,-1.298,0,0)),
    gills:("Coral gill axolotl","axolotl",(.349,.17,.427),(1.147,-1.298,0,0)),
}
route=[(-1.81,0),(1.817,0)]
