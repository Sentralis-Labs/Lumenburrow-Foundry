"""Magical vertical transport fixtures, captured at different operations."""
from math import sin, cos, pi
from source.mesh import box, loft, palette, pot, rod

category = "structure"
theme = ["fantasy","archive","magic"]
D, O, H, B, G, W, V, L, J, A, R = range(len(palette),len(palette)+11)
palette.extend("2d1930 512535 864336 99602e d59240 fce8ac 512681 9161d5 d89ee9 46b9af c0395c".split())
sides = (-1,1)


def seal(x,y,z,r,c):
    rod((x,y,z),(x,y-.048,z),r,c,8)


def shard(x,y,z,r,h,c):
    pot(x,y,z,[(0,r*.214),(.29*h,r),(.612*h,r), (h,.141*r)],c,5)


def crest(x,y,z,r):
    seal(x,y,z,r,B)
    seal(x,y-.042,z,r*.73,V)
    rod((x,y-.081,z),(x,y-.122,z),r*.417,W,4)


title = "Library Folio Transport"


def payload(x,y,z,c):
    for h in (.012,.114):
        box(x,y,z+h,.412,.314,.024,c)
    box(x,y,z+.061,.382,.284,.091,W)
    box(x-.188,y,z+.063,.044,.296,.097,c)
    box(x+.111,y,z+.128,.049,.347,.019,G)


def spiral():
    # Spiraling chain of book pads borne by one gilded auger.
    pot(0,0,0,[(0,.639),(.141,.639),(.243,.421)],O,10)
    pot(0,0,.176,[(0,.154),(2.645,.154)],B,10)
    for i in range(9):
        a = i*1.091
        x,y,z = .544*cos(a),.544*sin(a),.32+.274*i
        rod((0,0,z),(x,y,z),.061,G,6)
        box(x,y,z+.079,.513,.42,.074,V)
        if i in (1,4,5,8):
            payload(x,y,z+.113,R if i%2 else A)
        pot(0,0,z-.041,[(0,.172),(.071,.172)],D,8)
    shard(0,0,2.784,.197,.433,A)


def ascent():
    # A magical suspension cradle slides on parallel violet inlays.
    box(0,0,.114,1.604,.908,.228,D)
    for s in sides:
        x = s*.626
        box(x,.073,1.466,.151,.151,2.551,O)
        box(x,-.023,1.478,.081,.047,2.328,L)
        for z in (.263,1.015,2.641):
            box(x,.037,z,.243,.232,.183,G)
        rod((x,.038,2.695),(0,.038,3.157),.102,B)
        rod((x,0,1.085),(s*.302,0,.914),.069,B)
    crest(0,.047,3.051,.197)
    box(0,-.041,.94,.802,.564,.098,V)
    box(0,-.334,.942,.776,.069,.106,G)
    for i in range(3):
        payload(0,-.078,.978+i*.135,[R,O,A][i])
    for x in (-.291,0,.291):
        shard(x,0,.193,.108,.524,A)


def post():
    # Dispatch satchel with winglets flared on a launch perch.
    pot(0,0,0,[(0,.53),(.128,.53),(.209,.308)],D,8)
    box(0,0,.637,.183,.182,.945,B)
    box(0,0,1.066,.613,.429,.101,G)
    box(0,0,1.281,.523,.368,.412,H)
    payload(.019,0,1.426,V)
    box(0,-.186,1.377,.573,.092,.177,B)
    crest(0,-.227,1.316,.099)
    for s in sides:
        rod((.219*s,0,1.21),(.911*s,.061,1.847),.06,G)
        for j in range(4):
            x = .279+j*.141
            z = 1.281+j*.128
            rod((x*s,.018,z),((x+.316+j*.018)*s,.013,z+.07+j*.033),.076,W if j%2 else J)
        rod((.226*s,.012,.988),(0,.012,.647),.066,O)


def chute():
    # Inclined return cradle with stepped page stops.
    for s in sides:
        box(.369*s,0,.091,.151,1.607,.182,O)
        box(.369*s,.647,1.082,.137,.108,2.013,D)
        rod((.369*s,-.663,.106),(.369*s,.64,1.332),.056,B)
        rod((.369*s,-.691,.487),(.369*s,.674,2.027),.091,G)
    box(0,.651,2.064,1.152,.264,.236,V)
    crest(0,.511,2.082,.14)
    for i in range(7):
        box(0,-.602+i*.196,.481+i*.221,.713,.202,.187,O if i%2 else H)
    box(0,-.721,.39,.913,.472,.154,B)
    box(0,-.902,.542,.893,.099,.206,G)
    payload(0,-.692,.459,A)


