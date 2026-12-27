"""Fictional snowy hillside. Static drift control structures and windbreaks."""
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

title = "Snow Drift Barriers and Slope Retention"


def slats():
    # Elevated bank of spaced horizontal larch slats.
    for s in sides:
        box(1.139*s,0,.093,.291,1.268,.186,S)
        box(1.139*s,.134,1.139,.129,.143,2.178,O)
        rod((1.139*s,-.506,.121),(1.139*s,.128,1.305),.062,H)
        box(1.139*s,.134,2.107,.166,.167,.138,G)
    for i in range(6):
        box(0,.021,.552+i*.278,3,.114,.179,H if i%2 else M)
        for s in sides:
            pin(1.138*s,-.016,.551+i*.278)
    box(0,.018,2.053,2.951,.154,.094,W)
    ridge(-.433,.192,0,.869,.562,.437,A)


def wing():
    # Three closely spaced vanes slant across the prevailing wind.
    box(0,0,.089,2.837,1.498,.178,D)
    for i in (-1,0,1):
        x=i*.817
        for s in sides:
            box(x+.293*s,.594*s,1.019,.104,.112,1.922,O)
        for j in range(7):
            z=.341+j*.237
            rod((x-.287,-.588,z),(x+.293,.597,z),.124,F if j%2 else T,4)
        rod((x-.314,-.627,1.976),(x+.302,.622,1.976),.092,G,4)
        ridge(x+.198,-.311,.132,.39,.43,.421,W,.209)


def trestle():
    # Sloped snow bridge rungs face the uphill side of the ridge.
    for s in sides:
        box(s*.906,0,.102,.215,1.859,.204,D)
        rod((s*.906,-.828,.155),(s*.906,.724,1.739),.113,H)
        rod((s*.906,.808,.142),(s*.906,.478,1.483),.096,O)
        box(s*.906,-.838,.245,.263,.233,.212,G)
    for i in range(6):
        box(0,-.651+i*.243,.477+i*.248,2.416,.224,.117,M)
    box(0,.573,1.791,2.432,.256,.076,W)
    ridge(.422,.226,0,.714,.614,.812,I)


def vane():
    # Wind rudder on a stone plinth with a fixed crescent drift.
    pot(0,0,0,[(0,.714),(.321,.551),(.41,.39)],S,8)
    pot(0,0,.364,[(0,.141),(1.918,.141)],O,8)
    for z in (.582,1.823,2.116):
        pot(0,0,z,[(0,.169),(.143,.169)],G,8)
    box(0,0,2.209,2.193,.132,.141,H)
    for s in sides:
        rod((.593,0,2.199),(1.117,.287*s,2.199),.056,M)
        box(-.749,s*.044,2.209,.628,.066,.717,F)
        rod((-.533,s*.092,2.199),(-.936,s*.092,2.511),.041,G)
        rod((-.533,s*.092,2.199),(-.936,s*.092,1.911),.041,G)
    for i in range(4):
        a=.759*i-.51
        ridge(.596*cos(a),.596*sin(a),0,.487,.436,.644-.073*i,W)


def terrace():
    # Shallow snow benches retained behind two log sills.
    for i in range(2):
        y=.443*(2*i-1)
        h=.49+i*.538
        box(0,y,h*.5,3,.888,h,I)
        box(0,y,h+.034,3,.873,.11,W)
        for j in range(3):
            z=.111+i*.54+j*.179
            rod((-1.5,y-.416,z),(1.5,y-.416,z),.1,H if j%2 else O,8)
        for x in (-1.296,-.419,.419,1.296):
            box(x,y-.521,h-.133,.122,.143,.685,M)
            box(x,y-.529,h+.152,.156,.163,.102,G)
    ridge(.633,.571,1.08,.679,.348,.492,W)


def tripod():
    # Three splayed legs hold a radial drift baffle.
    for i in range(3):
        a=i*2*pi/3+.213
        x,y=cos(a),sin(a)
        pot(.962*x,.962*y,0,[(0,.199),(.212,.149)],T,6)
        rod((x*.962,y*.962,.114),(0,0,1.848),.097,H)
        for j in range(4):
            h=.49+j*.267
            rod((0,0,h),((1.063-.123*j)*x,(1.063-.123*j)*y,h),.128,M if i!=1 else F,4)
    ridge(0,0,0,.829,.813,.652,A)
    pot(0,0,1.695,[(0,.175),(.251,.175),(.384,.102)],G,6)


def comb():
    # Double staggered rows of upright battens across a low snow bank.
    ridge(-.445,.02,0,.973,.744,.794,A,.167)
    ridge(.598,-.086,0,.83,.656,.587,W,-.213)
    for s in sides:
        rod((-1.414,.279*s,.686),(1.414,.279*s,.686),.094,O)
        for i in range(7):
            x=(i-3)*.392+.097*s
            h=1.252+.27*cos(2*x)+.141*s
            box(x,.291*s,h/2,.137,.152,h,M if i%2 else H)
            box(x,.291*s,h-.071,.149,.171,.147,G if i%3==0 else W)


def drum():
    # Angled snow scoop on a fixed drum base.
    pot(0,0,0,[(0,.757),(.209,.752),(.343,.572)],D,10)
    pot(0,0,.292,[(0,.438),(.677,.312)],S,8)
    pot(0,0,.844,[(0,.431),(.149,.421)],G,8)
    for s in sides:
        rod((0,0,.909),(.824*s,.032,1.343),.103,H)
        rod((.819*s,-.346,1.127),(.819*s,.641,2.065),.078,O)
    for i in range(5):
        y=-.327+i*.228
        z=1.079+i*.217
        rod((-1.078,y,z),(1.078,y,z),.174,F if i%2 else I,6)
    rod((-1.144,.643,2.058),(1.144,.643,2.058),.081,G)


items = {
    slats: ("Larch drift slats","raised barrier",(3,2.106,.682),(-4.5,1.967,0,0)),
    wing: ("Crosswind vanes","baffles",(2.726,1.977,1.379),(-1.5,1.967,0,0)),
    trestle: ("Uphill snow trestle","rungs",(2.367,1.614,1.812),(1.5,1.967,0,0)),
    vane: ("Drift rudder","wind",(1.408,2.376,1.372),(4.5,1.967,0,0)),
    terrace: ("Terraced snow sills","retention",(3,1.098,1.884),(-4.5,-1.967,0,0)),
    tripod: ("Radial snow tripod","splayed",(1.735,1.652,1.628),(-1.5,-1.967,0,0)),
    comb: ("Staggered drift comb","battens",(2.742,1.431,.862),(1.5,-1.967,0,0)),
    drum: ("Fixed wind scoop","deflector",(1.858,1.941,1.254),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
