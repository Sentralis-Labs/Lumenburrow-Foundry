"""Materials Recovery Depot. Matching bale, cage, scales and handling equipment."""
from math import sin,cos
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy

category="structure"
theme=["modern","industrial","recycling"]
palette.extend("182438 304662 4b6c83 8ca8b4 d8e5df 1b6b62 35ae89 b7db5d f3b731 e46735 943347 38acc5 2362a3 736298 fcdf97 83594e".split())


def foot(x,y):
    box(x,y,.055,.127,.137,.11,16)


def panel(x,y,z,w,d,h,c):
    box(x,y,z,w,d,h,c)
    box(x,y-d/2,z,w*.86,.018,h*.78,16)


title="Materials Recovery Depot"


def baler():
    box(0,0,.11,1.768,1.241,.22,16)
    box(0,.496,1.146,1.591,.178,2.213,21)
    for s in (-1,1):
        x=.738*s
        box(x,0,1.247,.149,1.141,2.221,22)
        box(x,-.575,1.147,.174,.074,2.13,17)
    box(0,0,2.277,1.706,1.264,.243,21)
    rod((0,0,2.3),(0,0,2.714),.209,17,10)
    rod((0,0,1.425),(0,0,2.264),.114,19,10)
    box(0,-.046,1.434,1.274,.851,.181,18)
    for i in range(8):
        box((i-3.5)*.149,-.484,1.439,.149,.04,.128,24 if i%2 else 16)
    panel(.794,-.626,1.749,.26,.154,.474,20)
    for j in range(3):
        rod((.794,-.699,1.638+.118*j),(.794,-.731,1.638+.118*j),.04,[22,24,25][j],8)


def bale():
    for j in range(9):
        x=.019*sin(2*j)
        box(x,0,.038+j*.076,1.053+.018*cos(j),.792+.026*sin(j),.076,31 if j%3 else 30)
        box(x-.267,-.386,.037+j*.076,.413,.067,.054,30 if j%2 else 31)
    for s in (-1,1):
        x=.332*s
        for t in (-1,1):
            box(x,t*.412,.338,.043,.037,.676,17)
        box(x,0,.685,.043,.854,.019,17)
        box(x,-.431,.292,.084,.023,.047,19)


def cage():
    box(0,0,.151,1.501,1.18,.117,18)
    for s in (-1,1):
        x=s*.717
        for t in (-1,1):
            foot(x*.91,.478*t)
            box(x,t*.55,.869,.067,.067,1.521,17)
            box(x,t*.55,1.61,.103,.102,.127,24)
        for j in range(5):
            box(x,0,.371+j*.302,.053,1.133,.047,19)
        for j in range(5):
            box(x,(j-2)*.199,.892,.038,.039,1.422,18)
    for j in range(6):
        box(0,.547,.296+j*.249,1.473,.041,.046,19)
    for i in range(7):
        box((i-3)*.182,.547,.897,.034,.047,1.412,18)


def scale():
    box(0,0,.053,1.629,1.441,.106,16)
    box(0,0,.127,1.533,1.317,.074,19)
    for s in (-1,1):
        box(.741*s,0,.158,.058,1.314,.022,24)
    box(0,.68,.702,.118,.08,1.268,18)
    panel(0,.665,1.303,.554,.171,.279,17)
    for i in range(4):
        box((i-1.5)*.087,.56,1.303,.057,.028,.116,22)


def trolley():
    for s in (-1,1):
        x=s*.34
        for t in (-1,1):
            y=.473*t
            rod((x-.051,y,.101),(x+.051,y,.101),.101,16,10)
            rod((x-.066,y,.101),(x+.066,y,.101),.05,19,6)
            box(x,y,.18,.049,.068,.157,17)
        box(x,.542,.684,.059,.06,.923,18)
    box(0,0,.27,.873,1.24,.091,21)
    rod((-.409,.542,1.14),(.409,.542,1.14),.051,16,8)
    for j in range(2):
        y=(j-.5)*.583
        box(0,y,.542,.733,.499,.478,28-j)
        box(0,y,.775,.782,.539,.056,17)
        box(0,y,.801,.651,.403,.027,16)
        box(.367,y,.567,.023,.218,.154,20)


def fork():
    for s in (-1,1):
        x=.284*s
        box(x,-.133,.043,.155,1.157,.086,18)
        box(x,.417,.458,.155,.098,.916,17)
        box(x,-.64,.046,.158,.134,.092,24)
    for h in (.236,.741):
        box(0,.494,h,1.106,.095,.147,24)
    for i in range(7):
        box(.149*(i-3),.522,.494,.045,.068,.631,16)


items={
    baler:("Vertical baler","compression press",(1.77,2.43,1.254),(-2.648,1.62,0,0)),
    bale:("Bound cardboard","wire bale",None,[(0,1.414,.164,0),(2.328,1.61,.2095,0)]),
    cage:("Roll cage","mesh bin",(1.47,1.64,1.146),(2.328,1.61,0,0)),
    scale:("Platform scale","digital weighing",(1.614,.164,1.432),(0,1.414,0,0)),
    trolley:("Sorting trolley","bin cart",(.847,.8,1.212),(-2.113,-1.388,0,36)),
    fork:("Fork carriage","pallet tines",(1.111,.89,1.206),(1.895,-1.412,0,0)),
}
route=[(-3.9,0),(3.38,0)]