def fork():
    pot(0,0,0,[(0,.476),(.111,.476)],D,8)
    for i in range(4):
        pot(0,0,.097+.339*i,[(0,.228-i*.042),(.377,.228-i*.042)],O if i%2 else V,8)
        pot(0,0,.383+.339*i,[(0,.26-i*.042),(.081,.26-i*.042)],G,8)
    box(0,0,1.496,.803,.184,.144,B)
    for s in sides:
        box(.339*s,0,1.693,.098,.114,.493,V)
        rod((.339*s,0,1.912),(.101*s,0,2.16),.062,G,6)
        box(.089*s,0,2.192,.078,.581,.081,G)
    payload(0,0,2.227,R)
    seal(0,-.152,.649,.126,A)


def shuttle():
    # Capsule tube with a cutaway delivery hatch.
    pot(0,0,0,[(0,.518),(.152,.518),(.236,.328)],D,10)
    for z,h in [(.171,.52),(1.572,.826)]:
        pot(0,0,z,[(0,.344),(h,.344)],V,12)
        for t in (z,z+h-.042):
            pot(0,0,t,[(0,.394),(.092,.394)],G,12)
    for s in sides:
        box(s*.304,.099,1.166,.083,.112,.99,B)
    box(0,.243,1.161,.472,.116,.921,D)
    pot(0,-.052,.68,[(0,.273),(.573,.273)],H,8)
    box(0,-.341,.996,.137,.141,.346,B)
    crest(0,-.403,.997,.104)
    pot(0,-.052,1.247,[(0,.301),(.138,.189)],A,8)
    pot(0,0,2.399,[(0,.244),(.176,.244)],D,8)


def claw():
    # Retrieval tongs in a suspended pose for lifting sealed parcels.
    box(0,.213,.096,1.239,.654,.192,O)
    box(0,.383,1.256,.211,.235,2.294,H)
    rod((0,.386,1.813),(0,-.375,2.312),.082,B)
    box(0,-.056,2.362,.207,1.318,.131,D)
    pot(0,-.491,1.837,[(0,.056),(.517,.056)],G,8)
    seal(0,-.422,1.858,.144,V)
    for s in sides:
        rod((0,-.492,1.87),(.373*s,-.492,1.561),.059,G)
        rod((.373*s,-.492,1.561),(.258*s,-.492,1.173),.059,B)
        box(.192*s,-.492,1.174,.227,.166,.081,G)
    box(0,-.492,1.344,.437,.323,.274,A)
    box(0,-.492,1.364,.084,.346,.339,V)
    crest(0,-.661,1.343,.078)


def buffer():
    box(0,0,.101,1.058,.872,.202,D)
    for s in sides:
        box(.427*s,0,.573,.131,.129,.986,O)
        shard(.427*s,0,1.043,.103,.272,J)
    # Spring bed and wing guides arrest a descending parcel.
    for i in range(20):
        def at(j):
            a = pi*j/3
            return (.227*cos(a),.227*sin(a),.177+j*.03)
        rod(at(i),at(i+1),.035,G,6)
    box(0,0,.782,.798,.633,.124,V)
    for s in sides:
        rod((.362*s,0,.826),(.679*s,0,1.317),.078,B)
        box(.638*s,0,1.291,.16,.706,.133,W)
    payload(0,0,.839,A)
    crest(0,-.297,.791,.101)


items = {
    spiral: ("Rising folio carousel","spiral dispatch",(1.316,2.851,1.354),(-3,1.824,0,0)),
    ascent: ("Crystal lift cradle","suspension", (1.469,2.974,.863),(-1,1.824,0,0)),
    shuttle: ("Capsule transfer tube","sealed hatch",(.787,2.443,.774),(1,1.824,0,0)),
    claw: ("Retrieval tongs","parcel grab",(.957,2.317,1.25),(3,1.824,0,0)),
    chute: ("Stepped return chute","slide",(1.017,2.057,1.543),(-3,-1.797,0,0)),
    fork: ("Telescoping shelf fork","raise",(.767,2.213,.714),(-1,-1.797,0,0)),
    post: ("Winged dispatch satchel","launch perch",(1.592,1.674,.677),(1,-1.797,0,0)),
    buffer: ("Spring landing buffer","receiver",(1.221,1.263,.748),(3,-1.797,0,0)),
}
route = [(-4.5,0),(4.5,0)]
