"""Shared maintenance fixtures for a stepped townhouse courtyard."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["townhouse","courtyard","utility"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("34282b 694038 9c5d3f bd7738 efcf9d f8e8bf 1d403c 3d725b d89b3e 4e5461 66858b ad4937".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)

title = "Shared Courtyard Utilities"


def sweeper():
    # A push sweeper and bristle drum sit ahead of the debris box.
    for s in sides:
        x=.573*s
        rod((x-.082,0,.254*cos(pi/8)),(x+.082,0,.254*cos(pi/8)),.254,D,8)
        rod((x-.099,0,.254*cos(pi/8)),(x+.099,0,.254*cos(pi/8)),.158,T,8)
        rod((x,0,.286),(x,.797,1.119),.053,H,6)
        rod((x,0,.277),(x,-.43,.218),.043,I)
    rod((-.677,.791,1.113),(.677,.791,1.113),.066,O)
    box(0,.12,.313,1.041,.746,.394,F)
    box(0,.129,.521,1.079,.761,.064,S)
    rod((-.611,-.412,.222),(.611,-.412,.222),.132,O,8)
    for i in range(-5,6):
        x=i*.086
        rod((x-.037,-.414,.211*cos(pi/8)),(x+.037,-.414,.211*cos(pi/8)),.211,P if i%2 else T,8)


def brooms():
    # Long tools hang above a fitted spill pan.
    box(0,0,.071,1.486,.716,.142,S)
    box(0,-.273,.138,1.337,.113,.142,T)
    for s in sides:
        box(.613*s,.228,.866,.107,.119,1.594,H)
        rod((.613*s,-.27,.083),(.613*s,.242,.661),.052,O)
    box(0,.153,1.322,1.406,.222,.165,F)
    for i in range(3):
        x=(i-1)*.438
        rod((x,.016,.381),(x,.016,1.753+i*.21),.043,O)
        box(x,.038,1.311,.156,.223,.083,G)
        if i<2:
            pot(x,.016,.218,[(0,.161),(.281,.096),(.31,.056)],P if i else T,8)
            pot(x,.016,.411,[(0,.124),(.052,.108)],C,8)
        else:
            box(x,.026,.354,.344,.08,.31,I)
            box(x,-.117,.214,.339,.33,.054,B)


def mats():
    # A patterned rug looped over the beating rail.
    for s in sides:
        box(.966*s,0,.073,.186,.836,.146,H)
        box(.966*s,0,1.019,.134,.148,1.984,S)
        rod((s*.965,-.363,.118),(s*.965,0,.751),.063,F)
    rod((-1.149,0,1.864),(1.149,0,1.864),.089,T)
    box(-.163,0,1.941,1.161,.274,.093,P)
    for s in sides:
        box(-.163,.103*s,1.36,1.152,.066,1.099,C)
    for x in (-.572,-.166,.243):
        rod((x,-.133,1.368),(x,-.168,1.368),.177,P,4)
        stud(x,-.152,1.368,.099)
    for z in (.923,1.794):
        box(-.166,-.139,z,1.139,.036,.065,T)
    for i in range(10):
        box(-.681+.116*i,-.097,.767,.055,.053,.126,P)
    rod((.527,0,1.883),(.527,0,1.172),.043,O)
    for s in sides:
        rod((.527,0,1.184),(.527+s*.153,0,.971),.031,H)
        rod((.527+s*.153,0,.978),(.527,0,.783),.031,H)


def grit():
    # Lidded bin with an inset front scoop hatch.
    box(0,0,.089,1.424,.932,.178,O)
    loft([[(x*w,y*d,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for z,w,d in [(.148,.493,.366),(1.111,.719,.488)]],F)
    box(0,0,1.126,1.554,1.058,.131,S)
    box(0,-.432,.512,.683,.191,.412,O)
    box(0,-.541,.534,.581,.075,.292,I)
    box(0,-.594,.567,.374,.109,.061,G)
    box(0,-.569,.283,.831,.541,.098,H)
    for s in sides:
        rod((.183*s,0,1.172),(.183*s,0,1.362),.037,H)
    rod((-.204,0,1.347),(.204,0,1.347),.046,T)


def buckets():
    for s in sides:
        box(s*.951,0,.096,.203,.846,.192,O)
        box(s*.951,.127,.847,.131,.128,1.512,S)
        rod((s*.951,.086,1.544),(0,.086,1.852),.071,H,4)
    box(0,.123,1.513,2.203,.192,.162,T)
    for i in range(-1,2):
        x=i*.581
        rod((x,.166,1.489),(x,-.207,1.489),.046,G)
        pot(x,-.121,.393,[(0,.047),(.433,.247)],C,10)
        pot(x,-.121,.805,[(0,.262),(.084,.262)],O,10)
        for s in sides:
            rod((x+s*.219,-.129,.867),(x,-.129,1.526),.027,I)
        pot(x,-.121,.674,[(0,.19),(.057,.218)],W,10)


def ash():
    # Separate hot ash slot and removable collecting tray.
    pot(0,0,0,[(0,.526),(.189,.512)],O,8)
    pot(0,0,.137,[(0,.418),(.911,.417)],P,8)
    pot(0,0,1.015,[(0,.513),(.124,.513)],H,8)
    for s in sides:
        box(s*.367,0,1.262,.088,.196,.429,I)
    pot(0,0,1.439,[(0,.638),(.322,.161)],T,8)
    pot(0,0,1.728,[(0,.134),(.159,.079)],S,8)
    box(0,-.376,.417,.546,.14,.348,D)
    box(0,-.461,.432,.439,.137,.244,I)
    stud(0,-.516,.446,.059)
    for i in range(-1,2):
        box(.111*i,-.407,.808,.048,.066,.162,O)


def logs():
    # Splitting block with offcuts and kindling stored on the same runner.
    box(0,0,.109,1.987,.983,.218,O)
    pot(-.526,0,.196,[(0,.424),(.534,.356)],H,8)
    pot(-.526,0,.717,[(0,.335),(.042,.317)],P,8)
    box(-.528,0,.827,.249,.084,.197,I)
    rod((-.531,0,.877),(-1.112,0,1.381),.047,T)
    for s in sides:
        box(.499+s*.429,0,.72,.092,.702,1.113,S)
    for j in range(4):
        for i in range(3):
            x=.489+.233*(i-1)
            z=.327+j*.212
            rod((x,-.402,z),(x,.366,z),.124,T if i%2 else H,7)
            rod((x,-.424,z),(x,-.391,z),.094,P,7)


def lamp():
    # Shared oil lamp filling stand with two waiting lanterns.
    box(0,0,.096,1.367,.692,.192,S)
    box(0,.171,1.134,.242,.131,1.941,H)
    box(0,0,.773,1.447,.622,.139,T)
    pot(0,0,.82,[(0,.174),(.321,.222),(.528,.122),(.641,.091)],F,8)
    pot(0,0,1.413,[(0,.118),(.101,.118)],G,8)
    box(0,.026,1.977,1.376,.166,.121,O)
    for s in sides:
        x=s*.509
        rod((x,0,1.69),(x,0,2.039),.036,I)
        pot(x,0,1.158,[(0,.169),(.102,.17)],D,6)
        pot(x,0,1.227,[(0,.114),(.351,.116)],G,6)
        pot(x,0,1.545,[(0,.189),(.156,.069)],I,6)
        for t in sides:
            box(x+t*.122,0,1.428,.031,.041,.398,D)
        rod((.079*s,.116,.417),(.581*s,.116,.758),.046,F)


items = {
    sweeper: ("Push yard sweeper","roller",(1.257,.743,1.189),(-4.5,1.967,0,0)),
    brooms: ("Shared broom cradle","dustpan",(1.418,1.669,.522),(-1.5,1.967,0,0)),
    mats: ("Rug beating rail","mat",(2.111,1.996,.464),(1.5,1.967,0,0)),
    grit: ("Courtyard grit bin","scoop",(1.416,1.192,1.149),(4.5,1.967,0,0)),
    buckets: ("Fire bucket rail","conical pails",(2.024,1.679,.626),(-4.5,-1.967,0,0)),
    ash: ("Hooded ash receiver","drawer",(.945,1.654,.96),(-1.5,-1.967,0,0)),
    logs: ("Kindling store and block","offcuts",(1.954,1.043,.951),(1.5,-1.967,0,0)),
    lamp: ("Lantern refill stand","lighting",(1.336,1.942,.592),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
