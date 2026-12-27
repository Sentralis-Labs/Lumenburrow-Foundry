from math import sin, cos, tau
from source.mesh import box, rod, pot, loft, palette

palette.extend("27242c 453130 684035 96572f b27443 d99b54 e3cca4 163d47 1e5256 327474 54a696 ad7741 e6b95c 8b3d31".split())
theme = ["medieval", "warehouse", "trade", "river"]
category = "structure"


def disk(x,y,z,r,c):
    rod((x,y+.053,z),(x,y-.059,z),r,c,10)
    rod((x,y-.027,z),(x,y-.091,z),r*.368,28,8)


def eye(x,y,z,r,c=27):
    def edge(i):
        a=tau*i/10
        return [(x+s*cos(a),y+t,z+s*sin(a))
                for s,t in ((r*.649,-.034),(r,-.034),(r,.034),(r*.649,.034))]
    for j in range(10):
        loft([edge(j),edge(j+1)],c)

title = "Freight Harnesses and Rigging Store"


def pallet():
    # Four-point sling on a slatted pallet, with a joined crown ring.
    for x in (-.703,.703):
        box(x,0,.059,.162,1.161,.118,17)
    for y in (-.429,.429):
        box(0,y,.078,1.963,.14,.088,18)
    for i in range(7):
        box((i-3)*.287,0,.152,.267,1.133,.092,20 if i%2 else 19)
    for side in (-1,1):
        for y in (-.499,.499):
            box(side*.821,y,.161,.168,.141,.109,23)
            rod((side*.821,y,.171),(side*.084,0,1.699),.036,22,6)
    eye(0,0,1.804,.169)
    box(0,-.561,.137,.346,.078,.138,24)
    disk(0,-.589,.152,.081,27)


def net():
    # Curved web wraps a slack cargo sling over a small rope mat.
    pot(0,0,0,[(0,.431),(.071,.463)],18,10)
    for i in range(10):
        a=i*tau/10
        x,y=cos(a),sin(a)
        p=(.329*x,.329*y,.046)
        q=(.633*x,.633*y,.462)
        r=(.572*x,.572*y,.917)
        rod(p,q,.022,21)
        rod(q,r,.022,22)
        rod(r,(.084*x,.084*y,1.862),.023,20)
        for z,radius in ((.237,.469),(.472,.636),(.703,.611),(.914,.571)):
            rod((radius*x,radius*y,z),(radius*cos(a+tau/10),radius*sin(a+tau/10),z),.027,22)
    pot(0,0,1.819,[(0,.115),(.147,.115)],24,8)
    eye(0,0,2.074,.147)


def cask():
    # Curved opposing jaws close under the rim of a barrel.
    box(0,0,.072,1.626,.827,.144,17)
    for side in (-1,1):
        x=.62*side
        box(x,0,.314,.108,.404,.423,19)
        disk(x,-.157,.491,.132,27)
        rod((x,0,.46),(.302*side,0,.969),.092,24)
        rod((x,0,.446),(.388*side,0,.239),.074,24)
        box(.349*side,0,.244,.141,.333,.111,16)
        rod((.309*side,0,.958),(0,0,1.279),.044,20,6)
    box(0,0,.949,.741,.197,.084,19)
    eye(0,0,1.394,.164)


def spreader():
    for x in (-.957,.957):
        box(x,0,.071,.219,.687,.142,17)
        box(x,0,.544,.138,.146,.954,19)
        box(x,0,.96,.214,.248,.15,24)
        for y in (-.226,.226):
            rod((x,y,.101),(x,0,.581),.052,20)
    box(0,0,1.101,2.357,.223,.169,18)
    for x in (-.946,.946):
        rod((x,0,1.144),(0,0,1.714),.034,22,6)
        disk(x,-.106,1.116,.089,27)
    eye(0,0,1.858,.178)
    for x in (-.688,-.331,.331,.688):
        rod((x,0,1.049),(x,0,.543),.025,27,6)
        eye(x,0,.453,.114,24)



