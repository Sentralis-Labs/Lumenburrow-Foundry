"""Stylized Alpine Hare Shelters. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["stylized","alpine","hare"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("261f34 633d44 b9714b e59f62 f8c082 fff1d7 174857 287b70 f7b13b 645c7c abcecf f37880".split())
sides = (-1,1)


from source.collision import box as proxy


def oval(x,y,z,w,d,h,c,n=6,dx=0,dy=0):
    loft([[(x+w*r*cos(2*pi*i/n)+dx*t,y+d*r*sin(2*pi*i/n)+dy*t,z+h*t)
           for i in range(n)] for t,r in [(-1,.31),(-.34,.984),(.31,1),(1,.29)]],c)



title = "Stylized Alpine Hare Shelters"

def drift():
    for i in sides:
        oval(i*.491,0,.278,.199,.531,.278,B)
        oval(i*.496,.011,.45,.219,.557,.221,W)
    oval(0,.039,.634,.704,.569,.199,B,8)
    oval(0,0,.726,.713,.59,.172,W,8)


def talus():
    for i in sides:
        oval(i*.479,0,.273,.192,.506,.273,I,5)
        oval(i*.527,-.373,.174,.231,.243,.174,S,5)
    oval(0,0,.566,.774,.67,.161,I,7)
    oval(0,.039,.684,.664,.508,.114,F)
    oval(-.318,.074,.79,.304,.332,.086,B)


def root():
    for i in sides:
        for j in (-1,0,1):
            rod((i*.612,j*.399,.103),(i*.359,j*.201,.622),.122,H,6)
        oval(i*.57,0,.148,.187,.63,.148,O)
    rod((-.476,0,.597),(.476,0,.597),.177,O,8)
    pot(0,0,.582,[(0,.395),(.388,.239)],H,8)
    pot(0,0,.951,[(0,.242),(.084,.257)],P,8)
    pot(0,0,1.022,[(0,.149),(.017,.153)],T,8)
    oval(.307,-.167,.819,.191,.197,.089,F)


def willow():
    for i in sides:
        oval(i*.517,0,.112,.161,.641,.112,F)
    for j in range(-2,3):
        y=j*.221
        for i in sides:
            rod((.59*i,y,.087),(0,y,.982),.069,H,6)
            oval(.472*i,y,.312,.104,.152,.206,F if j%2 else S,6,-.074*i,0)
            oval(.163*i,y,.751,.196,.158,.233,F if j%2 else S,6,-.109*i,0)
    rod((0,-.619,.956),(0,.619,.956),.072,T,6)


def grass():
    oval(0,0,.048,.688,.627,.048,H,8)
    for j in range(11):
        a=pi*(j-5)/6
        x,y=.489*sin(a),.48*cos(a)
        oval(x,y,.111,.15,.154,.099,T if j%2 else G)
        oval(x,y,.268,.083,.085,.177+j%3*.039,F,5,x*.21,y*.16)


def ledge():
    oval(0,0,.178,.728,.548,.178,I,7)
    oval(0,0,.377,.672,.553,.159,S,7)
    pot(0,0,.489,[(0,.547),(.084,.565)],I,8)
    for i in sides:
        oval(i*.604,.067,.324,.169,.242,.146,F)
        oval(i*.658,.079,.48,.119,.184,.065,W)


def heather():
    oval(0,0,.037,.72,.653,.037,F,8)
    for i in sides:
        for j in (-1,0,1):
            x,y=.476*i,.314*j
            oval(x,y,.189,.172,.24,.167,S if j else F)
            for a in (-1,0,1):
                b=x+a*.091
                h=.388+.039*a*i-.03*j
                rod((x,y,.218),(b,y,h),.017,O)
                oval(b,y,h,.049,.067,.079,C if j else P,5)
    oval(0,.48,.164,.424,.167,.124,F)


def forage():
    oval(0,0,.043,.733,.457,.043,O,8)
    for j in range(-2,3):
        x=j*.238
        oval(x,.118,.134,.173,.22,.109,S)
        for i in sides:
            oval(x,.128,.269,.089,.069,.224-.031*abs(j),F if j%2 else B,6,i*.081,i*.063)
        rod((x,.102,.143),(x,-.01,.432),.018,H)
        oval(x,-.01,.433,.066,.061,.076,G,5)


items = {
    drift: ("Snow drift hollow","snow",(1.42,.9,1.2),(-4.5,1.967,0,0)),
    talus: ("Alpine stone shelter","rock",(1.49,.84,1.22),(-1.5,1.967,0,0)),
    root: ("Stump root tunnel","root",(1.39,1.04,1.25),(1.5,1.967,0,0)),
    willow: ("Bent willow cover","willow",(1.36,1.02,1.24),(4.5,1.967,0,0)),
    grass: ("Dry grass form","form",(1.35,.4,1.27),(-4.5,-1.967,0,0)),
    ledge: ("Mossy lookout stone","lookout",(1.39,.57,1.14),(-1.5,-1.967,0,0)),
    heather: ("Heather nursery form","nest",(1.4,.46,1.26),(1.5,-1.967,0,0)),
    forage: ("Alpine clover bank","clover",(1.38,.47,.85),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]

proxies = {slug:[proxy(i*.492,.191,0,.394,.382,1.08) for i in sides]+
           [proxy(0,(h+.382)/2,0,1.329,h-.382,.87)]
           for slug,h in [("drift",.886),("talus",.824),("root",1.021),("willow",.991)]}
for slug in ("heather","grass"):
    proxies[slug] = [proxy(0,.043,0,1.274,.086,1.17),
                     proxy(0,.218,-.482,.701,.264,.216)] + [
        proxy(i*.512,.212,0,.278,.253,.937) for i in sides]
