"""Dune vegetation with wind-dispersal structures and creeping nodes."""
from math import sin, cos, pi
from source.mesh import palette, pot, rod, loft

category = "vegetation"
theme = ["coast","dunes","sand"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("563a36 834d3a b85535 d98b58 d59452 f1ba61 ffe4c2 244653 3d6a77 588f96 86b6b8 b4bfa8".split())
sides = (-1,1)

title = "Dune Grasses and Runners"


def turf(r=.161):
    pot(0,0,0,[(0,r),(.092,.802*r)],F,5)


def flag(x,y,z,a,r,h,w,c):
    loft([[(x+(u*r+.02*b*f)*cos(a)-t*w*f*sin(a),
            y+(u*r+.02*b*f)*sin(a)+t*w*f*cos(a),z+u*h)
           for b,t in [(1,0),(-.7,1),(-.7,-1)]]
          for u,f in [(0,.71),(.343,1),(1,.057)]],c)


def oats():
    turf()
    rod((0,0,.057),(.181,.014,.986),.037,S)
    rod((.177,.012,.957),(.592,.017,1.338),.031,O)
    for i in range(6):
        x=.196+i*.076
        y=.072*(-1)**i
        z=.978+.069*i
        rod((x,.011,z),(x+.091,y,z-.076),.031,O,3)
        pot(x+.1,y,z-.32,[(0,.032),(.134,.089),(.272,.033)],C if i%2 else M,4)
    for i in range(5):
        flag(0,0,.066,i*2.4,.329,.501+.122*sin(i),.067,I)


def marram():
    # Basal rolled rushes curve outwards at different heights.
    turf(.262)
    for i in range(10):
        a=2.399*i
        x,y=.189*cos(a),.189*sin(a)
        h=.562+.243*sin(4.23*i)
        rod((.7*x,.7*y,.036),(x,y,h),.057,S if i%2 else T)
        rod((x,y,h-.022),(2.431*x,2.431*y,h+.222),.042,I if i%2 else M)


def panic():
    # An open, almost spherical panicle between the leaves.
    turf()
    rod((0,0,.071),(0,0,.633),.034,S)
    for i in range(12):
        a=i*2.4
        z=.813+.41*sin(i*4.97)
        x,y=.45*cos(a),.45*sin(a)
        rod((0,0,.597),(x,y,z),.019,O,3)
        pot(x,y,z-.042,[(0,.058),(.124,.034)],W,3)
    for i in range(5):
        flag(0,0,.029,i*1.256,.448,.266,.062,I)


def roll():
    # Salt-shorn roll of broad folded leaves hugging low sand.
    pot(0,0,0,[(0,.453),(.104,.392)],M,8)
    for i in range(16):
        a=2*pi*i/16
        x,y=.338*cos(a),.338*sin(a)
        flag(x,y,.092,a+2.12,.419,.254+.148*cos(5*a),.124,[F,I,S,T][i%4])


def spokes():
    # Radiating runners, each ending in a small folded fan.
    turf(.149)
    for i in range(4):
        a=i*pi/2+.457
        x,y=.544*cos(a),.544*sin(a)
        rod((0,0,.05),(x,y,.047),.046,H)
        pot(x,y,0,[(0,.103),(.089,.061)],F,4)
        for j in (-1,0,1):
            flag(x,y,.047,a+j,.206,.216+.091*(j==0),.056,I if j else S)


def hooks():
    turf()
    for i in range(4):
        a=i*pi*.5+.331
        x,y=.442*cos(a),.442*sin(a)
        z=.74+.19*cos(a)
        rod((0,0,.073),(x,y,z),.032,S)
        rod((x,y,z-.019),(x*.641,y*.641,z+.181),.037,T)
        for j in range(3):
            u=1-.139*j
            pot(x*u,y*u,z+.061*j-.031,[(0,.05),(.108,.078)],O if j%2 else M,4)


def dune():
    # Sea couch grass on a low dune, with paired long, tapering ears.
    turf(.326)
    for i in range(7):
        flag(0,0,.044,i*2.4,.468,.48+.14*cos(i),.057,T if i%2 else K)
    for s in sides:
        x=.216*s
        z=.926+.192*s
        rod((0,0,.068),(x,0,z),.032,F)
        rod((x,0,z-.022),(x+.297,0,z+.331),.06,O,4)
        for j in range(5):
            t=.18*j
            rod((x+.297*t,0,z+.33*t),(x+.297*t+.148,.091*(-1)**j,z+.33*t+.19),.041,M,3)


def sprawl():
    # Paired leaf fans on a ground-hugging stolon cross a sand seam.
    pts=[(-.711,-.138),(-.211,.192),(.247,-.113),(.665,.226)]
    for i,(x,y) in enumerate(pts):
        pot(x,y,0,[(0,.094),(.133,.062)],T,4)
        if i:
            a,b=pts[i-1]
            rod((a,b,.074),(x,y,.074),.043,O)
        for s in sides:
            flag(x,y,.088,s*1.421,.29,.251+.086*sin(i),.074,K if s>0 else S)
        pot(x,y,.111,[(0,.043),(.189+.057*cos(i),.079)],C if i%2 else M,5)


items = {
    oats: ("Sea oat spray","pendant",None,(-2.79,1.243,0,0)),
    marram: ("Marram clump","rolled leaves",None,(-.93,1.243,0,0)),
    panic: ("Dune panic grass","panicle",None,(.93,1.243,0,0)),
    roll: ("Sand curl grass","twisted leaves",None,(2.79,1.243,0,0)),
    spokes: ("Radial beach runner","shoots",None,(-2.79,-1.243,0,0)),
    hooks: ("Hooked sand grain","hooked seed",None,(-.93,-1.243,0,0)),
    dune: ("Sea couch grass","awns",None,(.93,-1.243,0,0)),
    sprawl: ("Zigzag runner mat","stolons",None,(2.79,-1.243,0,0)),
}
route = [(-3.75,0),(3.75,0)]
