from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("181932 29335c 464777 6f63a4 9b92d8 d0e2fa 144453 147775 41d0b3 89f7cb 497846 96c851 e7f576 ffbc47 f06970 ffeccb".split())
theme=["stylized","moonlit","fen"]


title="Stylized Moonlit Willow Fen"
category="structure"


def bank(r):
    pot(0,0,0,[(0,r),(.149,r*.971),(.224,r*.836)],18,9)
    pot(0,0,.188,[(0,r*.904),(.052,r*.832)],26,9)


def willow():
    bank(1.172)
    pot(0,0,.177,[(0,.472),(.44,.252),(1.657,.185),(2.167,.123)],17,7)
    for j in range(7):
        a=j*2*pi/7
        x,y=1.017*cos(a),1.017*sin(a)
        z=2.343+.389*sin(a*3)
        rod((0,0,1.427),(x,y,z),.132,18,6)
        pot(x,y,z-.173,[(0,.521),(.37,.797),(.781,.367)],23+j%2,7)
        for k in range(4):
            b=a-.962+.643*k
            u,v=x+.536*cos(b),y+.536*sin(b)
            h=.913+.263*((j+k)%4)
            pot(u,v,z+.161-h,[(0,.027),(h*.339,.126),(h,.167)],22+(k+j)%3,5)
    pot(0,0,2.33,[(0,.886),(.716,1.139),(1.104,.317)],24,8)


def reeds():
    bank(.672)
    for j in range(9):
        a=j*2*pi/9
        x,y=.354*cos(a),.364*sin(a)
        h=1.214+.262*cos(4*a)
        rod((x,y,.214),(x*1.49,y*1.49,h),.036,26,5)
        pot(x*1.49,y*1.49,h-.047,[(0,.068),(.269,.082),(.411,.041)],29 if j%2 else 19,6)
        rod((x,y,.215),(x*2.013,y*2.013,h*.662),.065,27,4)


def shelter():
    bank(1.098)
    for s in (-1,1):
        pot(s*.676,0,.166,[(0,.284),(.447,.248),(.742,.156)],18,7)
    pot(0,.089,.831,[(0,.835),(.208,1.136),(.317,.927)],23,9)
    for i in range(6):
        a=i*pi/3
        pot(.857*cos(a),.857*sin(a)+.089,1.101,[(0,.202),(.125,.178),(.169,.069)],27,6)


def lilies():
    bank(.596)
    for j in range(4):
        a=j*pi/2
        x,y=.633*cos(a),.633*sin(a)
        pot(x,y,.179,[(0,.399),(.094,.436)],23 if j%2 else 26,9)
        for i in range(6):
            b=i*pi/3
            rod((x,y,.254),(x+.21*cos(b),y+.21*sin(b),.471),.088,30 if j%2 else 20,5)
        pot(x,y,.264,[(0,.101),(.211,.077)],29,5)


def lamps():
    bank(.827)
    for j in range(3):
        a=j*2*pi/3
        x,y=((.451,-.207),(-.433,-.228),(.016,.496))[j]
        z=1.394+j*.578
        rod((x,y,.209),(x,y,z),.081,17,6)
        rod((x,y,z),(x-.391,y,z+.213),.069,18,6)
        rod((x-.391,y,z+.211),(x-.391,y,z-.252),.026,22,5)
        pot(x-.391,y,z-.622,[(0,.09),(.154,.221),(.381,.147)],28,7)
        pot(x-.391,y,z-.253,[(0,.183),(.121,.068)],23,6)


def nest():
    bank(.985)
    for j in range(11):
        a=j*2*pi/11
        x,y=.723*cos(a),.723*sin(a)
        pot(x,y,.201,[(0,.187),(.074,.212),(.169,.092)],19+j%2,6)
        if sin(a)<-.71:continue
        for s in (-1,1):rod((x,y,.212),(x*1.273+s*.077,y*1.13,.511+.128*cos(a*3)),.041,23+j%2,5)


items={
    willow:("Moon curtain willow","willow",(1.318,2.821,1.316),(-4.298,3.161,0,0)),
    reeds:("Amber rush bank","cattail",(1.056,1.157,1.078),(0,3.161,0,0)),
    shelter:("Moss frog shelter","shelter",None,(4.298,3.161,0,0)),
    lilies:("Night lily cluster","lily",(1.69,.274,1.671),(-4.298,-3.161,0,0)),
    lamps:("Firefly lantern bank","light",(1.198,1.731,1.221),(0,-3.161,0,0)),
    nest:("Ring nest stone","nest",(1.661,.24,1.636),(4.298,-3.161,0,0)),
}
proxies={"shelter":[proxy(0,.12,0,1.812,.24,1.726),proxy(0,.99,-.089,1.873,.318,1.801)]+[proxy(s*.671,.536,0,.418,.592,.446) for s in (-1,1)]}
route=[(-6.614,0),(6.615,0)]
