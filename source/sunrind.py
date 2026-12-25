"""Terrace Lemon Grove. Irrigated citrus on a stone terrace."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("463036 7d4941 af663e d69756 e8c497 fcf6d7 e8a522 ffdf38 174949 237053 66973e a6be51 276394 55bfe0 c54d31 f27c49".split())
theme=["classic","lemon","citrus"]


def lemon(x,y,z,r):
    pot(x,y,z,[(0,.237*r),(.629*r,.967*r),(1.473*r,.879*r),(2.236*r,.193*r)],23,6)


title="Terrace Lemon Grove"
category="structure"


def bough(x,y,z,r,c):
    pot(x,y,z,[(0,.429*r),(.389*r,.946*r),(.936*r,r),(1.388*r,.497*r)],c,8)
    for i in range(3 if r<.4 else 5):
        a=i*2*pi/(3 if r<.4 else 5)
        lemon(x+.767*r*cos(a),y+.767*r*sin(a),z+.064*r+.169*r*(i%2),r*.155)


def standard():
    pot(0,0,0,[(0,.234),(.347,.137),(1.631,.096)],17,7)
    for x,y,z,r,c in [(-.691,-.122,1.169,.764,25),(.612,-.154,1.356,.79,26),(.153,.573,1.212,.716,25),(-.188,.064,1.914,.817,27)]:
        rod((0,0,1.107),(x,y,z+.458*r),.087,18,6)
        bough(x,y,z,r,c)


def fan():
    for s in (-1,1):
        box(1.216*s,0,1.039,.114,.137,2.078,17)
    for i in range(3):
        box(0,0,.611+.572*i,2.566,.078,.094,19)
    rod((0,-.127,0),(0,-.127,1.861),.096,17,6)
    for i in range(2):
        for s in (-1,1):
            rod((0,-.131,.368+.526*i),(s*(.879-.172*i),-.131,.762+.814*i),.069,18,6)
            bough(s*(.781-.266*i),-.148,.481+.803*i,.512,25+i)


def terrace():
    for i in range(2):
        y=-.471+.942*i
        z=.389+.391*i
        box(0,y,z/2,2.989,.942,z,20)
        box(0,y,z,2.711,.758,.061,17)
        for j in range(3):
            x=(j-1)*.869
            pot(x,y,z,[(0,.173),(.319,.087)],18,6)
            bough(x,y,z+.216,.383,25+(j+i)%3)


def sluice():
    box(0,0,.217,2.996,.781,.434,20)
    box(0,0,.441,2.996,.447,.067,29)
    for s in (-1,1):
        for i in range(3):
            box(.998*(i-1),s*.311,.487,.981,.158,.202,19+i%2)
        box(-.342,.321*s,.79,.126,.121,.583,17)
    box(-.342,0,1.089,.193,.957,.118,18)
    box(-.342,0,.613,.112,.491,.318,18)
    rod((-.342,0,.728),(-.342,0,1.29),.05,16,6)
    box(-.342,0,1.284,.488,.074,.073,28)


def urn():
    pot(0,0,0,[(0,.318),(.117,.303),(.346,.458),(.683,.416),(.787,.538),(.901,.529)],30,10)
    pot(0,0,.845,[(0,.541),(.071,.55)],21,10)
    pot(0,0,.904,[(0,.458),(.027,.449)],17,10)
    rod((0,0,.897),(0,0,1.47),.079,17,6)
    bough(0,0,1.237,.634,26)


def landing():
    for i in range(5):
        box(0,(i-2)*.321,(i+1)*.078,1.511,.321,(i+1)*.156,20)
        box(0,(i-2)*.321-.151,(i+1)*.156-.028,1.499,.047,.041,28)
    for s in (-1,1):
        for i in (0,4):
            box(s*.693,(i-2)*.321,(i+1)*.156+.321,.089,.104,.696,17)
        rod((s*.693,-.705,.742),(s*.693,.71,1.429),.062,18,6)


items={
    standard:("Bearing lemon tree","sun crown",(.419,1.736,.392),(-5.11,3.116,0,0)),
    fan:("Citrus espalier","fan training",(2.499,1.935,.411),(.05,2.162,0,0)),
    terrace:("Double terrace","stepped bed",(2.972,.701,1.866),(4.754,2.812,0,0)),
    sluice:("Orchard runnel","stone irrigation",(2.987,.548,.769),(-4.927,-2.131,0,0)),
    urn:("Potted lemon","terracotta",(.862,1.216,.871),(.04,-2.323,0,0)),
    landing:("Blue tile stair","terrace access",(1.484,.484,1.589),(4.752,-2.456,0,0)),
}
route=[(-7.838,0),(7.669,0)]
