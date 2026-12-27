from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy
from math import sin, cos, tau

palette.extend("2e2929 583728 7b5235 97643d c48f56 e6bb83 e0d6b5 f8f3d8 5c2928 8a3e34 b65849 364045 64615a 889360 687448 556041".split())
theme=["pasture","livestock","transport","rural"]
category="structure"


def ground():
    box(0,0,.054,3,3,.108,30)


def post(x,y,h=1.65):
    box(x,y,h/2,.143,.154,h,18)
    box(x,y,h-.164,.166,.166,.118,25)
    box(x,y,h,.173,.172,.116,22)


def line(x,y,u,v,n=3):
    for z in (.419,.879,1.321)[:n]:
        rod((x,y,z),(u,v,z),.098,19 if z<1 else 22)

title="Roadside Rest Paddocks"


def rail():
    ground()
    for x in (-1.344,1.344):
        post(x,1.25)
    line(-1.336,1.251,1.336,1.251,2)


def hitch():
    rail()
    box(0,1.224,1.507,2.931,.218,.163,22)
    for i in range(4):
        x=(i-1.5)*.641
        rod((x,1.219,1.434),(x,.878,1.181),.072,27,6)
        box(x,.881,1.211,.153,.079,.216,25)


def holt():
    rail()
    for x in (-1.138,1.138):
        rod((x,1.231,.121),(x,.971,2.47),.137,18)
        rod((x,1.044,2.397),(x,.159,2.505),.088,19)
    box(0,.613,2.571,2.883,1.646,.19,25)
    for i in range(8):
        box((i-3.5)*.348,.614,2.676,.296,1.639,.058,22)


def rub():
    rail()
    for x in (-.884,.884):
        post(x,.986,1.977)
        pot(x,.984,.495,[(0,.181),(1.219,.189)],21,8)
        for i in range(7):
            pot(x,.984,.511+i*.18,[(0,.204),(.084,.204)],27,9)
    box(0,.981,1.928,2.09,.178,.121,25)


def pad():
    rail()
    for i in range(4):
        box(0,1.218,.321+i*.272,2.728,.104,.225,19)
    for i in range(9):
        x=(i-4)*.29
        rod((x,.783,.168),(x,1.19,.523),.132,20+i%3,5)
    box(0,.782,.187,2.935,.099,.156,18)


def entry():
    ground()
    for s in (-1,1):
        post(s*.811,1.193,1.983)
        post(s*1.371,1.193,1.327)
        line(s*.811,1.193,s*1.366,1.193,2)
        box(s*1.079,1.168,.796,.428,.198,.481,25)
        box(s*.818,1.191,1.836,.267,.248,.216,22)


def salt():
    rail()
    for x in (-.634,.634):
        pot(x,1.112,.078,[(0,.212),(.646,.152)],18,6)
        pot(x,1.112,.682,[(0,.309),(.119,.317)],27,8)
        box(x,1.113,.924,.407,.346,.299,22)
        rod((x,.899,.924),(x,.977,.924),.059,28,8)


def brush():
    rail()
    for i in range(7):
        x=(i-3)*.378
        pot(x,1.05,.089,[(0,.155),(.413,.11)],19,5)
        for j in (-1,0,1):
            rod((x,1.034,.317),(x+j*.111,.982,1.113+i%3*.173),.072,18)
        pot(x,1.052,.633,[(0,.307),(.36,.231),(.962+.137*(i%3),.107)],29+i%3,5)


def roll():
    rail()
    for x in (-1.181,1.181):
        box(x,1.059,.921,.137,.144,1.681,19)
        rod((x,.737,.129),(x,1.051,.588),.081,18)
    rod((-1.245,1.053,1.547),(1.247,1.053,1.547),.114,27,8)
    for i in range(6):
        x=(i-2.5)*.352
        rod((x-.146,1.053,1.547),(x+.146,1.053,1.547),.221,25+i%2,8)
        box(x,.943,.996,.312,.128,.868,22 if i%2 else 19)


items={
    holt:("Cantilever shade rail","shade",None,(-4.5,1.5,0,0)),
    rub:("Twin rubbing posts","grooming",None,(-1.5,1.5,0,0)),
    entry:("Whitecap pen opening","gate",None,(1.5,1.5,0,0)),
    brush:("Planted browse rail","hedge",None,(4.5,1.5,0,0)),
    pad:("Straw bed edge","bedding",None,(-4.5,-1.5,0,0)),
    hitch:("Tie horn fence","rest",None,(-1.5,-1.5,0,0)),
    salt:("Mineral block posts","lick",None,(1.5,-1.5,0,0)),
    roll:("Loose fly screen","curtain",None,(4.5,-1.5,0,0)),
}
proxies={}
for fn in items:
    p=proxies[fn.__name__]=[proxy(0,.054,0,3,.108,3)]
    if fn==entry:
        p.extend([proxy(x,.954,-1.188,.743,1.908,.228) for x in (-1.06,1.06)])
    else:
        p.append(proxy(0,.871,-1.038,2.877,1.742,.717))
    if fn==holt:
        p.append(proxy(0,2.561,-.613,2.863,.188,1.609))
route=[(-5.934,1.5),(5.934,1.5)]
route_height=1.053
