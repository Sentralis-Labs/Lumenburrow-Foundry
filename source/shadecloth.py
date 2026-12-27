from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["residential","courtyard","town"]
category = "structure"


title = "Seasonal Courtyard Sun Shades"


from source.mesh import loft


def cloth(x,y,w,d,z,h,c):
    loft([[(x+i*w/2,y+j*d/2,a+offset) for i,j,a in
          ((-1,-1,z),(1,-1,z),(1,1,h),(-1,1,h))] for offset in (0,.067)],c)


def post(x,y,h):
    box(x,y,.139,.282,.279,.278,30)
    box(x,y,h/2,.114,.116,h,18)
    box(x,y,h-.152,.182,.183,.108,24)


def frame(h=2.464):
    for x in (-1.169,1.169):
        for y in (-.872,.872):
            post(x,y,h)
        box(x,0,h-.067,.131,2.122,.146,17)


def gable():
    frame()
    for s in (-1,1):
        rod((s*1.166,0,2.391),(s*1.166,0,2.844),.071,18)
    rod((-1.391,0,2.809),(1.391,0,2.809),.081,17)
    for i in range(7):
        x=(i-3)*.389
        cloth(x,-.536,.389,1.072,2.393,2.831,21 if i%2 else 24)
        cloth(x,.536,.389,1.072,2.831,2.393,21 if i%2 else 24)
        box(x,-1.059,2.328,.38,.047,.198,21 if i%2 else 24)


def wave():
    frame(2.672)
    for i in range(6):
        a=2.591-.279*(i%2)
        b=2.591-.279*((i+1)%2)
        cloth(0,(i-2.5)*.332,2.572,.332,a,b,20 if i%2 else 21)
        rod((-1.267,(i-3)*.332,a),(1.267,(i-3)*.332,a),.063,24)


def roll():
    for x in (-1.211,1.211):
        post(x,.927,2.781)
        rod((x,.93,2.714),(x,-.872,2.292),.062,17)
        rod((x,.937,1.364),(x,-.841,2.273),.061,18)
    rod((-1.378,.913,2.692),(1.378,.913,2.692),.136,24,10)
    cloth(0,0,2.515,1.808,2.292,2.719,25)
    box(0,-.914,2.288,2.74,.143,.118,17)


def louver():
    frame()
    for i in range(9):
        y=(i-4)*.223
        cloth(0,y,2.57,.184,2.357,2.546,18+i%2)
    for x in (-1.273,1.273):
        box(x,0,2.433,.061,2.069,.114,24)


def sail():
    for x,y,h in ((-1.187,-.871,2.383),(1.187,-.871,2.383),(0,1.06,2.95)):
        post(x,y,h)
    loft([[(-1.194,-.882,2.326+d),(1.194,-.882,2.326+d),(0,1.076,2.823+d)]
          for d in (0,.06)],20)
    for x in (-1.191,1.191):
        rod((x,-.881,2.331),(0,1.061,2.833),.047,24)


def screen():
    for x in (-.916,.916):
        post(x,0,2.104)
        box(x,0,.094,.173,.767,.188,17)
    for z in (.356,1.974):
        box(0,0,z,2.123,.143,.136,18)
    for i in range(11):
        x=.167*(i-5)
        box(x,0,1.16,.141,.077,1.567,25 if i%3 else 21)


def cradle():
    for x in (-.821,.821):
        box(x,0,.143,.184,.986,.286,17)
        for y in (-.389,.389):
            box(x,y,.541,.144,.116,.971,18)
    for i in range(3):
        z=.397+i*.291
        rod((-1.16,0,z),(1.16,0,z),.32 if i==0 else .168,24+i,10)
        if i:
            for x in (-.821,.821):
                box(x,0,z,.091,.84,.088,20)


def parasol():
    pot(0,0,0,[(0,.389),(.19,.389),(.273,.174)],30,10)
    pot(0,0,.243,[(0,.064),(2.528,.064)],18,8)
    pot(0,0,2.14,[(0,1.228),(.12,1.228),(.549,.201),(.563,.084)],24,10)
    pot(0,0,2.239,[(0,1.24),(.057,1.161)],21,10)
    pot(0,0,2.678,[(0,.129),(.18,.036)],29,8)


def posts(h):
    return [proxy(s*1.169,1.078,-t*.872,.16,2.156,.16) for s in (-1,1) for t in (-1,1)]+[proxy(0,(2.156+h)/2,0,2.67,h-2.156,2.097)]


proxies={name:posts(h) for name,h in (("wave",2.692),("gable",2.895),("louver",2.61))}
proxies["roll"]=[proxy(s*1.211,1.124,-.927,.145,2.248,.145) for s in (-1,1)]+[proxy(0,2.55,0,2.71,.571,1.92)]
proxies["sail"]=[proxy(x,1.101,-y,.157,2.202,.157) for x,y in ((-1.187,-.871),(1.187,-.871),(0,1.06))]+[proxy(0,2.566,0,2.281,.608,1.867)]
proxies["parasol"]=[proxy(0,1.071,0,.137,2.142,.137),proxy(0,2.41,0,2.27,.525,2.27)]


items = {
    gable: ("Striped gable canopy","awning",None,(-4.5,2.89,0,0)),
    wave: ("Folded linen ceiling","pleat",None,(-1.5,2.89,0,0)),
    roll: ("Cantilever roller blind","shade",None,(1.5,2.89,0,0)),
    louver: ("Angled timber louvers","slats",None,(4.5,2.89,0,0)),
    sail: ("Triangular shade sail","canvas",None,(-4.5,-2.89,0,0)),
    parasol: ("Stone foot parasol","umbrella",None,(-1.5,-2.89,0,0)),
    screen: ("Slatted privacy shade","screen",(2,2.11,0.36),(1.5,-2.89,0,0)),
    cradle: ("Spare fabric cradle","store",(2.18,1.15,0.9),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
