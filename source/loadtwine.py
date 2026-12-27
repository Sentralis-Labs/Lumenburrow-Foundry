"""Sea freight packaging. Protect awkward cargo without overhead rigging."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["dock","shipping","warehouse"]
D, O, H, T, S, F, B, W, G, K, I, C = range(len(palette),len(palette)+12)
palette.extend("30242a 684035 96572f bd7836 164749 327474 b78b4d e3cca4 e6b95c 94835d 464458 b74932".split())
sides = (-1,1)

title = "Dockside Cargo Protection and Lashing"


def sleeve():
    # Slatted shipping sleeve surrounding a ceramic oil jar.
    pot(0,0,0,[(0,.462),(.126,.462)],D,10)
    pot(0,0,.092,[(0,.146),(.37,.319),(.789,.348),(1.013,.179)],C,10)
    pot(0,0,1.077,[(0,.135),(.181,.131),(.224,.188)],T,8)
    pot(0,0,1.287,[(0,.123),(.084,.122)],O,8)
    for i in range(10):
        x,y = .379*cos(i*pi/5),.379*sin(i*pi/5)
        rod((x,y,.081),(x,y,.976),.049,T if i%2 else H)
        rod((x,y,.921),(.41*x,.41*y,1.214),.026,W,5)
    for z in (.24,.843):
        pot(0,0,z,[(0,.432),(.077,.432)],S,10)


def chocks():
    # Four diagonal chocks on low skids cradle a cask on its side.
    for s in sides:
        box(s*.518,0,.082,.204,1.46,.164,D)
        for t in sides:
            rod((s*.518,t*.654,.108),(s*.518,t*.249,.377),.119,H,4)
            box(s*.518,t*.663,.21,.219,.142,.17,T)
    box(0,0,.171,1.664,.376,.088,O)
    rod((-.801,0,.674),(.801,0,.674),.471,T,12)
    for x in (-.741,-.401,.401,.741):
        rod((x-.046,0,.674),(x+.046,0,.674),.502,I,12)
    rod((.802,0,.673),(.839,0,.673),.361,H,10)
    for s in sides:
        for t in sides:
            rod((s*.511,t*.651,.238),(s*.511,t*.391,1.029),.036,W)
            rod((s*.511,t*.393,1.017),(s*.511,0,1.182),.036,W)


def covers():
    # A peaked weather cloth secured over a pallet of cargo.
    for s in sides:
        box(s*.755,0,.083,.194,1.438,.166,O)
    box(0,0,.205,2.113,1.458,.131,T)
    box(0,0,.705,1.864,1.192,.931,H)
    for i in range(6):
        x=(i-2.5)*.339
        c=F if i%2 else S
        loft([[(x+dx,y,z) for dx,y in [(-.17,-d),(.17,-d),(.17,d),(-.17,d)]]
              for z,d in [(.501,.721),(1.184,.717),(1.519,.031)]],c)
    for x in (-.859,0,.859):
        for s in sides:
            rod((x,s*.699,.193),(x,s*.744,1.189),.034,W)
            rod((x,s*.741,1.181),(x,0,1.545),.034,W)
            rod((x,s*.69,.488),(x,s*.783,.488),.065,G,8)


def guard():
    # L-section corner protectors nested in a divided bin.
    box(0,0,.108,1.586,.751,.216,D)
    for s in sides:
        box(0,s*.324,.369,1.611,.089,.338,H)
        box(.751*s,0,.331,.109,.614,.321,O)
    for i in range(4):
        x = (i-1.5)*.341
        for j in range(3):
            h = .589+i*.189+j*.061
            y = .203-j*.137
            box(x,y,.204+h/2,.269,.056,h,T if j%2 else B)
            box(x-.112,y-.052,.202+h/2,.057,.133,h,G if j%2 else H)
        box(x,-.368,.365,.251,.032,.181,F)
        for k in range(i+1):
            box(x-.071+.045*k,-.385,.372,.021,.016,.092,W)


def wrap():
    # A partially unrolled waxed lining sheet under the shear bar.
    for s in sides:
        box(.786*s,0,.429,.128,1.236,.858,H)
        box(.786*s,.373,1.061,.123,.153,.737,O)
    box(0,0,.859,1.808,1.417,.117,T)
    rod((-.948,.369,1.233),(.954,.369,1.233),.071,G)
    rod((-.712,.369,1.233),(.712,.369,1.233),.307,W,12)
    box(0,-.207,.936,1.393,1.103,.046,W)
    box(0,-.737,.792,1.394,.049,.321,W)
    box(0,-.447,.977,1.675,.109,.064,I)
    rod((.781,-.45,.979),(1.116,-.454,1.419),.056,S)
    rod((1.032,-.454,1.318),(1.223,-.454,1.561),.081,H)


def cross():
    # Thrown diagonal lashings on pegs against a split oak board.
    for s in sides:
        box(.798*s,0,.074,.241,.974,.148,O)
        box(.798*s,.163,.941,.137,.147,1.721,H)
        rod((.799*s,-.407,.118),(.799*s,.143,.709),.055,T)
    for i in range(5):
        box(0,.071,.577+.254*i,1.843,.112,.236,S if i%2 else F)
    for s in sides:
        for z in (.616,1.557):
            rod((s*.726,.08,z),(s*.726,-.25,z),.071,G)
        for t in sides:
            y=-.121+.025*t
            rod((s*.739,y,.543),(s*.739,y,1.621),.028,W,6)
            rod((s*.739,y,.543),(-s*.739,y,1.621),.036,W,6)
    for i in range(-2,3):
        box(i*.076,-.131,1.084,.057,.194,.317,T if i%2 else G)
    box(0,.115,1.819,2.012,.273,.159,O)


def lash():
    # An octagonal case and tension lever on a low knotting bench.
    for s in sides:
        box(.621*s,0,.416,.161,.884,.832,H)
        box(.621*s,0,.091,.214,1.04,.182,O)
    box(0,0,.773,1.83,1.069,.143,T)
    pot(-.144,0,.824,[(0,.464),(.517,.464)],O,8)
    pot(-.144,0,1.314,[(0,.491),(.127,.491)],F,8)
    for s in sides:
        box(-.144+.174*s,0,1.128,.065,.959,.674,W)
        box(-.144,.174*s,1.139,.961,.071,.674,K)
    pot(.669,0,.823,[(0,.159),(.166,.151),(.202,.071),(.466,.071)],D,8)
    rod((.207,0,1.391),(.671,0,1.147),.037,W)
    rod((.668,.014,1.213),(.879,-.509,1.54),.052,G)
    rod((.809,-.361,1.446),(.943,-.652,1.64),.071,O)


def straw():
    # A sloping straw hopper over the packing trough.
    box(0,0,.093,1.153,1.21,.186,D)
    for s in sides:
        box(.551*s,.302,.859,.132,.143,1.512,H)
        box(.507*s,-.178,.313,.117,.767,.327,T)
        rod((.546*s,-.48,.139),(.552*s,.327,1.044),.067,O)
    box(0,-.518,.302,1.134,.111,.306,S)
    box(0,-.174,.318,.944,.594,.321,K)
    loft([[(x*w,.149+y*d,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for z,w,d in [(.737,.226,.186),(1.638,.761,.518)]],T)
    box(0,.14,1.681,1.589,1.146,.137,O)
    for i in range(9):
        x=(i-4)*.153
        h=2.104+.12*sin(4*i)
        rod((x,.182,1.724),(x*1.13,-.042,h),.112,G if i%2 else W)
        rod((x*.288,-.006,.795),(x*.461,-.221,.403),.044,W if i%2 else G)
    box(0,-.377,1.501,.738,.086,.179,F)


items = {
    sleeve: ("Amphora shipping sleeve","pottery cage",(.846,1.193,.846),(-4.5,1.967,0,0)),
    chocks: ("Chocked cask skid","barrel strap",(1.653,1.142,1.331),(-1.5,1.967,0,0)),
    covers: ("Peaked weather cover","pallet cloth",(2.1,1.322,1.467),(1.5,1.967,0,0)),
    guard: ("Corner guard bin","edge protection",(1.613,1.323,.712),(4.5,1.967,0,0)),
    wrap: ("Waxed liner bench","shear paper",(1.82,1.374,1.417),(-4.5,-1.967,0,0)),
    cross: ("Cross lashing board","webbing pegs",(1.899,1.878,.464),(-1.5,-1.967,0,0)),
    lash: ("Case tension bench","knotting lever",(1.807,1.462,1.065),(1.5,-1.967,0,0)),
    straw: ("Packing straw hopper","padding",(1.34,1.872,1.182),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
