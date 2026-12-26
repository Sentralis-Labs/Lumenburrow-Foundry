from source.mesh import loft,faces
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
theme=["cartoon","phoenix","fire"]


palette.extend("552936 874337 bb6744 e99f52 ffd18e".split())


def ball(x,y,z,r,c,n=6):
    pot(x,y,z-r,[(0,.47*r),(.753*r,r),(1.503*r,.857*r),(2*r,.328*r)],c,n)



from source.collision import box as proxy


def flame(x,y,z,r,h,c):
    loft([[(x+t*t*.41*r+u*cos(k*pi/3),y+u*sin(k*pi/3),z+h*t) for k in range(6)]
          for t,u in ((0,r*.416),(.28,r),(.637,r*.72),(1,.054*r))],c)


title="Cartoon Phoenix Sanctuary"
category="structure"


def disc():
    pot(0,0,1.036,[(0,.762),(.066,.887),(.179,.887),(.214,.829)],21,12)
    pot(0,0,1.162,[(0,.903),(.037,.903)],22,12)


def arch():
    pot(0,0,0,[(0,.863),(.177,.941),(.546,.696),(1.093,.787)],28,10)
    disc()
    for s in (-1,1):
        rod((s*.628,.139,.843),(s*.926,.339,1.116),.114,29,7)
        rod((s*.916,.328,1.11),(s*1.103,.481,1.463),.142,29,7)
        rod((s*1.103,.481,1.423),(s*1.103,.481,2.266),.13,21,7)
        rod((s*1.103,.481,2.252),(s*.911,.481,2.613),.131,21,7)
        rod((s*.923,.481,2.604),(s*.317,.481,2.911),.131,21,7)
    rod((0,.181,2.927),(0,.718,2.927),.381,22,12)
    rod((0,.127,2.927),(0,.242,2.927),.266,20,8)


def lantern():
    pot(0,0,0,[(0,.713),(.133,.817),(.226,.642),(.964,.641),(1.132,.784)],19,8)
    for j in range(8):
        a=j*pi/4
        rod((.623*cos(a),.623*sin(a),.188),(.623*cos(a),.623*sin(a),1.051),.106,32,7)
    disc()
    for j in range(8):
        a=(j+.5)*pi/4
        ball(.6*cos(a),.6*sin(a),.622,.161,22)


def caldera():
    pot(0,0,0,[(0,1.023),(.304,.968),(.883,.769),(1.128,.827)],16,9)
    for j in range(11):
        a=j*pi*2/11
        flame(.81*cos(a),.81*sin(a),.236,.218,.616+.181*(j%2),19+j%3)
    disc()


def wings():
    pot(0,0,0,[(0,.741),(.131,.841),(.313,.559),(.849,.467),(1.14,.76)],25,9)
    for s in (-1,1):
        for j in range(5):
            p=(s*.87,-.217+j*.099,.416+.162*j)
            rod((s*.371,-.201,.499),p,.12,20+j%3,7)
            rod(p,(s*(.959+.11*j),-.217+j*.099,.431+.29*j),.123,20+j%3,7)
    disc()


def cloud():
    pot(0,0,0,[(0,.557),(.204,.667),(1.148,.389)],27,9)
    for j in range(8):
        a=j*pi/4
        ball(.578*cos(a),.578*sin(a),.754,.364 if j%2 else .455,23 if j%2 else 27,8)
    disc()


def nest():
    pot(0,0,0,[(0,.912),(.151,.829),(.474,.576),(1.084,.775)],32,11)
    for j in range(14):
        a=j*pi/7
        rod((.515*cos(a),.515*sin(a),.317),(.959*cos(a+.62),.959*sin(a+.62),1.121),.129,33+j%3,7)
    disc()


items={
    arch:("Sunrise gateway","arch",None,(-3.086,2.332,0,0)),
    lantern:("Amber lantern","lantern",None,(0,2.332,0,0)),
    caldera:("Volcanic crown","volcano",None,(3.086,2.332,0,0)),
    wings:("Golden wing altar","wings",None,(-3.086,-2.332,0,0)),
    cloud:("Cloud pedestal","cloud",None,(0,-2.332,0,0)),
    nest:("Woven fire nest","nest",None,(3.086,-2.332,0,0)),
}
proxies={fn.__name__:[proxy(0,.625,0,1.442,1.25,1.441)] for fn in items}
proxies["arch"]+=[proxy(1.086*s,1.862,-.441,.28,1.225,.35) for s in (-1,1)]+[proxy(0,2.837,-.45,1.866,.42,.341)]
route=[(-5.531,0),(5.537,0)]
