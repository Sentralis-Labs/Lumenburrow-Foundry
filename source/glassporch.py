from source.mesh import box, pot, rod, loft, palette
from source.collision import box as proxy

palette.extend("302730 513328 7d5037 a87046 d9a36a e1b578 f8e1b2 fbf0cf 153331 275145 4e765d 86a766 8f3b30 b55a34 d27b37 eea849 6c9891 a6cbb8 dce5cb".split())
category = "structure"
theme = ["porch", "garden", "house", "modular"]


def plinth(h):
    if h>.2:
        box(0,0,.382,2.983,2.983,.764,22)
        box(0,0,.133,3,3,.266,18)
    box(0,0,h-.106,3,3,.088,18)
    for i in range(6):
        box((i-2.5)*.5,0,h-.031,.5,3,.062,19 if i%2 else 20)


def column(x,y,h):
    box(x,y,h+1.21,.144,.15,2.444,25)
    box(x,y,h+.264,.219,.232,.571,24)
    box(x,y,h+.562,.248,.246,.079,21)

title = "Winter Garden Enclosures"


def wall(h,n,top=2.382):
    box(0,1.301,h+.343,3,.29,.703,22)
    box(0,1.287,h+.697,3,.312,.096,30)
    for i in range(n):
        x=3*((i+.5)/n-.5)
        box(x,1.303,h+(top+.684)/2,3/n-.058,.061,top-.684,32+i%2)
    for i in range(n+1):
        box((i/n-.5)*2.911,1.286,h+(top+.682)/2,.089,.143,top-.642,25)
    box(0,1.282,h+top,3,.194,.134,24)


def roof(h,a,b,c,d,n):
    def pane(x,w,thick,col):
        loft([[(x+u*w/2,y,h+z+rise) for u,y,z in ((-1,a,b),(1,a,b),(1,c,d),(-1,c,d))]
              for rise in (0,thick)],col)
    for i in range(n):
        pane(3*((i+.5)/n-.5),3/n,.057,32+i%2)
    for i in range(n+1):
        pane((i/n-.5)*2.924,.076,.118,25)


def shed():
    plinth(.15)
    wall(.15,4,2.954)
    roof(.15,-1.323,2.338,1.359,2.967,4)
    for x in (-1.306,1.306):
        column(x,-1.241,.15)
    box(0,-1.289,2.47,3,.174,.146,24)
    box(0,-1.391,2.526,3,.132,.116,30)


def lantern():
    plinth(.15)
    wall(.15,3)
    roof(.15,.84,2.38,1.413,2.38,3)
    roof(.15,-1.386,2.38,-.84,2.38,3)
    for y in (-.841,.841):
        box(0,y,2.836,3,.089,.604,33)
        for x in (-1.358,0,1.358):
            box(x,y,2.841,.107,.127,.689,24)
    roof(.15,-.959,2.944,.952,2.944,6)
    for x in (-1.353,1.353):
        column(x,-1.267,.15)
        box(x,0,2.473,.137,2.735,.144,24)


def bow():
    plinth(.15)
    for i in range(5):
        x=.579*(i-2)
        y=1.293-.101*(i-2)**2
        box(x,y,.454,.593,.213,.619,22)
        box(x,y,1.639,.588,.074,1.792,32+i%2)
        for z in (.784,1.714,2.553):
            box(x,y,z,.604,.161,.096,25)
        for s in (-1,1):
            box(x+s*.262,y,1.623,.06,.183,1.837,24)
        box(x,y-.204,2.586,.589,.547,.076,33)


def vent():
    plinth(.15)
    wall(.15,4,1.926)
    for x in (-1.399,-.469,.469,1.399):
        box(x,1.288,2.412,.114,.143,.758,24)
    roof(.15,.832,2.178,1.304,2.611,3)
    box(0,1.302,2.78,3,.225,.128,24)
    for x in (-1.397,-.471,.471,1.397):
        rod((x,1.282,2.099),(x,.893,2.41),.044,30)


