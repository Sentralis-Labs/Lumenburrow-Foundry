from math import sin, cos, tau
from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy

palette.extend("271d25 432827 693d2f 885036 94683a b68a4c f5d581 cfcc7a 8a954f 536336 344325 306561 51948a 87c6ac d2a75c 21474b".split())
category = "structure"
theme = ["marsh", "restoration", "peat", "bog"]
water = .24
level = .36


def sod(x,y,z,w,d,h,c=24,lean=0):
    outline=[(-1,-.51),(-.51,-1),(.803,-.919),(1,-.471),(.891,.712),(.367,1),(-.692,.953),(-1,.62)]
    for a,b,r,s,col in ((0,.868,1,.904,17),(.854,1,.919,.817,c)):
        loft([[(x+u*w*scale/2+lean*e,y+v*d*scale/2,z+h*e) for u,v in outline]
              for e,scale in ((a,r),(b,s))],col)


def sedge(x,y,z,r):
    for i in range(5):
        a=tau*i/5
        rod((x,y,z),(x+r*cos(a)*.47,y+r*sin(a)*.42,z+r*(.733+.136*(i%3))),.109*r,23+i%3,3)
    rod((x,y,z),(x+.077,y,z+r*1.336),.047*r,21,3)

title = "Peat Bank Slump and Regeneration"


def shore():
    box(0,0,.081,3,3,.162,16)
    box(0,-.5,.201,3,2,.078,27)
    box(0,1,.246,3,1,.18,17)
    box(0,1,.337,3,1,.046,24)


def undercut():
    shore()
    for i in range(5):
        x=(i-2)*.583
        h=.579+.231*(i%2)
        sod(x,.277,.154,.625,.693,h,25)
        sod(x,.064,h+.093,.653,.844,.242,24)
        for dx in (-.161,.065):
            rod((x+dx,-.304,h+.196),(x+dx-.075,-.41,.384),.031,20,3)
    sedge(.591,.039,1.084,.421)


def slip():
    shore()
    for x,y,w,d,h in ((-.871,.114,1.167,.942,1.035),(.38,.286,1.273,.802,.684),
                      (1.096,-.134,.668,.816,.467),(-.492,-.687,1.187,.693,.491),
                      (.716,-.947,1.267,.757,.261)):
        sod(x,y,.156,w,d,h,24,-.093)
        sedge(x,y,h+.119,.34)


def peatfan():
    shore()
    for i in range(5):
        x=(i-2)*.512
        for j in range(3):
            y=.27-.479*j-.049*i
            w=.499+.076*j
            sod(x,y,.157,w,.621,.171+.136*(2-j)+.023*i,19 if j else 25,.063*j)
    sedge(-.371,.246,.569,.462)
    sedge(.618,.216,.589,.619)


def wicker():
    shore()
    for x in (-.927,0,.927):
        sod(x,.126,.149,1.117,1.065,.59,23)
        sedge(x,.187,.684,.413)
    for i in range(10):
        x=(i-4.5)*.303
        pot(x,-.407,.15,[(0,.046),(.676,.038)],19,5)
    for i in range(5):
        z=.328+i*.079
        for j in range(9):
            x=(j-4.5)*.303
            d=.049*(-1)**(j+i)
            rod((x,-.407+d,z),(x+.309,-.407-d,z),.044,20+i%2,4)


def mattress():
    shore()
    for i in range(5):
        y=.316-i*.268
        h=.493-.058*i
        box(0,y,h/2+.074,2.817,.273,h-.148,18)
        rod((-1.416,y,h),(1.416,y,h),.111,21 if i%2 else 20,6)
    for x in (-1.181,-.396,.396,1.181):
        rod((x,-.847,.356),(x,.43,.637),.047,17)
        for y in (-.817,.412):
            pot(x,y,.153,[(0,.063),(.557+.209*y,.053)],19,5)
    sedge(.833,.204,.499,.477)


def rafts():
    shore()
    for i in range(8):
        a=tau*i/8
        x,y=.887*cos(a),-.397+.678*sin(a)
        sod(x,y,.156,.671,.467,.304+.058*(i%3),23+i%3,.073)
        sedge(x,y,.437+.058*(i%3),.24)
    pot(.116,-.31,.219,[(0,.147),(.042,.113)],28,7)


def furrows():
    shore()
    for i in range(6):
        x=(i-2.5)*.462
        sod(x,-.185,.142,.37,1.711,.261,23)
        for j in range(3):
            y=.212-.422*j
            sedge(x,y,.344,.197+.063*((i+j)%4))


def coppice():
    shore()
    for i in range(3):
        x=(i-1)*.962
        sod(x,-.126,.156,.927,1.154,.516,24)
        pot(x,-.161,.572,[(0,.176),(.266,.119)],17,5)
        for j in range(5):
            a=tau*j/5
            u,v=x+.313*cos(a),-.172+.329*sin(a)
            z=1.297+.123*((i+j)%4)
            rod((x,-.161,.713),(u,v,z),.047,19,5)
            pot(u,v,z-.241,[(0,.098),(.365,.039)],24+j%3,4)


items = {
    undercut: ("Exposed root lip", "undercut bank", None,(-4.5,1.5,0,0)),
    slip: ("Rotated slump blocks", "slip peat", None,(-1.5,1.5,0,0)),
    wicker: ("Rewoven bank toe", "stakes woven", None,(1.5,1.5,0,0)),
    coppice: ("Willow stool margin", "regrowth shoots", None,(4.5,1.5,0,0)),
    peatfan: ("Washed peat fan", "erosion deposits", None,(-4.5,-1.5,0,0)),
    rafts: ("Detached hummock ring", "scour ring", None,(-1.5,-1.5,0,0)),
    mattress: ("Contour fiber mattress", "toe rolls", None,(1.5,-1.5,0,0)),
    furrows: ("Planted peat ribs", "sedge rows", None,(4.5,-1.5,0,0)),
}
proxies = {}
for fn,d,h in ((undercut,.92,1.086),(slip,1.415,.732),(wicker,.966,.796),(coppice,1.11,.801),
               (peatfan,1.619,.504),(rafts,1.78,.502),(mattress,1.458,.491),(furrows,1.547,.441)):
    proxies[fn.__name__]=[proxy(0,.18,-1,3,.36,1),proxy(0,h/2,d/2-.5,2.821,h,d)]
route = [(-5.92,.36),(5.92,.36)]
route_height = 1.29
