from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("142335 213449 e7672c b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["industrial","harbor","service"]
category = "structure"


title = "Floating Harbor Containment Barriers"


def skirt():
    box(0,0,.171,2.6,.074,.342,17)
    for x in (-1.239,1.239):
        box(x,0,.261,.115,.197,.521,7)
    box(0,0,.354,2.419,.137,.119,18)


def curtain():
    skirt()
    for i in range(5):
        x=(i-2)*.463
        rod((x-.217,0,.392),(x+.217,0,.392),.157,18,10)
        box(x,0,.543,.103,.165,.051,22)


def skimmer():
    skirt()
    for y in (-.493,.493):
        rod((-.83,y,.347),(.83,y,.347),.157,18,10)
    for x in (-.614,.614):
        box(x,0,.483,.091,1.051,.116,7)
    box(0,0,.492,.761,.761,.293,16)
    pot(0,0,.617,[(0,.304),(.135,.304)],7,10)
    for i in range(5):
        box(.101*(i-2),0,.761,.044,.437,.047,17)


def debris():
    skirt()
    for x in (-1.047,0,1.047):
        box(x,0,.606,.111,.129,.737,7)
    for i in range(12):
        x=-1.071+.182*i
        rod((x,0,.371),(x+.143,0,.88),.031,6)
    box(0,0,.888,2.353,.116,.097,18)
    for y in (-.144,.144):
        box(0,y,.316,2.217,.226,.194,22)


def hinge():
    skirt()
    pot(0,0,.026,[(0,.224),(.266,.459),(.519,.459),(.631,.297)],18)
    pot(0,0,.621,[(0,.158),(.236,.158)],6)
    rod((0,-1.179,.34),(0,1.179,.34),.122,17,8)
    for y in (-.822,.822):
        pot(0,y,.167,[(0,.126),(.183,.247),(.414,.159)],22,10)


def flare():
    skirt()
    for s in (-1,1):
        box(s*.729,0,.357,.724,.452,.303,17)
        rod((s*.713,0,.487),(0,0,1.197),.053,7)
    pot(0,0,.191,[(0,.16),(.377,.241),(.876,.087),(1.103,.094)],18,10)
    pot(0,0,1.282,[(0,.197),(.113,.197)],16,10)
    pot(0,0,1.381,[(0,.129),(.251,.129)],22,10)


def weights():
    skirt()
    for i in range(4):
        x=(i-1.5)*.569
        pot(x,0,.113,[(0,.13),(.162,.239),(.397,.239),(.511,.151)],18,8)
        pot(x,0,.476,[(0,.253),(.057,.253)],17,8)
        box(x,0,.642,.163,.097,.079,7)
    box(0,0,.062,2.384,.168,.114,5)


def inlet():
    skirt()
    for s in (-1,1):
        rod((s*.377,0,.378),(s*1.179,-.941,.378),.124,18,10)
        box(s*.907,0,.388,.473,.377,.268,7)
    box(0,-.224,.394,.859,.506,.219,16)
    for x in (-.318,-.162,0,.162,.318):
        box(x,-.473,.403,.054,.095,.282,7)


def sponge():
    skirt()
    for y in (-.216,.216):
        rod((-1.077,y,.402),(1.077,y,.402),.181,22,10)
        for i in range(5):
            x=(i-2)*.459
            rod((x-.044,y,.402),(x+.044,y,.402),.197,18,10)
    for x in (-.886,.886):
        box(x,0,.504,.126,.626,.069,6)


proxies={"inlet":[proxy(0,.254,0,2.6,.508,.251),proxy(0,.354,.538,2.283,.338,.887)]}


items = {
    curtain: ("Segmented spill curtain","spill",(2.6,0.55,0.3),(-4.5,2.89,0,0)),
    skimmer: ("Twin float skimmer","recovery",(2.6,0.65,1.21),(-1.5,2.89,0,0)),
    debris: ("Debris screen fence","mesh",(2.6,0.94,0.49),(1.5,2.89,0,0)),
    hinge: ("Cross boom junction","joint",(2.6,0.56,0.75),(4.5,2.89,0,0)),
    flare: ("Hazard marker boom","beacon",(2.6,0.56,0.44),(-4.5,-2.89,0,0)),
    weights: ("Ballast drum line","anchor",(2.6,0.64,0.48),(-1.5,-2.89,0,0)),
    inlet: ("Debris capture throat","funnel",None,(1.5,-2.89,0,0)),
    sponge: ("Paired absorbent rolls","pad",(2.6,0.56,0.79),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
