from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("151932 283254 40527a 667fa3 a4bdd4 e9f9ef 246475 35a7ac 7dddd3 24565e 449673 a4cb65 eec564 fd8338 cb4547 fff3bc".split())
theme=["stylized","iceberg","polar"]


palette.extend("2257aa 458bce 80c5ed afeaf5 dffaff f9ffff 7c97ce 1d3260".split())

title="Stylized Seal Colony"
category="animal"




def oval(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*2*pi/n),y+d*r*sin(i*2*pi/n),z+t*h) for i in range(n)]
          for t,r in ((-1,.367),(-.41,.946),(.396,1),(.912,.473))],c)



def detail(x,y,z,w,d,h,c):
    loft([[(x+w*r*cos(i*2*pi/5),y+d*r*sin(i*2*pi/5),z+t*h) for i in range(5)]
          for t,r in ((-1,.29),(0,1),(.91,.43))],c)


def seal(t,head,tail,fins,c,d,spots):
    x,y,z=head
    oval(0,0,.153*t,.246*t,.346*t,.153*t,c,11)
    # Fur markings follow sloping faces on the back.
    for k in (1,4,6,10,3,8)[:2*spots]:
        face=-11+k
        faces[face]=(faces[face][0],d)
    oval(0,-.098*t,.126*t,.208*t,.272*t,.118*t,d,10)
    rod((0,-.174*t,.174*t),head,.119*t,c,9)
    oval(x,y,z,.171*t,.161*t,.147*t,c,9)
    for s in (-1,1):
        detail(x+s*.092*t,y-.116*t,z+.023*t,.027*t,.026*t,.034*t,16)
        detail(x+s*.089*t,y-.139*t,z+.036*t,.009*t,.008*t,.009*t,37)
        detail(x+s*.039*t,y-.141*t,z-.023*t,.061*t,.054*t,.047*t,d)
        for j in range(2):
            rod((x+s*.067*t,y-.168*t,z-.025*t),(x+s*.157*t,y-.201*t,z-(.017+.033*j)*t),.004*t,21,4)
        a,b,h=fins[0 if s<0 else 1]
        rod((s*.161*t,-.119*t,.156*t),(s*a,b,h),.058*t,c,7)
        oval(s*a,b,h,.059*t,.112*t,.049*t,c,6)
        rod((0,.193*t,.143*t),(s*.072*t,.39*t,tail),.079*t,c,7)
        oval(s*.084*t,.422*t,tail,.074*t,.126*t,.042*t,c,6)
    detail(x,y-.19*t,z,.036*t,.027*t,.027*t,16)


def pup():
    seal(.621,(0,-.221,.168),.063,[(.21,-.093,.045)]*2,37,35,0)


def bask():
    seal(.981,(.028,-.398,.159),.098,[(.349,-.081,.063),(.344,.021,.069)],19,21,3)


def scan():
    seal(1,(-.053,-.247,.423),.118,[(.311,-.194,.082)]*2,17,19,2)


def wave():
    seal(.913,(.071,-.261,.349),.091,[(.278,-.131,.061),(.369,-.163,.391)],38,35,0)


def dive():
    seal(.942,(0,-.377,.167),.336,[(.389,-.114,.097),(.374,-.118,.137)],18,20,1)


def roll():
    seal(.793,(.126,-.189,.231),.207,[(.274,.014,.261),(.291,-.055,.067)],39,34,0)


items={
    pup:("Snow white pup","seal pup",(.327,.231,.51),(-1.782,1.53,0,0)),
    bask:("Basking grey seal","resting",(.495,.278,.856),(0,1.53,0,0)),
    scan:("Watchful bull","sentinel",(.473,.5,.763),(1.782,1.53,0,0)),
    wave:("Raised flipper","greeting",(.436,.431,.726),(-1.782,-1.53,0,0)),
    dive:("Tail kick","diving",(.512,.307,.803),(0,-1.53,0,0)),
    roll:("Rolling yearling","playful",(.396,.311,.671),(1.782,-1.53,0,0)),
}
route=[(-2.716,0),(2.772,0)]
