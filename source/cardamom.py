from source.mesh import box, rod, pot, loft, palette
from math import sin, cos, pi

palette.extend("47272b 704134 995733 bd7540 d79b59 f5ce87 415332 75863e b1bd52 db4b2e ef9922 305d5e".split())
theme = ["rural","farm","spice"]
category = "structure"


def leaf(x,y,z,t,l,w,h,c):
    def ring(u,v,b):
        return [(x+l*u*cos(t)-a*v*sin(t),y+l*u*sin(t)+a*v*cos(t),z+b+d)
                for a,d in [(-1,-.008),(1,-.008),(1,.008),(-1,.008)]]
    loft([ring(0,.009,0),ring(.45,w,h*.8+.044),ring(1,.005,h)],c)


title = "Cardamom Terraces and Curing House"


def clump():
    pot(0,0,0,[(0,.41),(.122,.417),(.186,.33)],17,10)
    for i in range(4):
        t=i*pi/2
        x,y=.185*cos(t),.185*sin(t)
        h=.851+.163*(i%3)
        rod((x,y,.137),(x*1.54,y*1.54,h),.029,23,4)
        for j in range(2):
            leaf(x*(1.54-j*.148),y*(1.54-j*.09),h-j*.224-.033,t+(-1)**j*.693,.477,.085,.168-j*.092,22+j%3)


def panicle():
    pot(0,0,0,[(0,.171),(.136,.133)],18,6)
    for i in range(3):
        t=i*pi*2/3
        x,y=cos(t)*.393,sin(t)*.393
        rod((0,0,.063),(x,y,.204),.023,23,4)
        for j in range(3):
            f=.36+.291*j
            pot(x*f,y*f,.053+.131*f,[(0,.022),(.058,.057),(.124,.018)],24-j%2,4)
    for i in range(3):
        leaf(0,0,.102,i*2.094,.22,.06,.423,22+i%2)


def terrace():
    box(0,0,.17,2,1,.34,17)
    for i in range(7):
        box((i-3)*.283,-.489,.164,.281,.157,.328,6+i%2)
    for s in (-1,1):
        box(.946*s,0,.361,.108,1,.092,19)
        rod((.946*s,.371,.38),(.946*s,.371,1.874),.061,19,6)
        rod((.946*s,-.361,.38),(.946*s,-.361,1.758),.061,19,6)
        box(0,.368*s,1.743,2,.092,.103,18)
    for i in range(12):
        x=(i-5.5)*.163
        box(x,0,1.821,.092,.961,.069,22 if i%3 else 23)


def furnace():
    box(0,0,.477,1.462,1.127,.954,18)
    box(0,-.561,.346,.696,.071,.476,16)
    for j in range(7):
        box((j-3)*.088,-.609,.351,.034,.061,.38,6)
    box(0,-.644,.195,.754,.161,.076,5)
    for s in (-1,1):
        box(s*.604,-.562,.466,.166,.088,.897,19)
        pot(s*.614,.417,.913,[(0,.113),(.956,.101),(1.023,.157)],6,8)
    for i in range(3):
        box(0,-.118,.99+i*.159,1.153,.821,.163,17)
        box(0,-.543,1+i*.159,.266,.046,.046,20)
    box(0,-.076,1.443,1.336,.939,.123,27)


def rake():
    box(0,0,.046,.527,.098,.092,18)
    for i in range(8):
        box((i-3.5)*.066,-.093,.027,.024,.173,.054,20)
    rod((0,0,.05),(0,.232,1.36),.032,19,8)
    box(0,.222,1.346,.266,.091,.059,17)


def tray():
    for i in range(10):
        box((i-4.5)*.091,0,.024,.069,.444,.048,20)
    for s in (-1,1):
        box(0,.189*s,.068,.956,.059,.087,18)
    for j in range(3):
        for i in range(7):
            pot((i-3)*.103,(j-1)*.091,.042,[(0,.022),(.041,.039),(.089,.019)],23+(i+j)%2,6)


def drum():
    for s in (-1,1):
        box(.349*s,0,.343,.132,.196,.686,17)
        box(.349*s,0,.033,.171,.734,.066,18)
    rod((-.484,0,.628),(.552,0,.628),.061,16,8)
    for j in (-1,1):
        rod((j*.231,0,.628),(j*.273,0,.628),.321,19,12)
    for i in range(12):
        y=.284*cos(i*pi/6)
        z=.628+.284*sin(i*pi/6)
        rod((-.241,y,z),(.241,y,z),.056,20,6)
    box(.541,0,.511,.06,.06,.281,6)
    rod((.529,0,.376),(.684,0,.376),.036,17,8)


def grading():
    box(0,0,.178,1.226,.612,.356,18)
    for i in range(3):
        x=(i-1)*.379
        box(x,-.043,.366,.336,.467,.049,17)
        for j in range(4):
            pot(x+(j%2-.5)*.136,.061-(j//2)*.186,.381,[(0,.042),(.061,.061),(.115,.028)],22+i,8)
        box(x,-.311,.192,.201,.027,.079,21)
    for i in range(4):
        box((i-1.5)*.382,0,.406,.032,.603,.152,19)


categories={"clump":"vegetation","panicle":"vegetation","rake":"tool","drum":"equipment"}
items = {
    clump: ("Cardamom reed clump","crop",None,(-3.77,1.61,0,0)),
    panicle: ("Low pod cluster","seed",None,(-1.21,1.61,0,0)),
    terrace: ("Slatted shade terrace","shelter",(2,0.34,1),(1.29,1.61,0,0)),
    furnace: ("Cardamom tray kiln","curing",(1.423,1.418,1.086),(3.75,1.61,0,0)),
    rake: ("Pod turning rake","tool",None,(-3.77,-1.66,0,0)),
    tray: ("Slatted pod tray","drying",None,(-1.21,-1.66,0,0)),
    drum: ("Husk polishing drum","polishing",(0.84,0.864,0.633),(1.29,-1.66,0,0)),
    grading: ("Green pod grades","sorting",(1.21,0.424,0.58),(3.75,-1.66,0,0)),
}
route = [(-5.442,0),(5.442,0)]
