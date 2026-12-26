from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("402345 763858 aa454c dc5c45 f88447 ffa852 ffd884 fff0b4 123947 12635f 28966f 7bc45a d9e764 d82962 ff6083 ffb591".split())
theme=["stylized","beach","shell"]


palette.extend("166777 36a8b4 7adace c6f6da f2a184 c96878 79345b 201634".split())


def pebble(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,r*.428),(.817*h,r),(1.525*h,.842*r),(2*h,.333*r)],c,n)


def swirl(x,y,z,r,c):
    rod((x,y+.31*r,z),(x,y-.33*r,z),r,c,12)
    for k in range(20):
        def point(j):
            a=j*.531
            d=r*(.92-.04*j)
            return x+d*cos(a),y-.335*r,z+d*sin(a)
        rod(point(k),point(k+1),r*(.11-.002*k),23,5)

title="Stylized Shore Crabs"
category="animal"


def claw(x,y,z,r,c):
    pebble(x,y,z,r,.853*r,c,6)
    for s in (-1,1):
        rod((x+s*.626*r,y,z+.243*r),(x+s*.38*r,y-.485*r,z+1.417*r),r*.31,23 if s==1 else c,5)


def crab(w,d,h,tone,kind):
    loft([[(w*r*cos(k*pi/5),d*r*sin(k*pi/5),h*t) for k in range(10)]
          for t,r in [(.54,.695),(.877,1),(1.274,.857),(1.497,.52)]],tone)
    for s in (-1,1):
        for j in range(2 if kind=="hermit" else 4):
            v=(j-1.5)*.453
            reach=w*(1.78-.146*abs(v)) if kind!="spider" else .541
            mid=(reach*s*.823,d*v*1.422,h*(1.25-.12*j))
            end=(s*reach,d*v*2.257,.035)
            rod((s*.51*w,d*v*.815,h*.972),mid,.028,tone,5)
            rod(mid,end,.023,17 if kind=="spider" else tone,5)
            if kind=="swim" and j==3:
                pebble(*end,.073,.035,33,6)
            else:pot(end[0],end[1],0,[(0,.016),(.056,.029)],23,5)
        eye=(w*.449*s,-.839*d,h*1.623)
        rod((s*.397*w,-.587*d,h),eye,.021,23,5)
        pebble(*eye,.042,.048,39,6)
        pebble(eye[0],eye[1]-.036,eye[2]+.014,.014,.016,23,5)
        r=.14 if kind=="fiddle" and s==-1 else .056 if kind=="hermit" else .079
        tip=(s*(w+.065),-d-.079,h+.019+(r-.07)*2)
        rod((s*.514*w,-.473*d,h),tip,.041,tone,6)
        claw(*tip,r,tone if kind!="swim" else 32)
    if kind=="hermit":
        rod((0,.096,h),(0,.218,h+.104),.104,18,7)
        swirl(0,.208,h+.152,.256,20)
    elif kind=="spider":
        for k in range(3):pot((k-1)*.083,0,h*1.372,[(0,.053),(.123,.011)],23,6)
    elif kind=="swim":
        for s in (-1,1):rod((s*.145,0,h),(s*.367,0,h*1.377),.041,33,6)
    elif kind=="rock":
        for j in range(5):pebble(.136*cos(j*1.257),.09*sin(j*1.257),h*1.411,.06,.058,25+j%3,5)
    elif kind=="box":
        pot(0,.019,h*1.124,[(0,.182),(.119,.15),(.133,.119)],36,8)
        for x in (-.088,0,.088):rod((x,-.082,h+.141),(x,.124,h+.141),.018,37,5)


def fiddle():crab(.176,.138,.164,19,"fiddle")
def swim():crab(.246,.143,.136,32,"swim")
def rock():crab(.219,.177,.174,24,"rock")
def spider():crab(.162,.159,.247,30,"spider")
def hermit():crab(.148,.139,.154,29,"hermit")
def boxcrab():crab(.204,.198,.144,37,"box")


items={
    fiddle:("Fiddler crab","fiddler",(.387,.296,.276),(-1.7,1.438,0,0)),
    swim:("Blue swimming crab","swimmer",(.536,.247,.306),(0,1.438,0,0)),
    rock:("Reef decorator crab","decorator",(.447,.317,.356),(1.7,1.438,0,0)),
    spider:("Spiny spider crab","spider",(.426,.438,.331),(-1.7,-1.438,0,0)),
    hermit:("Sunset hermit crab","hermit",(.423,.437,.472),(0,-1.438,0,0)),
    boxcrab:("Fluted box crab","fluted",(.422,.294,.398),(1.7,-1.438,0,0)),
}
route=[(-3.388,0),(3.388,0)]
