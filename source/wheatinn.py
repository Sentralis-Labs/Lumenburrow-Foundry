from source.mesh import box, rod, pot, faces, palette
from source.collision import box as proxy

palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())
theme = ["painted","steppe","scenery"]
category = "furniture"


title = "Painted Wayside Inn Furniture"


def bands(x,y,z,profile,colors,n=8):
    p=len(faces)+2
    pot(x,y,z,profile,colors[0][0],n)
    for j,pattern in enumerate(colors):
        for i in range(n):
            k=p+j*n+i
            faces[k]=(faces[k][0],pattern[i%len(pattern)])


def sun(x,y,z,r):
    rod((x,y,z),(x,y-.043,z),r,27,8)
    rod((x,y-.039,z),(x,y-.056,z),r*.61,29)


def edge(w,y,z,n):
    box(0,y,z,w,.071,.219,17)
    for i in range(n):
        x=w*((i+.5)/n-.5)
        rod((x,y-.024,z),(x,y-.055,z),.119,31 if i%2 else 27)
        rod((x,y-.047,z),(x,y-.069,z),.067,29,6)


def legs(x,y,h):
    for u in (-x,x):
        for v in (-y,y):
            box(u,v,h/2,.113,.12,h,21)


def platter():
    legs(.788,.306,.616)
    box(0,0,.633,1.877,.877,.143,22)
    edge(1.764,-.417,.547,7)
    for x in (-.417,.417):
        bands(x,0,.696,[(0,.178),(.127,.292),(.148,.292)],[[23,17],[27]],10)


def bench():
    legs(.829,.241,.444)
    box(0,0,.461,1.928,.642,.112,21)
    box(0,.252,.792,1.893,.113,.617,23)
    for x in (-.634,0,.634):
        box(x,-.049,.557,.622,.476,.103,28)
        sun(x,.211,.817,.191)
    edge(1.979,.211,1.119,6)


def crock():
    box(0,0,.152,1.724,.664,.304,21)
    for x in (-.55,0,.55):
        bands(x,0,.29,[(0,.153),(.249,.259),(.478,.24),(.589,.122),(.634,.151)],
              [[22],[17,31],[29,23],[17]])
        pot(x,0,.911,[(0,.162),(.101,.04)],27,8)


def pantry():
    box(0,0,.911,1.321,.722,1.822,21)
    for x in (-.319,.319):
        box(x,-.382,.896,.574,.084,1.526,17)
        for z in (.644,1.231):
            sun(x,-.41,z,.217)
        box(x*.413,-.442,.939,.047,.071,.186,27)
    edge(1.452,-.351,1.806,5)
    box(0,0,1.871,1.454,.827,.102,22)


def grains():
    legs(.526,.344,.666)
    box(0,0,.678,1.348,.931,.441,22)
    for s in (-1,1):
        box(s*.316,0,.924,.542,.761,.089,23)
        box(s*.316,0,.992,.207,.093,.061,21)
    edge(1.38,-.471,.549,5)
    sun(0,-.463,.789,.114)


def cushions():
    box(0,0,.134,1.852,1.318,.268,21)
    for x in (-.589,0,.589):
        for y in (-.318,.318):
            box(x,y,.307,.543,.591,.11,29 if x else 17)
            pot(x,y,.359,[(0,.147),(.027,.147)],27,6)
    edge(1.854,-.658,.135,7)


def bread():
    legs(.561,.271,.943)
    for z in (.219,.58,.941):
        box(0,0,z,1.373,.744,.084,22)
        for x in (-.288,.288):
            pot(x,0,z+.031,[(0,.196),(.044,.249),(.14,.134)],23,8)
    edge(1.347,-.364,.901,4)


def niche():
    box(0,0,.821,.962,.561,1.642,22)
    box(0,-.28,.979,.686,.047,1.07,17)
    for z in (.439,.796,1.173):
        box(0,-.374,z,.838,.286,.066,21)
        for x in (-.173,.173):
            bands(x,-.411,z+.026,[(0,.088),(.142,.122),(.207,.067)],[[25,17],[23]],6)
    edge(.979,-.262,1.563,4)


items = {
    platter: ("Sun rim platter table","table",(1.87,0.82,0.86),(-4.5,2.89,0,0)),
    bench: ("Cushioned inn bench","seat",(1.95,1.21,0.64),(-1.5,2.89,0,0)),
    crock: ("Painted grain crocks","store",(1.71,0.99,0.66),(1.5,2.89,0,0)),
    pantry: ("Lapis door pantry","food",(1.38,1.91,0.79),(4.5,2.89,0,0)),
    grains: ("Twin hopper table","bin",(1.37,1,0.94),(-4.5,-2.89,0,0)),
    cushions: ("Mosaic dining platform","rest",(1.85,0.38,1.31),(-1.5,-2.89,0,0)),
    bread: ("Flatbread cooling rack","rack",(1.37,1.09,0.73),(1.5,-2.89,0,0)),
    niche: ("Spice niche cupboard","shelf",(0.97,1.66,0.71),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
