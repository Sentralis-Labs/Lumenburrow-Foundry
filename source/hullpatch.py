"""Hull Maintenance Pontoons. Original Classic scenery."""
from source.collision import box as proxy
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "vehicle"
theme = ["harbor","shipyard","marine"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("152537 51473f 876a54 b39471 c6bea6 fbeccc 21384c 325570 f59a30 505d66 9da9aa e35e29".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def deck(n):
    box(0,0,.597,3.965,2.921,.214,S)
    box(0,0,.748,4,1.4,.104,T)
    for s in sides:
        box(0,1.062*s,.74,3.854,.745,.113,H)
        box(0,1.419*s,.693,3.941,.135,.131,C)
        for x in sides:
            box(1.717*x,s*1.417,.701,.253,.161,.139,W)
    for i in range(n):
        y=(i-(n-1)*.5)*2.574/n
        w=1.059/n
        loft([[(x*a,y+b*d,z) for x,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for a,d,z in [(1.499,w*.738,0),(1.899,w,.307),(1.899,w,.511)]],D)

title = "Hull Maintenance Pontoons"

def pad():
    deck(3)
    for i in range(-2,3):
        x=i*.671
        box(x,1.071,1.254,.164,.367,.926,B)
        box(x,1.297,1.367,.559,.256,1.067,D)
        for z in (1.006,1.672):
            box(x,1.301,z,.574,.293,.084,I)
    box(0,.938,1.376,3.469,.152,.129,C)


def reach():
    deck(2)
    for s in sides:
        x=s*1.011
        box(x,1.103,1.284,.177,.521,1.006,I)
        rod((x,1.299,1.693),(x,.872,1.693),.223,C,10)
        stud(x,.885,1.692,.105)
        rod((x,1.039,1.698),(s*.284,1.031,2.52),.118,B)
        rod((s*.29,1.033,2.511),(s*1.079,1.023,2.914),.083,F)
        rod((s*1.063,.869,2.914),(s*1.063,1.398,2.914),.113,W,8)



def marks():
    deck(1)
    box(0,1.105,.912,1.262,.632,.244,S)
    box(0,1.105,1.936,.195,.207,2.191,C)
    for i in range(12):
        box(0,.982,1.168+i*.152,.176 if i%4 else .283,.056,.042,W)
    box(0,1.092,2.242,.381,.359,.129,F)
    box(0,1.074,2.211,2.156,.124,.071,G)
    for x in sides:
        box(x*1.042,1.087,2.213,.102,.554,.141,I)
        rod((.427*x,1.112,1.031),(0,1.102,1.702),.055,B)


def seat():
    deck(2)
    pot(0,1.089,.788,[(0,.358),(.142,.303)],I,10)
    pot(0,1.089,.897,[(0,.191),(.697,.154)],C,8)
    pot(0,1.089,1.571,[(0,.098),(.457,.091)],B,8)
    box(0,1.091,2.067,.813,.617,.149,D)
    for s in sides:
        box(.333*s,.841,2.298,.074,.081,.524,F)
        rod((.326*s,.851,2.406),(.327*s,1.343,2.409),.047,I)
        rod((.327*s,1.343,2.409),(.328*s,1.347,2.099),.042,I)
    box(0,.847,2.507,.781,.126,.211,G)
    rod((0,1.109,1.423),(.41,1.073,1.16),.05,I)
    box(.446,1.091,1.131,.173,.34,.081,W)


def steps():
    deck(1)
    for s in sides:
        box(.427*s,1.177,1.987,.121,.162,2.399,F)
        rod((.427*s,.811,.792),(.427*s,1.162,1.762),.063,B)
        bend([(.427*s,1.194,3.136),(.427*s,1.189,3.434),(.427*s,1.363,3.441),
              (.427*s,1.367,3.113)],.057,C)
    for i in range(8):
        box(0,1.109,1.033+i*.271,.829,.16,.084,B if i%2 else W)


def stage():
    deck(3)
    for s in sides:
        x=s*1.217
        box(x,1.165,1.94,.142,.208,2.316,F)
        box(x,1.104,3.091,.292,.639,.171,C)
        for y in (.853,1.341):
            rod((x,y,3.037),(x,y,1.621),.039,I)
        rod((x,1.151,.962),(s*1.641,1.142,.78),.093,B)
    box(0,1.1,1.651,2.797,.627,.124,T)
    box(0,.845,1.843,2.431,.068,.263,C)
    box(0,.836,2.411,2.48,.072,.084,B)


def lamps():
    deck(2)
    box(0,1.091,1.11,1.191,.67,.636,S)
    for i in (-1,0,1):
        box(i*.292,.751,1.126,.187,.055,.188,G if i else C)
    box(0,1.066,2.167,.161,.163,1.57,B)
    box(0,1.101,2.906,2.672,.189,.117,F)
    for x in (-1.11,-.37,.37,1.11):
        box(x,1.086,2.629,.078,.131,.488,I)
        box(x,1.1,2.475,.586,.285,.391,D)
        box(x,1.262,2.478,.513,.053,.302,W)
        for z in (2.434,2.563):
            box(x,.952,z,.361,.043,.044,B)


def rollers():
    deck(1)
    for i in range(-3,4):
        x=.528*i
        pot(x,1.19,.786,[(0,.084),(1.028,.079)],B,8)
        pot(x,1.19,.926,[(0,.215),(.131,.249),(.62,.249),(.74,.215)],D,10)
        pot(x,1.19,1.684,[(0,.128),(.107,.127)],G,8)
    box(0,1.19,1.794,3.436,.157,.118,C)


items = {
    pad: ("Padded hull contact float","fender",None,(-6,4.58,0,0)),
    reach: ("Articulated survey float","gauge",None,(-2,4.58,0,0)),
    marks: ("Waterline marking float","survey",None,(2,4.58,0,0)),
    seat: ("Raised work seat float","chair",None,(6,4.58,0,0)),
    steps: ("Hook ladder float","climb",None,(-6,-4.58,0,0)),
    stage: ("Hanging repair stage","access",None,(-2,-4.58,0,0)),
    lamps: ("Hull lighting float","lamps",None,(2,-4.58,0,0)),
    rollers: ("Guide roller pontoon","approach",None,(6,-4.58,0,0)),
}
proxies = {fn.__name__:[proxy(0,.4,0,4,.8,1.4)] for fn in items}
for fn,w,h in [(pad,3.421,1.098),(reach,2.512,2.163),(marks,2.198,2.222),(seat,.857,1.809),
               (steps,.966,2.588),(stage,2.82,2.356),(lamps,2.711,2.163),(rollers,3.511,1.051)]:
    proxies[fn.__name__].append(proxy(0,.8+h/2,-1.106,w,h,.749))
route = [(-7.66,0),(7.66,0)]
route_height = 1.73
