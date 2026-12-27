"""Realism Modular Kit Lockers. Original Foundry scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["realism","outfit","equipment"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("19212b 273543 855b37 b07d47 e69d38 e3ebe5 25414d 456a70 f8b43d 596675 9daab0 bd5228".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def shell(h):
    box(0,0,.064,1.126,.531,.128,D)
    box(0,.269,(h+.109)/2,1.161,.044,h-.133,O)
    for i in sides:
        box(.575*i,0,(h+.111)/2,.036,.583,h-.135,I)
    for z in (.142,h-.022):
        box(0,0,z,1.19,.61,.044,B)


def latch(x,z):
    box(x,-.313,z,.069,.025,.157,O)
    rod((x,-.318,z+.041),(x,-.337,z+.041),.017,B,8)
    box(x,-.338,z-.031,.021,.041,.053,P)


def card(x,z):
    box(x,-.313,z,.139,.022,.054,D)
    box(x,-.324,z,.118,.008,.039,W)


def door(x,z,w,h,c):
    box(x,-.279,z,w,.052,h,c)
    for i in sides:
        box(x-w*.5+.019,-.308,z+i*h*.324,.017,.024,.091,B)
    card(x,z+h*.357)
    latch(x+w*.5-.057,z)


def grille(x,z,w,n):
    for i in range(n):
        box(x,-.307,z+i*.033,w,.015,.016,D)


def drawer(x,y,z,w,h):
    box(x,y,z,w,.051,h,F)
    box(x,y-.031,z+.018,w*.591,.027,.043,D)
    box(x,y-.054,z+.037,w*.557,.035,.016,B)

title = "Realism Modular Kit Lockers"

def patrol():
    shell(2.03)
    box(0,-.227,1.073,1.141,.071,1.864,D)
    for i in range(-1,2):
        x=.372*i
        door(x,1.072,.363,1.804,F)
        for z in (.304,1.547):
            grille(x,z,.186,4)


def parcel():
    shell(1.828)
    box(0,-.227,.919,1.141,.071,1.619,D)
    for i in sides:
        x=i*.278
        for j in range(4):
            z=.363+.403*j
            box(x,-.278,z,.548,.052,.392,I)
            box(x,-.313,z,.226,.032,.128,D)
            box(x-.034,-.329,z,.129,.018,.028,B)
            box(x+.069,-.336,z,.039,.016,.041,C if j==2 and i<0 else F)


def climate():
    shell(2.16)
    box(0,-.227,1.113,1.141,.071,1.946,D)
    box(0,-.281,1.956,1.115,.053,.306,S)
    grille(-.099,1.86,.791,6)
    box(.417,-.318,1.966,.189,.052,.132,D)
    box(.418,-.348,1.969,.145,.031,.069,F)
    for i in sides:
        x=.279*i
        door(x,.982,.549,1.626,O)
        for j in range(8):
            box(x,-.31,.391+j*.123,.267,.032,.071,I)
            box(x,-.328,.381+j*.123,.236,.011,.031,D)


def seat():
    shell(1.884)
    box(0,-.227,1.169,1.141,.071,1.315,D)
    for i in sides:
        box(i*.487,-.268,.232,.056,.869,.394,I)
    box(0,-.223,.451,1.177,1.002,.073,H)
    for i in range(3):
        box(0,-.624+.181*i,.492,1.17,.162,.033,T)
    for i in sides:
        door(i*.278,1.179,.55,1.299,F)
    box(0,-.128,.282,.91,.433,.233,D)
    drawer(0,-.342,.287,.89,.194)


def archive():
    shell(1.101)
    box(0,-.227,.591,1.141,.071,.84,D)
    for j in range(4):
        drawer(0,-.273,.271+.217*j,1.094,.205)
    for i in sides:
        box(i*.469,-.316,.937,.058,.04,.071,B)
    box(0,.061,1.172,.911,.316,.16,I)
    for j in range(5):
        box(-.356+.178*j,-.105,1.175,.167,.029,.134,O)
        box(-.356+.178*j,-.128,1.184,.089,.025,.03,W)


def returnbin():
    shell(1.633)
    box(0,-.227,.877,1.141,.071,1.445,D)
    door(0,.623,1.103,.901,S)
    box(0,-.28,1.336,1.109,.048,.51,I)
    box(0,-.312,1.341,.894,.029,.265,D)
    box(0,-.334,1.352,.831,.048,.213,O)
    box(0,-.349,1.494,.93,.169,.029,B)
    box(0,-.37,1.268,.606,.039,.028,P)


def battery():
    shell(1.977)
    box(0,-.227,.426,1.141,.071,.512,D)
    for i in sides:
        door(.277*i,.426,.546,.506,O)
    for j in range(4):
        z=.709+j*.303
        box(0,0,z,1.14,.568,.041,B)
        for i in range(-1,2):
            x=.341*i
            box(x,-.072,z+.079,.282,.402,.121,D)
            box(x,-.043,z+.18,.228,.316,.13,F)
            box(x,-.274,z+.081,.067,.029,.022,P if i==j else W)
            box(x,-.194,z+.201,.151,.038,.042,I)


def field():
    shell(2.022)
    box(-.28,-.227,1.073,.576,.071,1.8,D)
    box(.283,-.227,.552,.573,.071,.798,D)
    door(-.275,1.073,.545,1.8,S)
    grille(-.274,.308,.291,5)
    box(0,0,1.067,.034,.573,1.813,I)
    for j in range(3):
        drawer(.286,-.279,.289+.256*j,.527,.243)
    for z in (.951,1.472):
        box(.288,0,z,.568,.579,.051,B)
        box(.291,-.009,z+.156,.45,.489,.271,H)
        box(.291,-.012,z+.302,.468,.502,.06,T)
        for i in sides:
            box(.291+i*.131,-.013,z+.181,.042,.522,.31,O)
            box(.291+i*.131,-.28,z+.192,.057,.029,.072,B)


items = {
    patrol: ("Three crew locker bank","vented",(1.19,2.03,.645),(-4.5,1.967,0,0)),
    parcel: ("Collection code cubbies","parcel",(1.19,1.828,.654),(-1.5,1.967,0,0)),
    climate: ("Ducted drying cabinet","ventilation",(1.19,2.16,.672),(1.5,1.967,0,0)),
    seat: ("Slatted changing seat locker","bench",(1.19,1.884,1.029),(4.5,1.967,0,0)),
    archive: ("Uniform map drawer unit","drawers",(1.19,1.252,.646),(-4.5,-1.967,0,0)),
    returnbin: ("Recessed gear return bin","return",(1.19,1.633,.74),(-1.5,-1.967,0,0)),
    battery: ("Radio battery charging bay","battery",(1.19,1.977,.642),(1.5,-1.967,0,0)),
    field: ("Long kit and field cases","cases",(1.19,2.022,.646),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]

from source.collision import box as proxy

proxies = {"seat":[proxy(0,.942,.21,1.19,1.884,1.029)]}
