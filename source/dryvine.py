from math import sin, cos, tau
from source.mesh import loft, rod, palette, pot

palette.extend("442629 65322a 87432e a65732 ce6a35 dd8b38 edb854 f4ce7b 3d492f 535935 747039 959444 536643 788457 9da670 c5bb73".split())
category = "vegetation"
theme = ["dry forest", "deciduous", "scrub"]


def bud(x,y,z,w,d,h,c,turn=0):
    # Four creases around an offset tip suggest a dry, folded leaf mass.
    loft([[(x+w*(s*cos(a*tau/4+turn)+shift),y+d*s*sin(a*tau/4+turn),z+h*k)
           for a in range(4)] for k,s,shift in ((-.43,.348,0),(0,1,0),(.57,.243,.31))],c)


def stem(a,b,r=.048,c=18):
    rod(a,b,r,c,3)

from source.collision import box as proxy

title = "Woody Climbers on Deadwood"


def spiral():
    pot(0,0,0,[(0,.259),(2.821,.108)],16,6)
    stem((0,0,2.013),(.724,.113,2.612),.103,17)
    def point(i):
        a=i*1.201
        return (.204*cos(a),.204*sin(a),.101+.203*i)
    for i in range(13):
        stem(point(i),point(i+1),.071,20)
        if i%2==0:
            x,y,z=point(i+1)
            bud(x*1.414,y*1.414,z,.351,.22,.44,25+i%3,i)


def swag():
    for x in (-.927,.927):
        pot(x,0,0,[(0,.177),(2.383+x*.236,.092)],17,5)
        stem((x,0,1.611),(x*1.351,.079,2.074),.104,16)
    def point(i):
        return (.23175*i,-.092,1.326+.041*i*i+.056*i)
    for i in range(-4,4):
        stem(point(i),point(i+1),.061,19)
        if i%2:
            x,y,z=point(i)
            stem((x,y,z),(x,y-.118,z-.611),.037,19)
            bud(x,y-.11,z-.476,.273,.174,.622,20+i%3)


def crawl():
    rod((-1.238,0,.206),(1.116,0,.206),.206,16,6)
    stem((-.449,0,.219),(-.852,.023,.921),.166,17)
    for i in range(7):
        x=i*.304-1.114
        y=.207*sin(i*1.138)
        stem((x,y,.299),(x+.308,.207*sin((i+1)*1.138),.343),.054,18)
        bud(x+.096,y,.426+.058*cos(i),.279,.347,.413,24+i%4)


def curtain():
    pot(-.803,0,0,[(0,.236),(2.271,.154)],16,6)
    stem((-.828,0,1.91),(1.173,0,2.308),.174,17)
    for i in range(5):
        x=i*.368-.503
        z=1.96+i*.074
        t=.614+.164*(i%3)
        stem((x,0,z),(x,-.162,t),.051,19)
        bud(x,-.136,t+.116,.216,.226,.541,25+i%3)
        bud(x,-.091,z-.173,.244,.171,.331,28+i%3)


def fork():
    pot(0,0,0,[(0,.198),(.972,.159)],17,6)
    for s in (-1,1):
        stem((0,0,.786),(s*.893,.063,2.559),.123,16)
        for i in range(3):
            x=s*(.141+.287*i)
            z=1.063+.569*i
            stem((x,0,z),(x+s*.334,-.251,z+.249),.059,19)
            bud(x+s*.314,-.241,z+.233,.314,.296,.496,24+i)
    stem((-.821,0,2.362),(.821,0,2.362),.043,20)
    bud(0,0,2.461,.418,.249,.403,21)


def loop():
    pot(0,0,0,[(0,.243),(1.441,.198)],16,6)
    stem((0,0,.973),(.824,0,1.667),.118,17)
    def point(i):
        a=i*tau/12
        return (.511+.451*cos(a),-.131,1.008+.516*sin(a))
    for i in range(12):
        stem(point(i),point(i+1),.059,20)
        if i in (0,2,5,8,9,10):
            x,y,z=point(i)
            bud(x,y,z,.224,.192,.312,27+i%4,i)


def spring():
    pot(0,0,0,[(0,.404),(.539,.317)],17,6)
    for i in range(5):
        a=i*tau/5
        x,y=.894*cos(a),.652*sin(a)
        stem((.241*x,.241*y,.313),(x*.549,y*.549,1.511),.068,18)
        stem((x*.549,y*.549,1.493),(x,y,1.081),.051,19)
        bud(x,y,1.028,.333,.276,.467,28+i%3,a)
    bud(0,0,.851,.416,.431,.627,24)


def crown():
    pot(0,0,0,[(0,.281),(2.342,.114)],16,6)
    for i in range(4):
        a=i*tau/4+.48
        x,y=.637*cos(a),.597*sin(a)
        stem((0,0,1.524),(x,y,2.594),.122,17)
        bud(x*.73,y*.73,2.314,.56,.374,.414,25+i%3,a)
        stem((x*.804,y*.804,2.201),(x,y,1.604),.044,19)
        bud(x,y,1.556,.224,.197,.521,20+i%3)


items = {
    spiral: ("Helical bole climber", "twining trunk", (.257,2.472,.259),(-4.5,1.8,0,0)),
    swag: ("Two snag festoon", "swag hanging", None,(-1.5,1.8,0,0)),
    fork: ("Fork climbing braid", "forking branch", (.27,.932,.261),(1.5,1.8,0,0)),
    crown: ("High crown parasite", "fruit clusters", (.276,2.131,.241),(4.5,1.8,0,0)),
    crawl: ("Fallen bole creeper", "groundcover log", (2.216,.361,.336),(-4.5,-1.8,0,0)),
    curtain: ("Snag curtain vine", "leaf trails", None,(-1.5,-1.8,0,0)),
    loop: ("Looping branch vine", "tendril circle", (.37,1.318,.351),(1.5,-1.8,0,0)),
    spring: ("Stump fountain climber", "trailing stems", (.521,.498,.482),(4.5,-1.8,0,0)),
}
proxies = {
    "swag":[proxy(x,1.162,0,.208,2.324,.226) for x in (-.927,.927)],
    "curtain":[proxy(-.803,1.103,0,.337,2.206,.348)],
}
route = [(-5.91,0),(5.91,0)]