def blocks():
    box(0,.147,.104,1.894,.738,.208,17)
    box(0,.228,.894,1.697,.142,1.482,18)
    box(0,.214,1.659,1.864,.307,.157,24)
    for x in (-.503,0,.503):
        box(x,.081,1.328,.103,.333,.107,28)
        eye(x,-.052,1.264,.126)
        for z in (.959,.549):
            disk(x,-.064,z,.203,20)
            for dx in (-.172,.172):
                box(x+dx,-.044,z,.074,.247,.369,17)
        box(x,-.04,.757,.236,.082,.859,19)
        box(x,-.113,.756,.327,.084,.114,24)


def webbing():
    pot(0,0,0,[(0,.49),(.129,.49),(.264,.291)],17,8)
    pot(0,0,.198,[(0,.126),(1.771,.108)],20,8)
    pot(0,0,1.942,[(0,.189),(.096,.176),(.195,.079)],28,8)
    for side in (-1,1):
        for y in (-.325,.325):
            x=side*.632
            rod((0,0,1.812),(x,y,1.812),.084,18)
            box(x,y,1.813,.204,.218,.136,27)
            bottom=.568 if y<0 else .312
            for dx in (-.079,.079):
                box(x+dx,y,(bottom+1.811)/2,.047,.175,1.814-bottom,25)
            box(x,y,bottom,.203,.184,.084,24)
            box(x,y,bottom+.176,.223,.207,.073,22)


def comb():
    box(0,0,.071,1.731,.508,.142,18)
    for x in (-.653,.653):
        box(x,.104,.499,.156,.163,.838,19)
    box(0,.077,.908,1.754,.186,.227,24)
    for i in range(5):
        x=(i-2)*.314
        disk(x,-.041,.925,.057,28)
        eye(x,-.103,.866,.092)
        points=[(x,-.109,.805),(x,-.109,.487),(x+.056,-.109,.378),
                (x+.157,-.109,.401),(x+.19,-.109,.544)]
        for a,b in zip(points,points[1:]):
            rod(a,b,.037,16,6)


def stretcher():
    for y in (-.367,.367):
        box(0,y,.076,2.188,.133,.152,18)
        for s in (-1,1):
            x=s*.916
            rod((x,y,.083),(s*.683,y,.691),.102,20)
            rod((s*.21,y,.079),(s*.693,y,.643),.053,19)
    for x in (-.688,.688):
        rod((x,-.478,.663),(x,.488,.663),.122,24,10)
        disk(x,-.469,.664,.129,27)
    for y in (-.227,0,.227):
        box(0,y,.784,1.423,.143,.048,22)
    rod((.673,-.531,.676),(.974,-.531,.919),.059,27)
    rod((.955,-.506,.912),(.955,-.694,.912),.067,16,6)


items = {
    blocks: ("Sheave block cabinet", "tackle cabinet", (1.892,1.733,.696),(-4.5,1.5,0,0)),
    webbing: ("Web sling tree", "fabric hanging", (1.423,2.12,.883),(-1.5,1.5,0,0)),
    spreader: ("Four eye spreader", "lifting beam", (2.331,2.01,.61),(1.5,1.5,0,0)),
    net: ("Gathered freight net", "rope mesh", (1.263,2.199,1.179),(4.5,1.5,0,0)),
    comb: ("Hook comb", "hooks iron", (1.71,1.017,.503),(-4.5,-1.5,0,0)),
    cask: ("Cask lifting jaws", "clamp barrel", (1.616,1.54,.809),(-1.5,-1.5,0,0)),
    pallet: ("Slatted pallet sling", "rope deck", (1.979,1.959,1.157),(1.5,-1.5,0,0)),
    stretcher: ("Webbing stretcher", "strap crank", (2.178,.963,.893),(4.5,-1.5,0,0)),
}
route = [(-5.936,0),(5.936,0)]
