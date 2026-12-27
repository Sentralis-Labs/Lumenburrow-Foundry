"""Stone Cheese Cellar and Aging Bays. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("29313d 454955 666c70 89908b a8a999 d3ccb5 f7eacb fef5d7 132637 233e5c 3d6481 5a463d 885841 b68656 e5ae5a b06038".split())
theme = ["medieval","farm","cellar"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Stone Cheese Cellar and Aging Bays"


def flags():
    box(0,0,.083,3,3,.166,17)
    for i in range(5):
        for j in range(4):
            x,y = (i-2)*.596,(j-1.5)*.748
            box(x,y,.179,.591,.741,.082,18+(i+2*j)%3)


def stones():
    box(0,.076,1.241,3,.203,2.482,17)
    for i in range(7):
        for j in range(4):
            box((j-1.5)*.75,-.051,.176+i*.352,.741,.143,.341,18+(i+j)%3)
    box(0,0,2.467,3,.29,.266,21)


def record():
    stones()
    box(0,-.127,1.474,2.097,.134,1.293,24)
    for i in range(4):
        x = (i-1.5)*.462
        for j in range(3):
            z = 1.176+j*.319
            box(x,-.192,z,.394,.087,.211,22)
            for t in range(1+(i+2*j)%3):
                box(x-.102+t*.092,-.235,z,.039,.033,.119,28)
    for z in (.863,2.069):
        box(0,-.184,z,2.271,.198,.118,27)


def keystone():
    for s in sides:
        x = s*1.157
        box(x,0,1.091,.686,.245,2.182,17)
        for i in range(6):
            box(x,-.091,.182+i*.362,.679,.199,.349,18+i%3)
        box(x,0,.173,.686,.372,.346,17)
    box(0,0,2.373,3,.281,.454,20)
    for i in range(9):
        x = (i-4)*.303
        box(x,-.138,2.361,.294,.154,.307,21 if i==4 else 18+i%2)
    rod((0,-.169,2.36),(0,-.247,2.36),.116,25,7)


def alcoves():
    stones()
    for x in (-.701,.701):
        box(x,-.122,1.412,.961,.089,1.137,16)
        for s in sides:
            box(x+s*.493,-.153,1.402,.111,.136,1.295,21)
        for z in (.799,2.038):
            box(x,-.161,z,1.099,.139,.121,21)
        for i in range(6):
            y = -.217
            box(x+(i-2.5)*.141,y,1.399,.063,.097,1.14,27)
        rod((x,-.207,1.419),(x,-.287,1.419),.146,30,8)


def bays():
    for x in (-1.142,1.142):
        box(x,0,.438,.094,.281,.876,27)
        box(x,0,.098,.241,.473,.196,18)
    for z in (.363,.729):
        box(0,0,z,2.267,.101,.127,28)
    for i in range(5):
        x = (i-2)*.416
        box(x,-.083,.602,.327,.091,.393,25)
        rod((x,-.118,.618),(x,-.163,.618),.096,22,7)


def humidity():
    pot(0,0,0,[(0,.273),(.113,.257),(.239,.164)],18,8)
    pot(0,0,.134,[(0,.086),(1.087,.076)],27,7)
    rod((0,.11,1.357),(0,-.099,1.357),.318,25,12)
    rod((0,-.096,1.357),(0,-.139,1.357),.269,22,12)
    for i in range(10):
        a = i*tau/10
        box(.222*cos(a),-.141,1.357+.222*sin(a),.047,.041,.051,24)
    rod((0,-.155,1.357),(-.123,-.155,1.482),.023,31,5)
    rod((0,-.119,1.357),(0,-.181,1.357),.047,30,6)
    for s in sides:
        box(s*.091,0,.786,.088,.119,.497,26)


def bootwell():
    box(0,0,.091,2.332,.571,.182,17)
    for x in (-1.078,1.078):
        box(x,0,.172,.129,.563,.229,19)
    for i in range(13):
        x = (i-6)*.149
        box(x,0,.176,.103,.527,.111,27)
        for y in (-.161,0,.161):
            box(x,y,.232,.084,.087,.099,21)


def cornice():
    box(0,0,.103,3,.429,.206,18)
    for i in range(6):
        x = (i-2.5)*.5
        box(x,-.202,.125,.397,.166,.176,19+i%2)
        box(x,-.111,.267,.498,.585,.122,21)
    box(0,-.037,.348,3,.527,.102,27)


items = {
    flags: ("Cool stone flags","cellar floor",(3,.22,3),[(x,0,0,0) for x in (-3,0,3)]),
    record: ("Aging batch ledger wall","inventory tags",(3,2.6,.323),(-3,1.162,0.22,0)),
    keystone: ("Blue seal cellar portal","entry passage",None,(0,1.162,0.22,0)),
    alcoves: ("Slatted maturation niches","stone alcoves",(3,2.6,.331),(3,1.162,0.22,0)),
    bays: ("Batch divider rail","zone tags",(2.372,.815,.261),(-3,-1.179,0.22,0)),
    humidity: ("Moisture indicator stand","cellar dial",(.443,1.558,.341),(0,-1.13,0.22,0)),
    bootwell: ("Entrance brush trench","brush bed",(2.313,.254,.548),(3,-1.117,0.22,0)),
    cornice: ("Stepped corbel string","vault cap",(3,.376,.524),[(x,1.162,2.82,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.130

proxies = {"keystone":[proxy(s*1.157,1.073,0,.686,2.146,.296) for s in sides]+[proxy(0,2.373,0,3,.454,.3)]}
