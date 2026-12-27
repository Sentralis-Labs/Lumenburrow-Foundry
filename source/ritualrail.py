from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("161421 252239 373449 4b485b 666273 908690 c7b8ae eaddbf 44354a 5c303d 922d49 ca3f55 ee9361 eaca8f 174448 26706b 54bca6 173052 37467c 6873b7 8d659f".split())
theme = ["gothic","civic","scenery"]
category = "structure"


title = "Gothic Processional Rails and Dividers"


def spike(x,y,z,h):
    pot(x,y,z,[(0,.106),(.071,.124),(h*.53,.074),(h,.009)],19,6)
    pot(x,y,z+h*.319,[(0,.116),(.051,.116)],29,6)


def crest(x,y,z,r):
    rod((x,y,z),(x,y-.079,z),r,29)
    rod((x,y-.073,z),(x,y-.122,z),r*.767,26)


def rail(opening=False):
    for s in (-1,1):
        x=s*1.363
        box(x,0,.118,.27,.431,.236,18)
        box(x,0,.611,.159,.213,1.019,19)
        spike(x,0,1.061,.502)
        box(s*1.146,0,.847,.708,.164,.108,20)
        if opening:
            box(s*.893,0,1.184,.223,.279,2.368,18)
            crest(s*.893,-.121,1.286,.143)
    if not opening:
        box(0,0,.841,1.646,.139,.09,20)
        box(0,0,.176,2.739,.176,.146,18)


def portal():
    rail(True)
    for s in (-1,1):
        rod((s*.883,0,2.317),(0,0,2.873),.089,20)
        spike(s*.893,0,2.319,.497)
    crest(0,-.051,2.774,.217)


def entry():
    rail(True)
    box(0,0,2.392,2.229,.337,.247,24)
    for i in range(5):
        x=(i-2)*.394
        spike(x,0,2.488,.657-abs(x)*.422)
        crest(x,-.157,2.397,.141)


def tracery():
    rail()
    for i in range(6):
        x=(i-2.5)*.438
        for s in (-1,1):
            rod((x+s*.216,0,.174),(x,0,.646),.047,21)
            rod((x,0,.624),(x+s*.216,0,.834),.047,21)


def velvet():
    rail()
    for i in range(3):
        x=(i-1)*.873
        for s in (-1,1):
            rod((x,0,.376),(x+s*.436,0,.836),.081,26,8)
        box(x,0,.301,.114,.089,.268,29)


def hymn():
    rail()
    for i in range(9):
        x=(i-4)*.277
        h=1.047+.32*(1-abs(i-4)/4)
        box(x,0,h*.5+.118,.074,.096,h,18)
        spike(x,0,h+.091,.364)


def standard():
    rail()
    for x in (-.786,.786):
        box(x,0,1.063,.134,.167,1.971,18)
        box(x,0,1.63,.667,.079,.812,26)
        rod((x-.41,0,2.042),(x+.41,0,2.042),.044,29,8)
        crest(x,-.038,1.639,.211)
        spike(x,0,2.016,.511)
    box(0,0,.527,2.676,.073,.642,24)


def lamps():
    rail()
    for x in (-1.054,0,1.054):
        box(x,0,.78,.103,.115,1.286,19)
        pot(x,0,1.341,[(0,.085),(.115,.211),(.167,.221)],29,8)
        pot(x,0,1.472,[(0,.157),(.284,.157),(.384,.043)],28,6)
    for x in (-.516,.516):
        crest(x,-.051,.849,.174)


def panels():
    rail()
    for i in range(4):
        x=(i-1.5)*.647
        box(x,0,.522,.614,.114,.617,17)
        crest(x,-.048,.517,.287)
        for s in (-1,1):
            rod((x+s*.254,0,.209),(x,0,.733),.038,21)


proxies={k:[proxy(s*1.116,1.19,0,.768,2.38,.358) for s in (-1,1)]+
           [proxy(0,2.534,0,1.49,.564,.212)] for k in ("portal","entry")}


items = {
    portal: ("Pointed aisle gate","arch",None,(-4.5,2.89,0,0)),
    entry: ("Five finial entrance","court",None,(-1.5,2.89,0,0)),
    tracery: ("Stone knot rail","weave",(3,1.09,0.31),(1.5,2.89,0,0)),
    velvet: ("Velvet swag barrier","cord",(3,1.09,0.31),(4.5,2.89,0,0)),
    hymn: ("Spired choir screen","spike",(3,1.7,0.31),(-4.5,-2.89,0,0)),
    standard: ("Twin banner partition","cloth",(3,2.11,0.31),(-1.5,-2.89,0,0)),
    lamps: ("Votive lamp divider","light",(3,1.74,0.33),(1.5,-2.89,0,0)),
    panels: ("Garnet inlay balusters","gem",(3,1.09,0.31),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
