"""Public walk above a townhouse garden."""
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("302730 513328 7d5037 a87046 d9a36a e1b578 f8e1b2 fbf0cf 153331 275145 4e765d 86a766 8f3b30 b55a34 d27b37 eea849".split())
sides = (-1,1)
theme = ["medieval","garden","townhouse"]

title = "Townhouse Upper Courts and Garden Galleries"


def arcade():
    for x in (-1.256,1.256):
        box(x,0,.133,.408,2.926,.266,18)
        for y in (-1.222,1.222):
            box(x,y,.428,.321,.336,.512,22)
            box(x,y,.608,.374,.389,.112,25)
        box(x,0,.686,.336,3,.128,17)
    for y in (-1.222,1.222):
        box(0,y,.647,2.357,.213,.191,17)
        for s in sides:
            rod((s*1.283,y,.226),(s*.677,y,.67),.112,19)


def paving():
    box(0,0,.054,3,3,.108,17)
    for i in range(11):
        y = (i-5)*.272
        box(0,y,.117,3,.267,.066,19+i%2)
    for s in sides:
        box(0,s*1.466,.088,3,.066,.092,25)
        for i in range(7):
            x = (i-3)*.43
            box(x,s*1.474,.054,.28,.052,.061,21)


def overlook():
    for x in (-1.374,0,1.374):
        box(x,0,.573,.146,.152,1.146,24)
        box(x,0,.109,.202,.208,.218,18)
        box(x,0,1.143,.205,.208,.127,20)
    for i in range(12):
        x = (i-5.5)*.222
        for s in sides:
            rod((x,0,.228),(x+s*.078,0,.852),.045,26)
        box(x,0,.494,.082,.09,.213,25)
    for z in (.188,.889):
        box(0,0,z,2.846,.123,.116,17)


def loggia():
    for s in sides:
        x = s*1.334
        box(x,0,.309,.316,.29,.618,22)
        pot(x,0,.571,[(0,.163),(.198,.128),(1.586,.112),(1.725,.163)],25,8)
        box(x,0,2.296,.317,.324,.149,18)
        rod((x,0,1.961),(s*.901,0,2.439),.104,24)
    box(0,0,2.459,3,.308,.214,18)
    for i in range(12):
        x = (i-5.5)*.24
        box(x,-.138,2.471,.114,.104,.108,21)
    box(0,0,2.65,3,.369,.2,22)


def fresco():
    box(0,0,1.339,3,.173,2.678,22)
    box(0,0,2.687,3,.221,.126,17)
    box(0,-.072,1.452,2.368,.14,1.984,24)
    box(0,-.14,1.452,2.116,.064,1.742,25)
    rod((0,-.146,1.898),(0,-.204,1.898),.294,31,12)
    for s in sides:
        rod((0,-.18,.701),(s*.781,-.18,1.882),.048,20)
        for i in range(4):
            x,z = s*(.122+.18*i),.897+.271*i
            rod((x,-.183,z),(x+s*.235,-.183,z+.086),.114,26+i%2,5)
            rod((x,-.186,z),(x-s*.148,-.186,z+.217),.082,27-i%2,5)
    box(0,-.188,.674,.717,.12,.138,20)


def lattice():
    for x in (-1.381,1.381):
        box(x,0,1.304,.193,.22,2.608,18)
    for z in (.13,.919,2.495):
        box(0,0,z,3,.208,.154,17)
    box(0,0,.516,2.646,.125,.786,22)
    for i in range(10):
        x = (i-4.5)*.25
        for sign in sides:
            rod((x+sign*.113,0,.933),(x-sign*.113,0,2.512),.042,25)
        box(x,0,1.739,.111,.092,.127,20)
    box(0,0,2.66,3,.272,.18,25)


def coping():
    box(0,0,.073,3,.443,.146,17)
    for i in range(12):
        x = (i-5.5)*.25
        loft([[(u,y,z) for y,z in [(-.316,.092),(.316,.331),(.316,.398),(-.316,.159)]]
                  for u in (x-.122,x+.122)],28+i%3)
        rod((x,-.318,.158),(x,.315,.396),.059,29+i%2,8)
    box(0,.267,.241,3,.103,.342,18)


def chime():
    box(0,0,.08,.781,.476,.16,17)
    for s in sides:
        box(s*.298,0,.874,.083,.143,1.611,25)
        rod((s*.297,0,1.303),(0,0,1.663),.064,18)
    box(0,0,1.693,.916,.271,.127,18)
    for i in range(5):
        x = (i-2)*.103
        rod((x,-.112,1.688),(x,-.112,1.169),.011,17,6)
        pot(x,-.112,.637+i*.116,[(0,.042),(.641-i*.076,.034)],31,7)
    box(0,0,.32,.679,.114,.082,18)


items = {
    arcade: ("Raised garden foundation","trestle vault",None,[(x,0,0,0) for x in (-3,0,3)]),
    paving: ("Striped gallery apron","plank floor",(3,.15,3),[(x,0,.75,0) for x in (-3,0,3)]),
    overlook: ("Fanned court balustrade","railing",(2.909,1.163,.155),(-3,-1.322,.9,0)),
    loggia: ("Twin column garden loggia","passage columns",None,(0,1.157,.9,0)),
    fresco: ("Sun and ivy mural","plaster panel",(3,2.75,.241),(-3,1.157,.9,0)),
    lattice: ("Twisted vine gallery wall","trellis screen",(3,2.75,.211),(3,1.157,.9,0)),
    coping: ("Terracotta gallery coping","roof trim",(3,.34,.533),[(x,1.157,3.65,0) for x in (-3,0,3)]),
    chime: ("Courtyard pipe chimes","bell stand",(.725,1.692,.374),(3.349,-1.075,.9,0)),
}
proxies = {
    "arcade": [proxy(s*1.256,.375,0,.388,.75,2.982) for s in sides]+[proxy(0,.647,s*1.222,2.117,.191,.213) for s in sides],
    "loggia": [proxy(s*1.334,1.167,0,.298,2.334,.292) for s in sides]+[proxy(0,2.539,0,3,.422,.347)],
}
route = [(-4.02,0),(4.11,0)]
route_height = 1.81
