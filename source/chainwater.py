"""Linked water drive and delivery line for a two-metre underground works grid."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

title = "Waterworks Chain Lift Equipment"
category = "structure"
theme = ["underground", "waterworks", "mining"]
D, S, M, O, B, J, F, A, W, R = range(len(palette),len(palette)+10)
palette.extend("232837 494862 828490 98502d df8a3d ffc962 1b525b 207d8b 65d5cf b4382b".split())
sides = (-1,1)


def coupling(side, height, radius, color):
    rod((side*.866,0,height),(side,0,height),radius,color,12)
    rod((side*.824,0,height),(side*.891,0,height),radius*1.34,D,12)


def drive():
    # Broad plank paddles on two spiders, with an axial drive coupling.
    for s in sides:
        x = .672*s
        box(x,0,.112,.259,1.612,.224,S)
        for t in sides:
            rod((x,t*.653,.181),(x,0,.921),.093,O)
        box(x,0,.893,.243,.307,.278,D)
        rod((x-.137,0,.92),(x+.137,0,.92),.12,B,8)
    rod((-.881,0,.92),(.908,0,.92),.081,M,8)
    coupling(1,.92,.133,J)
    for i in range(10):
        a = tau*i/10
        for s in sides:
            x = s*.397
            rod((x,0,.92),(x,.643*cos(a),.92+.643*sin(a)),.044,D)
        # Each paddle is a flat trapezoid across the stream.
        loft([[(x,r*cos(a)-u*sin(a),.92+r*sin(a)+u*cos(a))
               for r,u in [(.507,-.051),(.797,-.051),(.797,.051),(.507,.051)]]
              for x in (-.518,.518)],O if i%2 else B)


def transmission():
    box(0,0,.117,1.71,1.077,.234,S)
    for s in sides:
        box(0,s*.438,1.568,.304,.136,2.724,F)
        box(0,s*.438,.491,.404,.211,.529,D)
        rod((s*.738,.389,.201),(0,.389,1.263),.073,M)
        rod((s*.738,-.389,.201),(0,-.389,1.263),.073,M)
    for z, side, r in [(.92,-1,.339),(2.82,1,.248)]:
        box(0,0,z,.269,.967,.207,O)
        rod((side*.895,0,z),(-side*.333,0,z),.079,M,10)
        coupling(side,z,.133,J)
        rod((-.242,0,z),(.24,0,z),r,B,12)
        rod((.227,0,z),(.249,0,z),r*.66,D,12)
        rod((.244,0,z),(.293,0,z),r*.37,J,8)
    for s in sides:
        rod((0,s*.315,.92),(0,s*.229,2.82),.058,D,6)
        for i in range(7):
            box(0,s*(.311-i*.012),1.084+i*.263,.157,.104,.089,B)
    box(0,0,3.093,.759,1.188,.107,F)


def elevator():
    # Continuous pinned chains carry cups up the outside of the guide tower.
    box(0,0,.094,1.61,1.587,.188,S)
    for s in sides:
        box(s*.541,0,1.618,.139,.171,2.981,F)
        for t in sides:
            rod((s*.54,t*.591,.164),(s*.54,0,1.259),.062,M)
        box(s*.54,0,2.837,.192,.31,.304,B)
        box(s*.281,0,2.823,.062,.769,.056,M)
        box(s*.281,0,.568,.062,.769,.056,M)
        for t in sides:
            y = t*.357
            box(s*.281,y,1.693,.052,.056,2.301,D)
            for i in range(6):
                z = .713+i*.389
                box(s*.281,y,z,.093,.096,.144,B)
    for z in (.568,2.82):
        rod((-.704,0,z),(.711,0,z),.087,M,10)
        rod((-.276,0,z),(.276,0,z),.352,O,12)
        rod((.261,0,z),(.312,0,z),.286,D,12)
    coupling(-1,2.82,.133,J)
    rod((-.881,0,2.82),(-.649,0,2.82),.071,M,8)
    for i in range(6):
        z = .652+i*.389
        box(0,-.386,z,.604,.213,.139,F)
        box(0,-.411,z+.069,.568,.147,.022,W)
        box(0,.389,z,.604,.217,.133,A)
    box(.569,0,2.432,.524,.546,.241,A)
    box(.565,0,2.552,.429,.425,.028,W)
    rod((.662,0,2.45),(.891,0,2.45),.114,F,8)
    coupling(1,2.45,.163,B)


def downcomer():
    box(.129,0,.114,1.154,.958,.228,S)
    pot(.138,0,.183,[(0,.34),(.178,.34),(.282,.242)],D,10)
    pot(.138,0,.365,[(0,.178),(2.222,.178)],A,12)
    for z in (.653,1.438,2.488):
        pot(.138,0,z,[(0,.242),(.113,.242)],B,12)
        box(.138,.292,z+.028,.53,.256,.143,D)
    for s in sides:
        box(.138+s*.197,.36,1.404,.113,.136,2.478,M)
    box(.138,.359,2.642,.726,.188,.124,F)
    rod((-.895,0,2.45),(.145,0,2.45),.139,F,10)
    for x in (-.66,-.419):
        rod((x-.048,0,2.45),(x+.048,0,2.45),.179,B,10)
    rod((.138,0,.72),(.883,0,.72),.141,F,10)
    coupling(-1,2.45,.163,B)
    coupling(1,.72,.163,B)
    # Exposed return bend for the low drain.
    for z in (.359,1.03):
        rod((.138,-.043,z),(.138,-.388,z),.064,M,8)
    rod((.138,-.363,.333),(.138,-.363,1.061),.059,O,8)


def lowline():
    rod((-.889,0,.72),(.889,0,.72),.126,F,10)
    for s in sides:
        coupling(s,.72,.163,B)


def cushion():
    # Broad air dome on flanged feet.
    lowline()
    pot(0,0,0,[(0,.463),(.153,.463),(.251,.313)],S,12)
    pot(0,0,.177,[(0,.199),(.459,.199)],B,10)
    pot(0,0,.536,[(0,.288),(.269,.473),(.744,.473),(.968,.349),(1.057,.13)],F,12)
    for z in (.876,1.193):
        pot(0,0,z,[(0,.514),(.103,.514)],B,12)
    for i in range(8):
        a = i*tau/8
        box(.476*cos(a),.476*sin(a),1.087,.063,.069,.273,D)
    pot(0,0,1.571,[(0,.168),(.089,.168)],J,10)
    pot(0,0,1.649,[(0,.072),(.156,.072)],D,8)


def loop():
    # Offset expansion saddle with paired shoes.
    for s in sides:
        box(.503*s,0,.097,.533,.821,.194,S)
        box(.503*s,0,.369,.188,.262,.482,M)
        box(.503*s,0,.556,.364,.434,.133,D)
        coupling(s,.72,.163,B)
        rod((s*.885,0,.72),(s*.461,0,.72),.139,F,10)
        pot(s*.501,0,.608,[(0,.178),(.239,.178)],B,8)
        pot(s*.501,0,.803,[(0,.12),(.746,.12)],O,10)
        for z in (1.002,1.333):
            pot(s*.501,0,z,[(0,.169),(.084,.169)],B,10)
        rod((s*.501,0,1.452),(s*.272,0,1.717),.129,O,8)
        rod((s*.52,0,1.487),(s*.459,0,1.559),.157,J,8)
    rod((-.339,0,1.672),(.339,0,1.672),.123,O,8)
    for i in range(5):
        x = .09*(i-2)
        rod((x-.021,0,1.672),(x+.021,0,1.672),.157,D,10)


def branches():
    # Capped delivery sockets for flexible branch hoses.
    lowline()
    box(0,.044,.104,1.697,.929,.208,S)
    for s in sides:
        box(s*.62,0,.411,.211,.267,.455,D)
        box(s*.62,0,.602,.251,.333,.147,O)
    for i in range(3):
        x = .411*(i-1)
        pot(x,0,.692,[(0,.134),(.291+.164*(i%2),.134)],A,8)
        z = .968+.164*(i%2)
        rod((x,.072,z),(x,-.474,z),.112,F,10)
        rod((x,-.457,z),(x,-.52,z),.165,B,10)
        rod((x,-.502,z),(x,-.559,z),.116,D,10)
        box(x,-.572,z,.156,.065,.048,R if i==1 else J)
        pot(x,0,.838,[(0,.148),(.074,.148)],O,8)


def curtain():
    # Outlet comb and descending water ribbons terminate the delivery row.
    box(0,0,.087,1.861,1.179,.174,S)
    box(0,-.162,.181,1.623,.674,.044,W)
    box(0,-.479,.228,1.809,.121,.154,D)
    for s in sides:
        box(.795*s,-.146,.214,.106,.67,.172,D)
        box(.63*s,.242,.519,.106,.122,.714,O)
        rod((.63*s,.247,.29),(.63*s,-.073,.705),.061,M)
    coupling(-1,.72,.163,B)
    rod((-.889,0,.72),(.756,0,.72),.137,F,10)
    rod((.701,0,.72),(.812,0,.72),.166,D,10)
    for i in range(6):
        x = (i-2.5)*.239
        rod((x,0,.714),(x,-.288,.714),.068,B,8)
        box(x,-.269,.469,.078,.056,.554,W if i%2 else A)
        rod((x,-.27,.186),(x,-.27,.224),.104,W,8)


items = {
    drive: ("Undershot paddle drum","rotor current",(1.571,1.568,1.493),(-3,1.719,0,0)),
    transmission: ("Raised drive transmission","belt bearings",(1.426,3.104,.996),(-1,1.719,0,0)),
    elevator: ("Scoop chain elevator","pinned lift",(1.453,3.109,1.211),(1,1.719,0,0)),
    downcomer: ("Flanged delivery downcomer","drop pipe",(1.186,2.618,.851),(3,1.719,0,0)),
    cushion: ("Air cushion dome","pulse chamber",(1.029,1.618,1.019),(-3,-1.682,0,0)),
    loop: ("Pipe expansion saddle","expansion joint",(1.373,1.763,.623),(-1,-1.682,0,0)),
    branches: ("Triple hose branch","distribution fittings",(1.631,1.131,.832),(1,-1.682,0,0)),
    curtain: ("Outlet water curtain","spray discharge",(1.819,.819,1.097),(3,-1.682,0,0)),
}

# Left/right socket center elevations. A blank end has no connector.
ends = {
    drive:(None,.92), transmission:(.92,2.82), elevator:(2.82,2.45), downcomer:(2.45,.72),
    cushion:(.72,.72), loop:(.72,.72), branches:(.72,.72), curtain:(.72,None),
}
proxies = {
    fn.__name__: [proxy(0, dims[1]/2, 0, *dims)] + [
        proxy(s*(dims[0]+2)/4, height, 0, 1-dims[0]/2, .251, .251)
        for s,height in zip(sides,ends[fn]) if height is not None]
    for fn, (_, _, dims, _) in items.items()
}
route = [(-4.736,0),(4.736,0)]