def ridge():
    plinth(.9)
    wall(.9,5)
    roof(.9,-1.429,2.367,0,3.132,5)
    roof(.9,0,3.132,1.412,2.367,5)
    box(0,0,4.135,3,.183,.193,29)
    for x in (-1.299,1.299):
        column(x,-1.309,.9)
        box(x,0,3.229,.119,2.747,.131,24)
        box(x,0,3.681,.102,.118,.918,26)
    box(0,-1.333,3.291,3,.146,.134,24)


def transom():
    plinth(.9)
    for x in (-1.073,1.073):
        box(x,1.31,1.311,.854,.186,.834,22)
        box(x,1.312,2.38,.793,.081,1.413,32)
        for side in (-1,1):
            box(x+side*.371,1.294,1.997,.112,.154,2.22,25)
        box(x,1.294,2.429,.789,.121,.094,25)
    box(0,1.281,3.102,3,.182,.152,24)
    box(0,1.277,3.443,2.939,.094,.586,33)
    for i in range(9):
        box((i-4)*.36,1.267,3.441,.081,.149,.616,25)
    box(0,1.262,3.766,3,.253,.111,30)


def apron():
    plinth(.9)
    wall(.9,6,2.661)
    for x in (-1.399,0,1.399):
        rod((x,1.257,2.833),(x,.699,1.452),.082,25)
    roof(.9,.692,.536,1.27,1.923,6)
    box(0,.714,1.163,3,.217,.541,22)
    box(0,.706,1.461,3,.202,.11,24)


def monitor():
    plinth(.9)
    wall(.9,3,2.794)
    for x in (-1.322,1.322):
        column(x,-1.267,.9)
        box(x,0,3.257,.136,2.661,.124,24)
    for i in range(3):
        a=i*.878-1.323
        box(0,a,3.561,3,.089,.614,33)
        roof(.9,a,2.89,a+.878,2.345,3)
        for x in (-1.387,0,1.387):
            box(x,a,3.573,.086,.145,.658,24)


items = {
    ridge: ("Gabled palm bay", "ridge roof", None,(-4.5,1.5,0,0)),
    monitor: ("Sawtooth light well", "north roof", None,(-1.5,1.5,0,0)),
    transom: ("Transom gateway", "opening fanlight", None,(1.5,1.5,0,0)),
    apron: ("Sloped glazing skirt", "angled sill", None,(4.5,1.5,0,0)),
    lantern: ("Clerestory lantern", "monitor roof", None,(-4.5,-1.5,0,0)),
    shed: ("Lean to sunroom", "slope eaves", None,(-1.5,-1.5,0,0)),
    bow: ("Stepped bow window", "alcove panes", None,(1.5,-1.5,0,0)),
    vent: ("Open vent panels", "awning window", None,(4.5,-1.5,0,0)),
}
proxies = {}
for fn,(_,_,_,(x,y,z,yaw)) in items.items():
    h=.9 if y>0 else .15
    k=fn.__name__
    p=proxies[k]=[proxy(0,h/2,0,3,h,3)]
    if fn==transom:
        p.extend([proxy(x,h+1.073,-1.303,.854,2.146,.192) for x in (-1.073,1.073)])
        p.append(proxy(0,h+2.504,-1.296,2.952,.728,.178))
    elif fn==bow:
        for i in range(5):
            p.append(proxy(.579*(i-2),h+1.216,-1.293+.101*(i-2)**2,.579,2.432,.194))
    else:
        p.append(proxy(0,h+1.126,-1.279,3,2.252,.237))
    if fn==apron:
        p.append(proxy(0,h+.749,-.872,3,1.498,.505))
    if fn in (ridge,monitor,lantern,shed):
        for x in (-1.314,1.314):
            p.append(proxy(x,h+1.128,1.263,.221,2.256,.222))
        p.append(proxy(0,h+2.371,0,3,.158,2.846))
route = [(-5.854,1.5),(5.854,1.5)]
route_height = 1.074
