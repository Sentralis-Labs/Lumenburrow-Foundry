"""Woolgate. Upland sheepfold with an open swing gate."""
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
from math import tau,sin,cos
title="Woolgate   /   Stock pen"
category="structure"
theme=["farm","rural"]
palette.extend("463337 70453a 925c44 c78554 dab371 f8d990 676468 989495 e6dcce 667449 99a147 417570".split())
sides=(-1,1)


def hurdle():
    for j in range(9):
        x=(j-4)*.263
        box(x,0,.571,.119,.141,1.142,17)
        box(x,0,1.094,.137,.159,.121,19)
    for j in range(7):
        for k in range(8):
            y=.109*(-1)**(j+k)
            z=.175+j*.123
            rod(((k-4)*.263,y,z),((k-3)*.263,-y,z),.051,18+j%2)


def pen():
    for x,y in ((-.633,.633),(.633,.633),(-.633,-.633)):
        box(x,y,.647,.158,.158,1.294,17)
    for j in range(3):
        z=.268+j*.397
        box(0,.633,z,1.259,.092,.181,18)
        box(-.633,0,z,.092,1.259,.181,18)
    rod((-.633,.513,.441),(-.488,.65,1.141),.064,20)


def salt():
    box(0,0,.169,1.566,.698,.338,22)
    for s in sides:
        box(0,s*.302,.423,1.577,.117,.187,23)
        box(.734*s,0,.429,.117,.569,.199,23)
    for j in range(4):
        box((j-1.5)*.318,.021*(j%2),.436,.277,.361,.219+.057*(j%2),24)


def bench():
    for s in sides:
        for t in sides:
            box(.85*s,.38*t,.339,.141,.152,.678,17)
        box(.846*s,0,.265,.152,.981,.163,18)
    for j in range(5):
        box(0,(j-2)*.207,.69,1.986,.199,.126,19+j%2)
    for j in range(6):
        a=j*tau/6
        pot(.367+.271*cos(a),.227*sin(a),.742,[(0,.161),(.134,.241),(.219+j*.011,.171)],24,8)
    pot(.367,0,.746,[(0,.217),(.194,.24),(.315,.151)],24,8)
    for s in sides:
        rod((-.815,.144*s,.784),(-.303,-.126*s,.784),.051,22)


def hay():
    for s in sides:
        box(s*.631,0,.794,.127,.113,1.588,17)
        box(s*.631,0,.091,.199,.769,.182,18)
        rod((s*.631,0,1.532),(s*.321,0,1.223),.034,16)
    pot(0,0,.383,[(0,.249),(.417,.486),(.776,.428),(.971,.216)],20,12)
    for j in range(10):
        a=tau*j/10
        for s in sides:
            b=a+s*tau/10
            rod((.241*cos(a),.241*sin(a),.391),(.54*cos(b),.54*sin(b),.867),.027,17,5)
            rod((.54*cos(b),.54*sin(b),.867),(.413*cos(a),.413*sin(a),1.241),.027,17,5)


def gate():
    box(0,0,.686,.164,.166,1.372,17)
    box(1.703,0,.652,.117,.131,1.279,18)
    for j in range(3):
        box(.844,0,.247+j*.438,1.652,.114,.156,19)
    rod((.109,-.074,.228),(1.652,-.074,1.102),.079,18)
    for z in (.273,1.073):
        pot(0,0,z-.068,[(0,.133),(.128,.133)],22,8)
        box(.179,-.091,z,.423,.068,.081,22)
    box(1.686,-.106,.989,.213,.141,.101,27)


items={
    gate:("Swing gate","pivot latch",None,(-.924,-.693,0,90)),
    hurdle:("Woven hurdle","wattle rails",(2.189,1.129,.221),(2.139,-.693,0,0)),
    pen:("Pen return","corner rails",None,(-1.648,1.813,0,0)),
    salt:("Salt trough","mineral blocks",(1.552,.531,.697),(1.923,1.396,0,4)),
    bench:("Shearing bench","wool shears",(1.962,.891,.986),(-2.387,-1.937,0,0)),
    hay:("Hay net","suspended feed",(1.339,1.486,.797),(2.039,-2.014,0,5)),
}
proxies={"gate":[proxy(.847,.664,0,1.81,1.293,.197)],
         "pen":[proxy(0,.654,-.633,1.403,1.278,.164),proxy(-.633,.654,.067,.151,1.278,1.191)]}
route=[(0,2.36),(0,-2.56)]
