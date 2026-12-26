from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("151932 283254 40527a 667fa3 a4bdd4 e9f9ef 246475 35a7ac 7dddd3 24565e 449673 a4cb65 eec564 fd8338 cb4547 fff3bc".split())
theme=["stylized","fjord","atlantic"]


title="Stylized North Atlantic Seabirds"
category="animal"


def oval(x,y,z,w,d,h,c,n=8):
    loft([[(x+w*r*cos(i*2*pi/n),y+d*r*sin(i*2*pi/n),z+t*h) for i in range(n)]
          for t,r in ((-1,.367),(-.41,.946),(.396,1),(.912,.473))],c)


def body(z,w,d,h,c,wing,feet,y=0):
    for s in (-1,1):
        x=s*.509*w
        oval(x,-.041,.021,.049,.089,.021,feet,6)
        rod((x,0,.024),(x,y,z),.019,feet,6)
    oval(0,y,z,w,d,h,c)
    for s in (-1,1):
        oval(.879*w*s,y+d*.207,z+.166*h,w*.286,d*.892,h*.716,wing)
    rod((0,y+.464*d,z+.181*h),(0,y+1.306*d,z+.366*h),.424*w,wing,5)


def bill(y,z,end,tip,w,h,c):
    loft([[(a*w*cos(i*pi/3),v,t+a*h*sin(i*pi/3)) for i in range(6)]
          for a,v,t in ((1,y,z),(.18,end,tip))],c)


def face(y,z,r,c,eye=16):
    oval(0,y,z,r,r*.939,r,c)
    for s in (-1,1):
        oval(.73*s*r,y-.566*r,z+.131*r,.194*r,.194*r,.224*r,eye,6)


def puffin():
    body(.213,.133,.148,.142,21,16,29)
    oval(0,-.084,.373,.134,.126,.134,16)
    for s in (-1,1):
        oval(.079*s,-.157,.375,.056,.061,.08,21)
        oval(.105*s,-.193,.391,.018,.022,.022,16,6)
    def rim(y,z,w,h):
        return [(w*cos(i*pi/4),y,z+h*sin(i*pi/4)) for i in range(8)]
    join=rim(-.249,.346,.055,.071)
    loft([rim(-.168,.35,.069,.079),join],28)
    loft([join,rim(-.317,.314,.014,.024)],29)


def gull():
    body(.264,.155,.267,.162,21,19,28)
    face(-.207,.427,.114,21)
    bill(-.269,.406,-.438,.401,.042,.049,28)
    oval(0,-.401,.383,.026,.022,.022,30,6)


def gannet():
    body(.302,.208,.321,.179,21,20,17)
    for s in (-1,1):oval(s*.164,.289,.342,.064,.19,.089,16)
    rod((0,-.182,.329),(0,-.272,.598),.104,21,8)
    face(-.308,.625,.119,31)
    bill(-.39,.607,-.629,.531,.058,.067,19)


def shag():
    body(.336,.163,.233,.242,17,25,16,.025)
    rod((0,-.066,.421),(0,-.144,.738),.081,17,8)
    face(-.147,.766,.092,17,24)
    rod((0,-.173,.818),(0,-.249,.915),.024,16,5)
    bill(-.189,.749,-.398,.743,.033,.038,28)
    oval(0,-.216,.719,.056,.047,.042,29)


def tern():
    body(.151,.095,.176,.086,21,20,30)
    face(-.148,.237,.077,21)
    oval(0,-.148,.275,.084,.078,.048,16)
    bill(-.196,.222,-.336,.199,.028,.029,30)
    for s in (-1,1):rod((0,.163,.17),(s*.073,.398,.19),.024,20,4)


def razorbill():
    body(.236,.12,.153,.177,21,16,17)
    face(-.049,.421,.104,16,20)
    oval(0,-.169,.406,.049,.101,.052,17)
    oval(0,-.212,.406,.048,.009,.053,21)
    for s in (-1,1):rod((s*.079,-.105,.43),(s*.03,-.164,.428),.007,21,4)


items={
    puffin:("Atlantic puffin","puffin",(.253,.472,.363),(-1.463,1.62,0,0)),
    gull:("Herring gull","gull",(.311,.463,.588),(0,1.62,0,0)),
    gannet:("Northern gannet","gannet",(.414,.63,.774),(1.463,1.62,0,0)),
    shag:("European shag","shag",(.308,.758,.469),(-1.463,-1.62,0,0)),
    tern:("Arctic tern","tern",(.192,.274,.402),(0,-1.62,0,0)),
    razorbill:("Razorbill","auk",(.241,.469,.291),(1.463,-1.62,0,0)),
}
route=[(-2.22,0),(2.23,0)]
