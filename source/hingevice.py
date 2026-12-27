"""Door Rehanging and Hinge Setting Stations. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("181e21 242e33 455057 666e74 979fa2 cad2cb eddfc2 fff4d3 16382b 275442 50715a 962c20 c5412e 694936 996b48 c5996b".split())
theme = ["woodworking","repair","craft"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Door Rehanging and Hinge Setting Stations"


def support():
    box(0,0,.854,1.6,.984,.112,31)
    for s in sides:
        box(s*.583,0,.402,.187,.753,.804,24)
        box(s*.583,0,.061,.282,.868,.122,25)
    box(0,0,.517,1.224,.117,.134,18)


def slab():
    support()
    box(0,.363,1.953,1.098,.131,2.156,29)
    for i in range(2):
        box(0,.287,1.462+i*.986,.879,.058,.826,30)
        box(0,.248,1.462+i*.986,.679,.032,.623,31)
    for i in range(3):
        box(-.561,.347,1.213+.741*i,.11,.119,.187,21)


def well():
    support()
    box(0,-.372,.638,1.215,.191,.206,25)
    for i in range(5):
        box((i-2)*.222,-.467,.64,.06,.051,.149,19)


def bolster():
    support()
    for s in sides:
        rod((.539*s,0,.313),(0,0,.798),.114,25)
        box(.702*s,0,.953,.105,.879,.106,29)


def tools():
    support()
    for s in sides:
        box(s*.517,.387,1.197,.111,.098,.626,29)
    box(0,.385,1.369,1.328,.097,.156,30)
    for i in range(8):
        x=(i-3.5)*.151
        box(x,.319,1.252,.068,.046,.352,21)
        box(x,.311,1.478,.082,.082,.159,28)


def knuckle():
    box(0,0,.051,.652,.327,.102,25)
    for s in sides:
        box(.227*s,0,.181,.161,.281,.176,24)
    rod((-.381,0,.263),(.387,0,.263),.041,21,8)
    for i in range(3):
        rod((i*.11-.155,0,.263),(i*.11-.056,0,.263),.086,30,8)
    rod((.353,0,.263),(.353,0,.451),.051,28,8)


def stencil():
    for s in sides:
        box(0,.187*s,.022,1.079,.094,.044,25)
        box(.491*s,0,.022,.082,.311,.044,26)
    for i in range(3):
        x=(i-1)*.223
        box(x,0,.029,.037,.402,.058,21)
        pot(x,.169,.051,[(0,.059),(.069,.05)],28,8)


def press():
    box(0,0,.073,.701,.428,.146,24)
    box(-.263,0,.431,.13,.252,.702,25)
    box(-.061,0,.776,.511,.249,.135,25)
    rod((.087,0,.359),(.087,0,.965),.053,21,8)
    rod((-.211,0,.941),(.379,0,.941),.029,19,6)
    rod((.303,0,.941),(.431,0,.941),.053,28,8)
    pot(.087,0,.121,[(0,.091),(.121,.091)],20,8)


def leaves():
    for s in sides:
        box(s*.139,0,.023,.254,.417,.046,20)
        for i in range(3):
            pot(s*.181,(i-1)*.142,.041,[(0,.023),(.012,.031)],17,6)
    for i in range(4):
        rod((0,i*.102-.204,.061),(0,i*.102-.106,.061),.047,21 if i%2 else 19,8)
    rod((0,-.226,.061),(0,.226,.061),.02,18,8)

items = {
    slab: ("Paneled door support","door rack",(1.6,.91,.984),(-2.4,1.280,0,0)),
    well: ("Recessed hardware trough","fitting bench",(1.6,.91,.984),(-0.8,1.280,0,0)),
    bolster: ("Press support pedestal","reinforced bench",(1.6,.91,.984),(0.8,1.280,0,0)),
    tools: ("Chisel rail station","wood tools",(1.6,.91,.984),(2.4,1.280,0,0)),
    knuckle: ("Pin alignment vise","hinge jig",(.652,.356,.327),(-2.4,1.164,0.91,0)),
    stencil: ("Hinge mortise template","adjustable guide",(1.079,.124,.468),(-0.8,1.280,0.91,0)),
    press: ("Hinge pin press","arbor press",(.701,.969,.428),(0.8,1.280,0.91,0)),
    leaves: ("Paired hinge leaves","hardware",(.532,.106,.421),(2.4,1.280,0.91,0)),
}
route = [(-2.8,0),(2.8,0)]
proxies = {
    "slab":[proxy(0,.455,0,1.6,.91,.984),proxy(0,1.97,-.354,1.109,2.121,.144)],
    "tools":[proxy(0,.455,0,1.6,.91,.984),proxy(0,1.224,-.377,1.328,.627,.181)]
}
