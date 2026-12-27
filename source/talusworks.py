"""Fictional alpine pass. Rockfall obstacles on 3 m centers."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["winter","mountain","trail"]
D, S, T, I, A, W, O, H, M, G, F, B = range(len(palette),len(palette)+12)
palette.extend("25303f 475669 718599 94b5c3 c2dde3 f7f5dd 603c35 995437 cc834c ebb237 2d6075 52a7c0".split())
sides = (-1,1)


def ridge(x,y,z,w,d,h,c,lean=.08):
    # Hexagonal outcrop with an offset shelf, narrowed crown and constant shear.
    outline=[(-.96,-.44),(-.28,-1),(.82,-.75),(1,.41),(.38,1),(-.73,.8)]
    loft([[(x+(a*r+lean*u)*w,y+b*r*d,z+u*h) for a,b in outline]
          for u,r in [(0,.85),(.41,1),(1,.59)]],c)


def pin(x,y,z):
    rod((x,y,z),(x,y-.084,z),.072,G,6)

title = "Mountain Rockfall Cribs and Catchments"


def crib():
    # A box crib bound into courses of cross-laid larch.
    for i in range(4):
        for s in sides:
            box(0,.529*s,.087+.292*i,2.807,.184,.174,O if i%2 else H)
            for x in (s*1.084,s*.307):
                box(x,0,.226+.292*i,.161,1.445,.151,M)
            pin(s*1.087,-.593,.084+i*.292)
    for i in range(6):
        x=(i-2.5)*.402
        ridge(x,.032,.082,.357,.528,1.288+.233*sin(i*2),S if i%2 else T)
    ridge(-.602,.053,1.504,.388,.374,.231,W)


def apron():
    # Two interlocking beds of talus between a low toe and a high sill.
    box(0,0,.119,3,1.861,.238,D)
    box(0,.838,.493,3,.179,.672,S)
    box(0,-.808,.236,3,.191,.236,O)
    for i in range(6):
        x=(i-2.5)*.457
        for s in sides:
            ridge(x,s*.354,.167,.317,.436,.32+.235*(s+1)+.103*cos(i),[S,T,I][(i+s)%3],.035)
    for s in sides:
        box(s*1.283,-.805,.378,.227,.222,.153,G)


def chute():
    # A fan of sloping skids channels scree to a central pocket.
    box(0,0,.112,2.476,1.705,.224,D)
    for s in sides:
        box(s*1.068,.701,.952,.183,.237,1.793,O)
        rod((1.06*s,.719,1.768),(.612*s,-.725,.312),.133,H,6)
        rod((1.07*s,.724,1.317),(1.06*s,-.663,.172),.079,T)
    box(0,.706,1.736,2.64,.231,.241,H)
    for i in range(-3,4):
        rod((.286*i,.7,1.664),(.134*i,-.641,.219),.108,S if i%2 else T,6)
    box(0,-.742,.345,1.561,.156,.507,H)
    ridge(-.22,-.417,.177,.347,.251,.624,S)
    ridge(.208,-.427,.231,.329,.232,.434,I)
    for s in sides:
        pin(.579*s,-.806,.387)


def basket():
    # Flared rock basket, wire bands, and a frozen lip of snow.
    pot(0,0,0,[(0,.659),(.157,.659)],D,8)
    for i in range(8):
        a = i*pi/4
        x,y = cos(a),sin(a)
        rod((.556*x,.556*y,.082),(.862*x,.862*y,1.566),.041,S)
        for z in (.181,.773,1.435):
            r=.556+.206*(z-.082)
            rod((r*x,r*y,z),(r*cos(a+pi/4),r*sin(a+pi/4),z),.052,O)
        ridge(.39*x,.39*y,.129,.292,.294,1.223+.268*sin(i),I if i%2 else T)
    ridge(0,0,.174,.431,.371,1.562,S)
    ridge(.149,0,1.601,.384,.365,.216,W)
    box(0,-.842,1.433,.228,.172,.224,G)


def prow():
    # A wedge of split slate divides scree along its two cheeks.
    loft([[(0,-r,z),(1.134*r,.752*r,z),(-1.134*r,.752*r,z)]
          for z,r in [(0,1),(.258,1),(1.633,.568)]],S)
    for s in sides:
        for i in range(3):
            r = .938-i*.128
            z = .501+i*.405
            rod((0,-r,z),(1.167*r*s,.751*r,z),.086,T if i%2 else O)
    rod((0,-1.059,.138),(0,-.604,1.768),.1,G)
    ridge(0,.096,1.588,.445,.357,.269,W)
    for s in sides:
        ridge(.987*s,.287,0,.32,.434,.705,T)


def rack():
    # Widely spaced raking tines stop the larger boulders.
    box(0,0,.122,3,.972,.244,S)
    for i in range(7):
        x=(i-3)*.419
        h=1.443+.298*cos(i*.9)
        rod((x,-.218,.19),(x,.253,h),.116,H if i%2 else M,6)
        rod((x,.224,h-.123),(x,.321,h+.206),.119,G,6)
        rod((x,.393,.113),(x,.019,.917),.073,O)
    ridge(-.527,-.328,.179,.561,.545,.914,T)
    ridge(.348,-.378,.161,.468,.406,.59,D)
    ridge(.778,-.358,.192,.329,.299,.442,I)


def meshwall():
    for s in sides:
        box(s*1.221,0,.155,.431,1.348,.31,D)
        box(s*1.224,.181,1.273,.173,.179,2.392,H)
        rod((s*1.226,-.49,.234),(s*1.226,.162,1.587),.082,O)
        box(s*1.224,.181,2.352,.211,.217,.199,G)
    for z in (.427,2.182):
        box(0,.178,z,2.604,.134,.158,O)
    for i in range(6):
        x=-1.191+i*.397
        for j in range(4):
            z=.431+j*.437
            for s in sides:
                rod((x+.197*(1+s),.131,z),(x+.197*(1-s),.131,z+.442),.024,T,5)
    ridge(-.328,-.166,0,.683,.611,.821,S)
    ridge(-.528,-.219,.664,.477,.49,.259,W)


def tower():
    # A narrow terminal crib secures the end of the barrier.
    box(0,0,.174,1.343,1.272,.348,D)
    for i in range(4):
        z=.309+i*.451
        ridge(0,0,z,.519,.465,.614,S if i%2 else T)
        for s in sides:
            box(0,s*.496,z+.269,1.197,.112,.166,H)
            box(s*.494,0,z+.242,.12,1.212,.152,O)
    for s in sides:
        for t in sides:
            box(s*.446,t*.438,1.286,.116,.141,2.149,M)
    box(0,0,2.306,1.173,1.159,.223,S)
    box(0,0,2.451,1.192,1.172,.127,W)
    for s in sides:
        rod((s*.343,-.523,1.029),(0,-.523,1.337),.063,G)


items = {
    crib: ("Larch rock crib","cross ties",(2.756,1.359,1.322),(-4.5,1.967,0,0)),
    apron: ("Loose talus apron","toe sill",(3,.692,1.861),(-1.5,1.967,0,0)),
    chute: ("Scree fan chute","skids",(2.444,1.499,1.701),(1.5,1.967,0,0)),
    basket: ("Flared rock basket","wire cage",(1.49,1.602,1.49),(4.5,1.967,0,0)),
    prow: ("Slate splitter prow","wedge",(1.905,1.571,1.634),(-4.5,-1.967,0,0)),
    rack: ("Boulder rake","timber tines",(3,1.572,.967),(-1.5,-1.967,0,0)),
    meshwall: ("Diamond rockfall mesh","netting",(2.63,2.373,.839),(1.5,-1.967,0,0)),
    tower: ("Terminal stone crib","pier",(1.205,2.514,1.192),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
