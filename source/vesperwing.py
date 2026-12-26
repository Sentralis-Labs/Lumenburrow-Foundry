from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","abbey","cloister"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)



title="Gothic Stone Gargoyles"
category="animal"


def jewel(x,y,z,r,c):
    pot(x,y,z-r,[(0,.309*r),(.831*r,r),(1.716*r,.711*r),(2*r,.184*r)],c,7)


def beast(w,h,c,d,spread,rise,face):
    pot(0,0,0,[(0,.398),(.087,.398),(.117,.351),(.171,.351)],18,8)
    pot(0,0,.161,[(0,w),(.238,w*.791),(h-.254,w*1.11),(h-.131,w*.573)],c,7)
    for s in (-1,1):
        jewel(s*.19,.041,.327,.189,c)
        rod((s*.182,-.038,h-.238),(s*.129,-.293,.219),.071,d,6)
        box(s*.129,-.319,.211,.157,.169,.1,19)
        for j in range(3):
            box(s*.129+(j-1)*.049,-.407,.187,.032,.094,.05,21)
        # Folded wings with projecting ribs and a pointed upper lobe.
        a=(s*.127,.101,h-.267)
        b=(s*spread,.179,h+rise)
        rod(a,b,.067,d,6)
        for j in range(3):
            x=.208+j*(spread-.184)/3
            top=h-.251+(rise+.251)*(x-.127)/(spread-.127)
            loft([[(s*x+k,.162+t,z) for k,t in [(-r,-.048),(r,-.048),(r,.048),(-r,.048)]] for z,r in [(.311+j*.09,.009),(top-.084,spread*.201),(top,.049)]],c)
            rod((s*x,.091,top),(s*x,.114,.311+j*.09),.019,30,5)
    jewel(0,-.156,h,.227,d)
    for s in (-1,1):
        jewel(s*.088,-.348,h+.022,.039,face)


def wyvern():
    beast(.241,.872,18,20,.771,.612,27)
    box(0,-.407,.814,.227,.26,.151,19)
    for s in (-1,1):
        pinnacle(s*.131,-.134,.991,.081,.349)
        pinnacle(s*.081,-.473,.874,.037,.067)


def owl():
    beast(.303,.913,19,21,.481,.236,29)
    for s in (-1,1):
        rod((s*.109,-.307,.948),(s*.109,-.413,.948),.094,17,8)
        rod((s*.109,-.402,.948),(s*.109,-.432,.948),.053,29,8)
        rod((s*.023,-.334,1.015),(s*.259,-.224,1.147),.043,19,6)
    rod((0,-.337,.894),(0,-.442,.771),.059,31,5)


def ram():
    beast(.278,.792,17,19,.657,.311,32)
    for s in (-1,1):
        points=[(s*x,y,z) for x,y,z in [(.136,-.157,.891),(.29,-.151,1.101),(.398,-.292,.934),(.319,-.38,.781),(.269,-.37,.887)]]
        for j in range(4):rod(points[j],points[j+1],.073-.009*j,21,6)
    box(0,-.364,.717,.183,.173,.166,18)


def hound():
    beast(.231,.951,30,31,.536,.471,29)
    for s in (-1,1):
        rod((s*.127,-.164,1.014),(s*.243,-.037,1.297),.074,30,5)
    rod((0,-.212,.902),(0,-.538,.889),.107,30,7)
    jewel(0,-.531,.915,.068,16)


def lion():
    beast(.301,.821,18,20,.547,.517,32)
    for j in range(8):
        a=j*pi/4
        pot(.23*cos(a),-.136,.708+.23*sin(a),[(0,.053),(.131,.138),(.239,.056)],19,5)
    box(0,-.363,.731,.187,.141,.127,21)


def crown():
    beast(.261,1.027,17,19,.842,.181,27)
    pot(0,-.156,1.122,[(0,.226),(.084,.231)],31,10)
    for j in range(5):
        a=j*2*pi/5
        pot(.16*cos(a),-.156+.16*sin(a),1.205,[(0,.071),(.191,.011)],31,5)
    jewel(0,-.267,.784,.084,26)


items={
    wyvern:("Twin horn wyvern","dragon",(.802,1.108,.745),(-2.491,1.876,0,0)),
    owl:("Hooded owl","owl",(.761,1.109,.758),(0,1.876,0,0)),
    ram:("Spiral horn ram","ram",(.82,1.02,.796),(2.491,1.876,0,0)),
    hound:("Verdigris hound","dog",(.739,1.209,.787),(-2.491,-1.876,0,0)),
    lion:("Rosette lion","mane",(.849,1.114,.797),(0,-1.876,0,0)),
    crown:("Crowned sentinel","sentinel",(.937,1.221,.802),(2.491,-1.876,0,0)),
}
route=[(-3.964,0),(3.971,0)]
