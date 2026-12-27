from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("191d2d 34323b 5a4947 886146 b68c5f ddb583 f6e3bc fff8e6 9aabba 728496 973e33 e37832".split())
theme = ["coast","dunes","wildlife"]
category = "animal"


from math import cos, sin, tau


title = "Dune Shorebirds and Nest Scrapes"


from source.mesh import loft


def oval(x,y,z,w,d,h,c,n=7):
    loft([[(x+w*r*cos(tau*i/n),y+d*r*sin(tau*i/n),z+h*t) for i in range(n)]
          for t,r in ((-1,.31),(-.31,.956),(.33,.963),(1,.34))],c)


def feet(z,w,c):
    for s in (-1,1):
        x=w*s
        oval(x,-.016,.005,w*.53,w*.921,.005,c,6)
        rod((x,0,.005),(x,.018,z*.541),w*.142,c,6)
        rod((x,.018,z*.524),(x,0,z),w*.157,c,6)


def body(z,w,d,c,b):
    oval(0,0,z,w,d,w*.872,c)
    oval(0,.021,z+.031,w*.976,d*.899,w*.671,b)
    for s in (-1,1):
        oval(s*w*.787,d*.241,z+.004,w*.297,d*.761,w*.636,b)
        rod((s*w*.806,d*.538,z+.022),(s*w*.354,d*1.32,z+.019),w*.186,b,5)
    rod((0,d*.7,z),(0,d*1.406,z+.015),w*.296,b)


def head(y,z,r,c,b):
    oval(0,y,z,r,r*1.137,r*.915,c)
    oval(0,y+.003,z+r*.539,r*.91,r,r*.48,b)
    for s in (-1,1):
        oval(s*r*.777,y-r*.422,z+.009,r*.194,r*.158,r*.17,16,6)
        oval(s*r*.915,y-r*.461,z+.012,.002,.002,.002,23,5)


def plover():
    feet(.09,.034,27)
    body(.124,.066,.099,23,20)
    head(-.077,.194,.05,22,20)
    rod((0,-.121,.192),(0,-.159,.188),.011,16,6)
    oval(0,-.071,.158,.053,.042,.013,16)


def stilt():
    feet(.231,.042,27)
    body(.268,.073,.153,23,16)
    rod((0,-.096,.261),(0,-.161,.393),.041,23,8)
    head(-.166,.392,.046,23,16)
    rod((0,-.204,.393),(0,-.338,.38),.008,16,6)


def curlew():
    feet(.184,.046,25)
    body(.241,.094,.162,21,19)
    rod((0,-.109,.251),(0,-.172,.356),.044,21,8)
    head(-.176,.373,.054,21,18)
    for i in range(4):
        rod((0,-.223-.046*i,.372-.006*i*i),(0,-.269-.046*i,.372-.006*(i+1)**2),.012-.0014*i,17,6)
    for s in (-1,1):
        for i in range(3):
            oval(.09*s,-.004+.042*i,.244,.011,.019,.014,20,5)


def catcher():
    feet(.127,.039,27)
    body(.188,.092,.168,23,16)
    oval(0,-.107,.236,.084,.082,.081,16)
    head(-.149,.293,.059,17,16)
    rod((0,-.184,.291),(0,-.293,.287),.018,27,6)
    for s in (-1,1):
        oval(s*.091,.047,.192,.014,.063,.027,23)
        oval(s*.048,-.174,.301,.012,.012,.012,27,6)
        oval(s*.057,-.175,.302,.007,.007,.007,16,6)


def avocet():
    feet(.17,.038,25)
    body(.207,.078,.137,23,24)
    rod((0,-.077,.219),(0,-.138,.329),.036,23,8)
    head(-.149,.334,.047,23,16)
    rod((0,-.183,.331),(0,-.274,.313),.009,16,6)
    rod((0,-.271,.313),(0,-.344,.343),.007,16,6)


def chick():
    feet(.031,.019,18)
    oval(0,0,.056,.042,.052,.037,21)
    for s in (-1,1):
        oval(.032*s,.011,.061,.016,.031,.021,19,6)
    head(-.029,.099,.034,22,21)
    rod((0,-.054,.099),(0,-.085,.093),.006,17,6)


def clutch():
    pot(0,0,0,[(0,.199),(.029,.184),(.041,.154)],21,10)
    for i in range(9):
        x,y=.123*cos(tau*i/9),.123*sin(tau*i/9)
        oval(x,y,.042,.039,.031,.018,19+i%3,6)
    for x,y in ((-.047,0),(.039,.033),(.019,-.046)):
        oval(x,y,.066,.032,.043,.034,22)
        for i in (-1,0,1):
            oval(x+i*.013,y+i*.017,.097-abs(i)*.009,.006,.007,.005,18,5)


def brooder():
    pot(0,0,0,[(0,.175),(.039,.138)],20,10)
    body(.091,.087,.149,22,25)
    head(-.121,.163,.054,23,17)
    rod((0,-.169,.158),(0,-.233,.147),.013,27,6)
    for i in range(7):
        oval(.128*cos(tau*i/7),.128*sin(tau*i/7),.039,.038,.043,.023,21,6)



items = {
    plover: ("Collared plover","shore",None,(-3,1.2,0,0)),
    stilt: ("Long legged stilt","wader",None,(-1,1.2,0,0)),
    curlew: ("Speckled curlew","curved",None,(1,1.2,0,0)),
    catcher: ("Orange bill oystercatcher","coast",None,(3,1.2,0,0)),
    avocet: ("Upturned bill avocet","marsh",None,(-3,-1.2,0,0)),
    chick: ("Downy plover chick","nest",None,(-1,-1.2,0,0)),
    clutch: ("Speckled egg scrape","clutch",None,(1,-1.2,0,0)),
    brooder: ("Brooding dune bird","brood",None,(3,-1.2,0,0)),
}
route = [(-5.442,0),(5.442,0)]
