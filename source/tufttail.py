from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","squirrel","oak"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)


palette.extend("722c31 ad442a e05f28 f09a47 ffe4b8 226148 568a39 96bc44".split())

title="Cozy Red Squirrels"
category="animal"


def squirrel(t,h,head,tail,paws,kind):
    def tuft(x,y,z,r,v,c,n=6):
        bun(x*t,y*t,z*t,r*t,v*t,c,n)
    def limb(a,b,r,c=33):
        rod(tuple(v*t for v in a),tuple(v*t for v in b),r*t,c,6)
    x,y,z=head
    tuft(0,.014,h,.115,.133,33)
    tuft(0,-.038,h+.027,.094,.114,35)
    limb((0,-.012,h),head,.078,34)
    tuft(x,y,z,.104,.096,34,9)
    tuft(x,y-.072,z-.029,.066,.049,36)
    tuft(x,y-.128,z-.018,.023,.019,16)
    for s in (-1,1):
        tuft(x+.069*s,y-.066,z+.022,.019,.024,16,5)
        limb((x+s*.059,y+.019,z+.043),(x+s*.084,y+.016,z+.149),.029,33)
        tuft(s*.071,.035,h*.633,.066,.087,33)
        limb((s*.078,.018,h*.611),(s*.092,0,.033),.037,33)
        tuft(s*.092,-.032,.025,.049,.025,32)
        k=paws[0 if s<0 else 1]
        limb((.075*s,-.033,h+.038),k,.024,34)
        tuft(*k,.033,.03,32)
    last=(0,.083,h)
    for j,k in enumerate(tail):
        limb(last,k,.062+j*.006,33 if j!=2 else 35)
        tuft(*k,.083,.092,33 if j!=2 else 35)
        last=k
    if kind=="nut":
        tuft(0,-.202,.221,.063,.072,21)
        tuft(0,-.202,.276,.066,.039,18)
    if kind=="leaf":
        limb((.034,-.21,.266),(.153,-.2,.376),.012,37)
        tuft(.151,-.2,.389,.047,.073,39)


def nibble():
    squirrel(.91,.177,(0,-.119,.324),[(0,.213,.167),(0,.293,.346),(.047,.181,.492)],
             [(-.056,-.184,.223),(.056,-.184,.223)],"nut")


def scout():
    squirrel(.994,.209,(.051,-.067,.387),[(-.096,.211,.167),(-.213,.198,.294),(-.251,.067,.413)],
             [(-.031,-.136,.253),(.122,-.051,.387)],"watch")


def dig():
    squirrel(.898,.152,(0,-.212,.114),[(0,.193,.219),(.043,.223,.398),(.073,.095,.532)],
             [(-.078,-.211,.03),(.078,-.211,.03)],"burrow")


def kit():
    squirrel(.641,.151,(0,-.144,.251),[(.142,.113,.142),(.233,-.032,.156),(.172,-.204,.124)],
             [(-.062,-.111,.094),(.062,-.111,.094)],"small")


def gather():
    squirrel(.887,.186,(-.044,-.117,.321),[(.074,.215,.203),(.129,.296,.366),(.211,.194,.48)],
             [(-.048,-.113,.17),(.046,-.203,.264)],"leaf")


def curl():
    squirrel(.847,.161,(.077,-.103,.264),[(-.133,.192,.126),(-.206,.006,.152),(-.119,-.186,.187)],
             [(-.049,-.128,.114),(.109,-.136,.09)],"rest")


items={
    nibble:("Acorn nibbler","feeding",(.271,.417,.379),(-1.493,1.522,0,0)),
    scout:("Branch lookout","watching",(.291,.503,.326),(0,1.522,0,0)),
    dig:("Seed digger","digging",(.243,.331,.479),(1.493,1.522,0,0)),
    kit:("Squirrel kit","young",(.222,.197,.236),(-1.493,-1.522,0,0)),
    gather:("Leaf collector","carrying",(.286,.396,.361),(0,-1.522,0,0)),
    curl:("Curled tail","resting",(.304,.288,.343),(1.493,-1.522,0,0)),
}
route=[(-2.45,0),(2.475,0)]
