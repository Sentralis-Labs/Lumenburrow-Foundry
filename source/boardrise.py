from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy

palette.extend("483031 7d4233 a75136 c67a4d c5996d deb586 ebc89a f6dcb6 fcede2 363e4b 606574 8e9597 345967 59828a 89b2ad b6cec1".split())
category = "structure"
theme = ["dune", "coast", "management", "beach"]
grade = .3


def grass(x,y,z):
    for i in range(-2,3):
        rod((x,y,z),(x+.077*i,y+.079*(i%2),z+.532-.069*abs(i)),.036,28+i%3,3)

title = "Elevated Dune Access"


def board():
    for i in range(12):
        box((i-5.5)*.25,0,.844,.25,2.326,.112,21+i%2)
    for y in (-.866,.866):
        box(0,y,.723,3,.184,.184,26)
        for x in (-1.157,1.157):
            pot(x,y,0,[(0,.117),(.721,.099)],25,8)
            rod((x,y,.262),(x*.431,y,.688),.089,26)


def edge(y):
    for x in (-1.342,0,1.342):
        box(x,y,1.321,.118,.107,.926,26)
        box(x,y,1.736,.135,.143,.164,18)
    box(0,y,1.624,2.914,.124,.096,27)


def approach():
    box(0,0,.15,3,2.367,.3,22)
    for i in range(12):
        x=(i-5.5)*.25
        h=(i+1)*.05
        box(x,0,.3+h/2,.25,2.267,h,20+i%2)
        if i%3==0:
            box(x,0,.302+h,.062,1.495,.008,24)
    for y in (-1.003,1.003):
        for i in (0,5,11):
            x=(i-5.5)*.25
            box(x,y,.793+i*.05,.137,.136,.921,26)
        rod((-1.405,y,1.205),(1.412,y,1.772),.077,18)


def descent():
    for i in range(12):
        x=(i-5.5)*.25
        z=.9-i*.05
        box(x,0,z-.05,.25,2.198,.1,26+i%2)
        for y in (-.977,.977):
            box(x,y,z+.069,.133,.111,.191,20)
            if i%3==0 or i==11:
                box(x,y,(z-.064)/2,.159,.154,z-.064,25)
    for y in (-.974,.974):
        rod((-1.433,y,1.006),(1.433,y,.431),.079,22)
        rod((-1.39,y,.784),(1.39,y,.228),.084,26)


def survey():
    board()
    edge(-1.021)
    for x in (-1.34,1.34):
        box(x,1.038,1.793,.129,.144,1.857,25)
    box(0,1.019,1.276,2.723,.127,.793,28)
    box(0,1.019,2.496,2.723,.127,.486,28)
    for x in (-.878,.661):
        box(x,1.054,1.961,.091,.187,.66,26)
    box(0,1.019,2.821,2.925,.443,.184,18)


def shade():
    board()
    for y in (-1.017,1.017):
        edge(y)
        for x in (-1.078,1.078):
            box(x,y,2.126,.132,.159,2.502,28)
        box(0,y,3.322,2.929,.133,.178,25)
    for i in range(9):
        box((i-4)*.331,0,3.423,.217,2.539,.137,20+i%2)


def sandtrap():
    board()
    edge(1.025)
    for i in range(5):
        x=(i-2)*.556
        box(x,-1.013,1.13,.114,.157,.523,27)
        rod((x,-.897,1.089),(x,-1.309,1.383),.053,17)
    for z in (1.093,1.377):
        box(0,-.893-(z-1.093)*1.428,z,2.732,.14,.099,26)
    for i in range(12):
        rod(((i-5.5)*.201,-.789,1.087),((i-5.5)*.201,-.793,.938),.075,20)


def bypass():
    board()
    edge(-1.026)
    box(0,1.324,.844,1.653,.352,.112,22)
    for s in (-1,1):
        x=s*1.131
        for dx in (-.233,.233):
            box(x+dx,1.089,1.317,.099,.144,.886,26)
        box(x,1.089,1.661,.616,.155,.146,29)
        box(x,1.089,1.327,.548,.118,.323,18)


def knot():
    board()
    for y in (-1.024,1.024):
        for i in range(5):
            x=(i-2)*.684
            pot(x,y,.827,[(0,.093),(.841,.073)],20,7)
            pot(x,y,1.571,[(0,.103),(.139,.088)],28,7)
            if i<4:
                rod((x,y,1.576),(x+.342,y,1.416),.046,24,6)
                rod((x+.342,y,1.416),(x+.684,y,1.576),.046,24,6)


def pause():
    board()
    edge(-1.029)
    for x in (-1.112,1.112):
        box(x,1.059,1.448,.133,.173,1.169,25)
        rod((x,1.032,.952),(x,.797,1.35),.084,26)
    for z in (1.697,1.953):
        box(0,1.013,z,2.715,.138,.184,29)
    box(0,.991,1.379,2.712,.451,.122,20)


items = {
    shade: ("Sun slat shelter", "shade canopy", None,(-4.5,1.5,0,0)),
    survey: ("Birdwatching blind", "observation screen", None,(-1.5,1.5,0,0)),
    pause: ("Boardwalk perch", "bench seat", None,(1.5,1.5,0,0)),
    bypass: ("Beach spur junction", "branch opening", None,(4.5,1.5,0,0)),
    approach: ("Sand grade ascent", "grade ascent", None,(-4.5,-1.5,0,0)),
    knot: ("Rope rail deck", "rope rail", None,(-1.5,-1.5,0,0)),
    sandtrap: ("Sole brush stop", "sand cleaning", None,(1.5,-1.5,0,0)),
    descent: ("Pile deck descent", "piles slope", None,(4.5,-1.5,0,0)),
}
proxies = {}
for fn in items:
    k=fn.__name__
    if fn in (approach,descent):
        s=1 if fn==approach else -1
        p=[proxy(s*(i-5.5)*.25,.175+.025*i,0,.25,.35+.05*i,1.87) for i in range(12)]
    else:
        p=[proxy(0,.782,0,3,.236,1.895)]
    p.append(proxy(0,.882,1.011,2.879,1.76,.162))
    if fn==bypass:
        p.extend([proxy(x,1.302,-1.073,.607,.824,.168) for x in (-1.129,1.129)])
        p.append(proxy(0,.818,-1.227,1.649,.164,.546))
    else:
        h={shade:3.312,survey:2.855,pause:2.052}.get(fn,1.723)
        p.append(proxy(0,h/2,-1.025,2.891,h,.451 if fn==pause else .164))
    if fn==shade:
        p.append(proxy(0,3.418,0,2.87,.23,2.161))
    proxies[k]=p
route = [(-5.903,-1.5),(5.903,-1.5)]
route_height = 1.823
