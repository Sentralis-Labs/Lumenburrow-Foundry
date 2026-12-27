from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy

palette.extend("392e3c 603a39 955638 bd7956 e0aa71 f2dbaf fff0cf 255458 51867b 96bda0 cddb9f bb5959 e48978 e8b961 537795 9ac4c7".split())
theme = ["cozy","canal","scenery"]
category = "structure"


title = "Cozy Laundry and Linen Corners"


def soft(x,y,z,w,d,h,c):
    r=min(w,d)*.166
    def ring(z,a,b):
        return [(x+u,y+v,z) for u,v in ((r-a,-b),(a-r,-b),(a,r-b),(a,b-r),(a-r,b),(r-a,b),(-a,b-r),(-a,r-b))]
    a,b=w*.5,d*.5
    f=min(r*.344,h*.203)
    loft([ring(z,a-f,b-f),ring(z+f,a,b),ring(z+h-f,a,b),ring(z+h,a-f,b-f)],c)


def bloom(x,y,z):
    for i,j in ((0,1),(1,0),(0,-1),(-1,0)):
        rod((x+.059*i,y,z+.059*j),(x+.059*i,y-.043,z+.059*j),.048,22,6)
    rod((x,y,z),(x,y-.055,z),.047,29,8)


def basket(x,y,z,r):
    pot(x,y,z,[(0,r*.728),(.117,r*.827),(r*1.39,r)],20,10)
    for i in range(4):
        h=(.234+i*.37)*r
        a=(.842+i*.063)*r
        pot(x,y,z+h,[(0,a),(.043,a)],18,10)


def satchel():
    basket(0,0,0,.497)
    for i in range(3):
        x=(i-1)*.221
        soft(x,0,.641,.231,.553,.218+.1*(i%2),[22,28,25][i])
    for s in (-1,1):
        rod((0,0,1.236),(s*.467,0,.638),.047,18,8)
    bloom(0,-.458,.484)


def air():
    for x in (-.793,.793):
        soft(x,0,0,.189,.856,.147,18)
        for s in (-1,1):
            rod((x,s*.324,.087),(x,-s*.324,1.308),.047,19,8)
    for i in range(4):
        y=(i-1.5)*.211
        rod((-.872,y,1.296),(.872,y,1.296),.038,18,8)
        soft((i-1.5)*.377,y,.414+i*.103,.354,.101,.924-i*.103,[24,22,28,25][i])
    for x in (-.793,.793):
        box(x,0,1.273,.094,.731,.071,18)


def mangle():
    soft(0,0,0,1.413,.792,.681,24)
    soft(0,0,.667,1.471,.837,.114,20)
    for x in (-.527,.527):
        soft(x,0,.772,.117,.342,.716,18)
    for z in (.976,1.271):
        rod((-.614,0,z),(.617,0,z),.054,17,8)
        rod((-.447,0,z),(.447,0,z),.14,21,12)
    soft(0,-.181,1.106,.656,.571,.049,28)
    box(.607,0,1.134,.062,.067,.327,19)
    rod((.592,0,1.016),(.863,0,1.016),.047,18,8)
    bloom(0,-.394,.373)


def press():
    for y in (-.231,.231):
        for s in (-1,1):
            rod((s*.66,y,.061),(-s*.508,y,.918),.05,18,8)
        soft(0,y,0,1.436,.136,.112,19)
    soft(0,0,.871,1.782,.711,.161,25)
    soft(.429,0,1.029,.491,.291,.154,6)
    rod((.318,0,1.135),(.529,0,1.315),.041,18,8)
    rod((.529,0,1.315),(.587,0,1.114),.041,18,8)


def tub():
    basket(0,0,0,.662)
    pot(0,0,.904,[(0,.597),(.039,.597)],31)
    for i in range(5):
        x=(i-2)*.156
        pot(x,-.169,.924,[(0,.087),(.071,.102),(.141,.049)],22,8)
    soft(0,.213,.85,.661,.106,.743,18)
    for i in range(6):
        rod((-.262,.143,1.049+i*.077),(.262,.143,1.049+i*.077),.035,20,8)


def shelves():
    for x in (-.584,.584):
        soft(x,0,0,.139,.731,1.683,18)
    for i in range(4):
        z=.104+i*.471
        soft(0,0,z,1.201,.687,.092,20)
        if i<3:
            for j in range(3):
                soft(0,0,z+.081+j*.11,.902,.619,.124,[28,21,25][(j+i)%3])


def hamper():
    soft(0,0,0,1.646,.827,.183,18)
    for i in (-1,0,1):
        x=i*.522
        basket(x,0,.173,.248)
        pot(x,0,.504,[(0,.261),(.072,.247),(.132,.117)],[24,22,28][i+1],10)
    soft(0,.321,.176,1.558,.11,.729,19)
    for x in (-.52,0,.52):
        bloom(x,.279,.764)


def pegs():
    soft(0,0,0,.762,.653,.139,19)
    pot(0,0,.097,[(0,.119),(1.603,.072),(1.761,.124),(1.873,.051)],18,10)
    for i in range(4):
        x=.364*(-1)**i
        z=.701+i*.307
        rod((0,0,z),(x,0,z+.197),.049,20,8)
        soft(x*.84,0,z-.303,.241,.188,.501,[28,25,21,24][i])


items = {
    satchel: ("Flower wash basket","linen",(0.92,1.16,0.93),(-4.5,2.89,0,0)),
    air: ("Scissor drying airer","rack",(1.71,1.33,0.82),(-1.5,2.89,0,0)),
    mangle: ("Apricot roller mangle","rollers",(1.46,1.43,0.81),(1.5,2.89,0,0)),
    press: ("Quilt pressing board","iron",(1.74,1.18,0.68),(4.5,2.89,0,0)),
    tub: ("Reed wash tub","tub",(1.26,1.34,1.27),(-4.5,-2.89,0,0)),
    shelves: ("Stacked quilt shelves","laundry",(1.29,1.68,0.72),(-1.5,-2.89,0,0)),
    hamper: ("Three lidded hampers","sort",(1.64,0.88,0.82),(1.5,-2.89,0,0)),
    pegs: ("Towel branch stand","towels",(0.83,1.91,0.54),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
