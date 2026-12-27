"""Protective orchard sleeves, insulation and root covers in fixed poses."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["orchard","farm","harvest"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("412932 6e3928 955739 c68542 dfbb73 fbedc4 184439 477745 e5a548 4a4b51 85a75d bc4230".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)

title = "Winter Orchard Trunk Guards"


def spiral():
    pot(0,0,0,[(0,.194),(.173,.115)],O,8)
    pot(0,0,.163,[(0,.115),(1.973,.069)],O,8)
    for i in range(48):
        def at(j):
            a=j*pi/4
            return .133*cos(a),.133*sin(a),.152+j*.031
        rod(at(i),at(i+1),.113,W if i%16<8 else P,6)
    for s in sides:
        rod((0,0,1.74),(.42*s,0,2.137+s*.174),.047,H)
    pot(0,0,1.579,[(0,.224),(.111,.219)],S,8)


def straw():
    pot(0,0,0,[(0,.269),(2.383,.091)],O,8)
    for i in range(16):
        a=i*pi/8
        x,y=.379*cos(a),.379*sin(a)
        rod((x,y,.056),(.731*x,.731*y,1.332+.127*sin(7*i)),.092,P if i%2 else T,6)
    for z in (.238,.724,1.084):
        pot(0,0,z,[(0,.492-.076*z),(.095,.49-.076*z)],F,12)
    rod((0,0,1.571),(.783,0,1.971),.081,H)
    rod((.607,0,1.881),(.612,.064,2.361),.054,H)


def lime():
    # Whitewash follows a crooked trunk to the lower crotch.
    pot(0,0,0,[(0,.387),(.333,.252)],W,8)
    pot(0,0,.319,[(0,.252),(.8,.193)],W,8)
    for i,a in enumerate((.36,2.217,4.31)):
        x,y=.82*cos(a),.82*sin(a)
        z=1.823+.161*i
        rod((0,0,1.024),(.521*x,.521*y,1.424),.152,W,7)
        rod((.473*x,.473*y,1.38),(x,y,z),.107,H,6)
        rod((x,y,z-.037),(x*1.192,y*1.192,z+.36),.062,O)
        rod((0,0,.164),(x*.716,y*.716,.091),.089,P)
    box(0,-.223,.418,.176,.084,.284,S)
    stud(0,-.241,.497)


def mulch():
    pot(0,0,0,[(0,1.014),(.181,.956)],H,10)
    pot(0,0,.158,[(0,.177),(1.271,.114)],O,7)
    for i in range(10):
        a=i*pi/5
        x,y=.692*cos(a),.692*sin(a)
        rod((x*.63,y*.63,.217),(x*1.24,y*1.24,.247),.177,T if i%2 else P,5)
        rod((x*1.369,y*1.369,.11),(x*1.369,y*1.369,.42),.067,F,5)
    for s in sides:
        rod((0,0,.792),(.346*s,.082,1.231),.069,H)


def fork():
    pot(0,0,0,[(0,.191),(.848,.141)],H,8)
    for s in sides:
        rod((0,0,.716),(s*.66,0,1.782),.149,O,8)
        for i in range(5):
            x,z=s*(.039+i*.106),.797+.17*i
            rod((x,0,z),(x+s*.135,0,z+.217),.197+.01*(i%2),P if i%2 else W,8)
        rod((.614*s,0,1.711),(.71*s,0,2.261),.082,H)
        rod((.703*s,0,2.103),(.952*s,.066,2.221),.044,T)
    pot(0,0,.503,[(0,.207),(.392,.223)],F,8)
    box(0,-.203,.696,.177,.089,.133,G)


def staves():
    pot(0,0,0,[(0,.132),(2.163,.083)],H,8)
    for i in range(8):
        x,y=.417*cos(i*pi/4),.417*sin(i*pi/4)
        rod((.61*x,.61*y,.031),(x,y,.817),.093,T,5)
        rod((x,y,.791),(.41*x,.41*y,1.591),.093,P,5)
    for z,r in [(.143,.389),(.781,.556),(1.481,.32)]:
        pot(0,0,z,[(0,r),(.096,r)],S,12)
    rod((0,0,1.751),(.371,.111,2.301),.041,O)


def blanket():
    box(0,0,.106,1.768,1.443,.212,O)
    for i in range(6):
        box((i-2.5)*.278,0,.226,.277,1.403,.137,F if i%2 else B)
    for s in sides:
        for t in sides:
            pot(s*.792,t*.62,.209,[(0,.094),(.179,.081)],P,6)
        box(0,s*.596,.284,1.657,.079,.051,W)
    pot(0,0,.279,[(0,.339),(.251,.173)],T,8)
    for i in range(3):
        rod((0,0,.377),((i-1)*.333,.209*i,.996+.273*i),.069,O)


def hood():
    pot(0,0,0,[(0,.478),(.269,.361)],H,8)
    pot(0,0,.21,[(0,.104),(.885,.096)],O,8)
    pot(0,0,.681,[(0,.265),(.232,.512),(.842,.563),(1.488,.096)],W,9)
    for z,r in [(.744,.368),(1.226,.566),(2.042,.212)]:
        pot(0,0,z,[(0,r),(.084,r)],F,9)
    pot(0,0,2.103,[(0,.129),(.209,.244)],P,8)
    box(0,-.544,1.301,.151,.117,.282,C)


items = {
    spiral: ("Spiral stem wrap","insulation",(.432,1.954,.423),(-4.5,1.967,0,0)),
    straw: ("Bound straw sleeve","winter bundle",(.827,1.938,.837),(-1.5,1.967,0,0)),
    lime: ("Whitewashed root flare","lime",(.711,1.862,.723),(1.5,1.967,0,0)),
    mulch: ("Radial mulch collar","root cover",(1.893,.419,1.858),(4.5,1.967,0,0)),
    fork: ("Insulated branch fork","binding",(1.142,1.968,.409),(-4.5,-1.967,0,0)),
    staves: ("Bowed stave guard","cage",(.833,1.804,.834),(-1.5,-1.967,0,0)),
    blanket: ("Pegged root blanket","woven",(1.744,.477,1.439),(1.5,-1.967,0,0)),
    hood: ("Sapling frost hood","fleece",(.953,2.128,.968),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
