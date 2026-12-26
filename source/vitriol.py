from source.mesh import pot,box,rod,loft,palette,faces
from source.collision import box as proxy
from math import cos,sin,pi,sqrt
palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme=["gothic","cellar","alchemy"]


def pinnacle(x,y,z,r,h):
    pot(x,y,z,[(0,.87*r),(.12*h,r),(.161*h,.684*r),(.856*h,.117*r),(h,.023*r)],19,6)
    pot(x,y,z+.704*h,[(0,.337*r),(.047*h,.338*r)],31,6)


def lancet(x,y,z,r,h,c,d=.079):
    for s in (-1,1):
        for j in range(6):
            t,u=j*pi/18,(j+1)*pi/18
            def edge(a,k):
                return (x+s*(r*(2*cos(a)-1)+k*(1-a*3/pi)),z+h*sin(a)/sin(pi/3)+k*sin(a))
            points=[edge(t,0),edge(u,0),edge(u,.198*r),edge(t,.198*r)]
            loft([[(a,b,g) for a,g in points[::s]] for b in (y-d,y+d)],c+j%2)


title="Gothic Alchemist Laboratory"
category="structure"


def pillars():
    for s in (-1,1):
        x=s*1.277
        box(x,0,.188,.446,.814,.376,18)
        box(x,0,1.318,.361,.653,2.114,20)
        for y in (-.331,.331):
            pot(x,y,.368,[(0,.119),(2.01,.105)],19,7)
        for z in (.411,2.306):box(x,0,z,.444,.773,.131,21)
        box(x,0,2.431,.445,.83,.144,18)


def gate():
    pillars()
    lancet(0,0,2.459,1.242,1.294,20,.351)
    for y in (-.354,.354):
        lancet(0,y,2.463,1.209,1.277,30,.079)
        rod((0,y,3.764),(0,1.42*y,3.764),.133,29,6)


def tiles():
    box(0,0,.057,3,3,.114,17)
    for i in range(5):
        for j in range(5):
            box((i-2)*.6,(j-2)*.6,.127,.587,.587,.032,18+(i+j)%2)
    for j in range(12):
        a=j*pi/6
        rod((.847*cos(a),.847*sin(a),.143),(.847*cos(a+pi/6),.847*sin(a+pi/6),.143),.031,28,4)
    for i in range(3):
        a=i*2*pi/3+.524
        pot(.647*cos(a),.647*sin(a),.129,[(0,.064),(.054,.064),(.061,.048)],29,6)
        rod((.647*cos(a),.647*sin(a),.144),(.647*cos(a+2*pi/3),.647*sin(a+2*pi/3),.144),.044,32,4)


def bench():
    for x in (-1.21,1.21):
        box(x,0,.119,.484,1.147,.238,18)
        box(x,0,.518,.366,.989,.642,19)
        rod((x,-.477,.509),(x,-.526,.509),.132,29,6)
    box(0,0,.843,3,1.212,.144,17)
    box(0,0,.931,2.944,1.167,.058,21)
    for x in (-.6,.6):box(x,-.613,.843,1.087,.022,.056,31)
    for x in (-1.309,1.309):box(x,.547,1.598,.164,.165,1.298,19)
    box(0,.493,2.221,2.911,.345,.133,18)
    for x in (-1.137,1.137):pinnacle(x,.49,2.273,.128,.44)


def niche():
    pillars()
    box(0,.293,1.693,2.282,.152,3.386,17)
    for x in (-.54,.54):
        box(x,.168,1.576,.832,.143,2.816,30)
        lancet(x,.096,2.336,.419,.644,28)
    for j in range(5):
        box(0,-.017,.249+j*.492,2.318,.718,.088,20)
        box(0,-.372,.242+j*.492,2.237,.051,.045,29)
    box(0,.021,3.357,3,.803,.175,19)
    for s in (-1,1):box(s*1.29,0,2.865,.305,.546,.811,20)


def flue():
    pillars()
    box(0,.373,1.493,2.268,.212,2.986,17)
    box(0,0,.156,2.382,1.655,.312,18)
    for x in (-.938,.938):box(x,0,.838,.355,1.152,1.173,20)
    box(0,0,1.491,2.36,1.314,.193,21)
    loft([[(u*w,v*d,z) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
          for w,d,z in ((1.155,.606,1.58),(.436,.394,2.291),(.436,.394,3.281))],19)
    for z in (2.366,3.166):box(0,0,z,1.03,.864,.126,18)
    for j in range(6):box((j-2.5)*.194,-.167,.413,.091,.75,.211,26+j%2)


def vault():
    pillars()
    for s in (-1,1):
        for y in (-1.294,1.294):
            rod((s*1.279,0,2.394),(0,y,3.196),.144,20,6)
    for y in (-1.294,1.294):lancet(0,y,2.437,1.213,.746,18,.206)
    for x in (-1.271,1.271):box(x,0,2.423,.422,3,.171,21)
    box(0,0,3.267,.201,2.978,.202,29)


items={
    gate:("Mercury passage","portal",None,(-4.231,2.974,0,0)),
    tiles:("Transmutation inlay","floor",(3,.143,3),(0,2.974,0,0)),
    bench:("Twin station workbench","bench",None,(4.231,2.974,0,0)),
    niche:("Reagent recess","shelves",(3,3.352,.791),(-4.231,-2.974,0,0)),
    flue:("Stone fume hearth","hearth",(3,3.261,1.293),(0,-2.974,0,0)),
    vault:("Cross rib vault","arch",None,(4.231,-2.974,0,0)),
}
legs=[proxy(s*1.277,1.228,0,.446,2.456,.804) for s in (-1,1)]
proxies={
    "gate":legs+[proxy(0,3.101,0,2.77,1.278,.746)],
    "bench":[proxy(0,.48,0,3,.96,1.212),proxy(0,1.552,-.553,2.767,1.184,.149),proxy(0,2.226,-.487,2.91,.132,.349)],
    "vault":legs+[proxy(0,2.849,0,2.981,1.024,3)],
}
route=[(-6.313,0),(6.317,0)]
