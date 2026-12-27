"""Low-poly coastal plants with contrasting petal structures."""
from math import sin, cos, pi
from source.mesh import palette, pot, rod, loft

category = "vegetation"
theme = ["coast","dunes","sand"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("563a36 834d3a b85535 d98b58 d59452 f1ba61 ffe4c2 244653 3d6a77 588f96 86b6b8 b4bfa8".split())
sides = (-1,1)

title = "Salt Tolerant Coastal Flowers"
L, V = len(palette),len(palette)+1
palette.extend(["9b6899","ec9b9b"])


def petal(x,y,z,a,r,h,w,c):
    loft([[(x+(t*r+b*w*f)*cos(a)-u*w*f*sin(a),
            y+(t*r+b*w*f)*sin(a)+u*w*f*cos(a),z+t*h)
           for b,u in [(.56,0),(-.39,1),(-.39,-1)]] for t,f in [(0,.176),(1,1)]],c)


def leaves(n,h,r):
    pot(0,0,0,[(0,.131),(.071,.118)],F,5)
    for i in range(n):
        petal(0,0,.042,i*2.4,r,h+.046*sin(i),.106,S+i%3)


def bindweed():
    # A trailing vine with two flared striped trumpets.
    pot(0,0,0,[(0,.128),(.093,.106)],F,5)
    for s in sides:
        rod((0,0,.062),(.598*s,.153,.1),.045,S)
        for i in range(4):
            petal(.144*s*i,.039*i,.061+.011*i,s*1.403+i*3.27,.263,.136,.172,K if i%2 else I)
        x=.434*s
        rod((x,.111,.081),(x,.111,.331),.035,T)
        pot(x,.111,.221,[(0,.041),(.219,.108),(.333,.281)],V,6)
        pot(x,.111,.541,[(0,.229),(.023,.174)],W,7)
        pot(x,.111,.559,[(0,.067),(.053,.043)],M,5)


def poppy():
    leaves(8,.208,.392)
    rod((0,0,.043),(.183,0,.683),.034,S)
    for j in range(5):
        a=2*pi*j/5
        petal(.172,0,.626,a,.253,.112+.007*j,.138,M)
        petal(.177,0,.629,a+.301,.143,.161+.004*j,.078,O)
    pot(.173,0,.694,[(0,.093),(.107,.061)],D,6)
    rod((0,0,.058),(-.305,0,.418),.036,T)
    rod((-.301,0,.401),(-.487,.011,.926),.058,K,5)
    pot(-.48,.009,.901,[(0,.061),(.061,.059)],O,6)


def holly():
    leaves(7,.287,.41)
    for s in sides:
        x=.287*s
        h=.663+.167*s
        rod((0,0,.058),(x,0,h),.042,T)
        for i in range(6):
            rod((x,0,h-.037),(x+.323*cos(i*pi/3),.323*sin(i*pi/3),h+.095),.072,I,3)
        pot(x,0,h-.046,[(0,.052),(.137,.134),(.308,.052)],L,6)


def lavender():
    leaves(6,.151,.318)
    rod((0,0,.047),(0,0,.726),.041,T)
    for i in range(7):
        a=i*2.4
        x,y=.371*cos(a),.371*sin(a)
        h=.652+.184*(i%3)
        rod((0,0,.211+i*.059),(x,y,h),.028,S,3)
        pot(x,y,h-.055,[(0,.066),(.132,.17)],L,4)
        pot(x+.04,y,h+.019,[(0,.076),(.093,.093)],V,3)


def pea():
    # Paired folds on a rising strand with two tapered pods.
    leaves(5,.148,.286)
    rod((0,0,.071),(-.33,0,.501),.045,S)
    rod((-.331,0,.481),(.182,0,1.047),.041,I)
    for i in range(4):
        x,z=-.304+.133*i,.511+.147*i
        for s in sides:
            petal(x,0,z,1.05*s-.61,.322,.093,.139,K if s<0 else T)
            petal(x,0,z,.368+s*1.117,.224,.213,.144,V if i%2 else L)
    for s in sides:
        rod((-.203,0,.629),(-.399,.391*s,.278),.072,T,5)
    petal(.113,0,.946,1.482,.06,.23,.178,V)


def rocket():
    leaves(5,.214,.273)
    for i in range(4):
        a=i*pi*.5
        x,y=.317*cos(a),.317*sin(a)
        z=.34+.082*i
        rod((0,0,.062),(x,y,z),.033,T,3)
        for j in range(4):
            petal(x,y,z-.024,j*pi*.5,.147,.064,.072,W if i%2 else V)
        pot(x,y,z-.009,[(0,.046),(.062,.034)],M,3)


def squill():
    leaves(9,.304,.271)
    rod((0,0,.047),(0,0,1.267),.041,S)
    for i in range(9):
        a=i*2.4
        z=.551+.076*i
        petal(0,0,z,a,.328-.024*i,.158,.104,L if i%2 else V)
        rod((0,0,z+.016),((.318-.024*i)*cos(a),(.318-.024*i)*sin(a),z+.199),.022,W,3)


def samphire():
    leaves(3,.28,.303)
    rod((0,0,.052),(0,0,.444),.056,S)
    for i in range(3):
        a=i*2.094
        x,y=.387*cos(a),.387*sin(a)
        h=.561+.122*i
        rod((0,0,.38),(x,y,h),.041,I)
        for j in range(4):
            b=j*pi/2
            u,v=x+.173*cos(b),y+.173*sin(b)
            rod((x,y,h-.023),(u,v,h+.183),.024,K,3)
            pot(u,v,h+.157,[(0,.049),(.081,.084)],W if j%2 else M,3)


items = {
    bindweed: ("Dune bindweed","trumpet",None,(-2.79,1.243,0,0)),
    poppy: ("Horned beach poppy","capsule",None,(-.93,1.243,0,0)),
    holly: ("Blue sea holly","spines",None,(.93,1.243,0,0)),
    lavender: ("Sea lavender spray","bracts",None,(2.79,1.243,0,0)),
    pea: ("Beach pea flowers","pod",None,(-2.79,-1.243,0,0)),
    rocket: ("Four petal sea rocket","cross",None,(-.93,-1.243,0,0)),
    squill: ("Coastal squill spike","flowers",None,(.93,-1.243,0,0)),
    samphire: ("Rock samphire umbels","cluster",None,(2.79,-1.243,0,0)),
}
route = [(-3.75,0),(3.75,0)]
