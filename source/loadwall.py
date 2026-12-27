from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("20292f 3c4b51 647681 95a3a5 bdc8c6 e4e1d6 305365 426e81 914c34 c07b46 d8aa55 973830 418679 555c42 778154 48413b".split())
theme = ["realism","outfitting","scenery"]
category = "structure"


title = "Realism Loadout Preparation Walls"


def module():
    box(0,.109,1.05,1.2,.083,2.1,17)
    box(0,.048,1.081,1.176,.042,1.999,20)
    for x in (-.539,.539):
        box(x,.018,1.039,.041,.044,1.993,18)
        for z in (.173,.563,1.048,1.53,1.893):
            rod((x,-.014,z),(x,.011,z),.013,16,6)
    box(0,.012,.044,1.191,.122,.088,16)


def tray(z):
    box(0,-.189,z,1.031,.441,.047,18)
    box(0,-.405,z+.033,1.03,.024,.091,19)
    for x in (-.413,.413):
        rod((x,.041,z-.278),(x,-.327,z),.022,17)


def fit():
    module()
    tray(.842)
    box(0,.009,1.443,.599,.076,1.093,16)
    box(0,-.037,1.444,.549,.049,1.037,19)
    for x in (-.404,.404):
        for i in range(15):
            box(x,.016,1.022+i*.062,.087 if i%5==0 else .043,.034,.009,16)


def belt():
    module()
    for i in range(3):
        z=.621+i*.573
        box(0,-.021,z,.906,.104,.214,29)
        for x in (-.331,.331):
            box(x,-.126,z,.237,.158,.292,30)
            box(x,-.22,z+.067,.224,.043,.101,29)
            box(x,-.249,z,.057,.022,.108,16)
        box(0,-.081,z,.148,.041,.111,18)


def checklist():
    module()
    box(-.161,0,1.393,.594,.076,1.056,18)
    for i in range(7):
        z=.97+.131*i
        box(-.201,-.042,z,.439,.032,.103,21)
        box(.066,-.049,z,.062,.039,.062,28 if i<5 else 25)
    for z in (.774,1.141,1.508):
        box(.334,-.043,z,.271,.161,.197,22)
        box(.334,-.136,z,.184,.033,.054,20)
    tray(.619)


def radios():
    module()
    for z in (.622,1.42):
        tray(z)
        for i in range(4):
            x=(i-1.5)*.233
            box(x,-.211,z+.107,.206,.239,.168,17)
            box(x,-.182,z+.242,.138,.117,.278,16)
            box(x,-.246,z+.269,.087,.041,.063,23)
            rod((x+.048,-.163,z+.356),(x+.048,-.163,z+.531),.012,16,6)
            box(x,-.338,z+.133,.056,.031,.021,28)


def staging():
    module()
    for x in (-.403,.403):
        box(x,-.166,.418,.137,.331,.813,17)
    tray(.841)
    box(0,-.169,.881,.724,.377,.034,29)
    box(0,-.019,1.921,1.019,.124,.147,17)
    box(0,-.121,1.907,.883,.093,.076,21)
    for x in (-.289,0,.289):
        box(x,-.093,1.273,.254,.241,.141,22)


def brace():
    module()
    for x in (-.239,.239):
        for z in (.693,1.517):
            box(x,-.056,z,.343,.193,.489,29)
            for y in (-.143,-.163):
                box(x,y,z,.201,.054,.321,31)
            for offset in (-.148,.148):
                box(x,-.144,z+offset,.376,.139,.046,16)
            box(x,-.178,z,.167,.076,.17,18)


def bottles():
    module()
    tray(.788)
    tray(1.534)
    for z in (.801,1.547):
        for i in range(4):
            x=(i-1.5)*.223
            pot(x,-.224,z,[(0,.083),(.244,.083),(.309,.052)],23 if i%2 else 29,10)
            pot(x,-.224,z+.291,[(0,.054),(.067,.054)],16,10)


def wipe():
    module()
    box(0,-.161,.264,.951,.411,.515,18)
    for x in (-.218,.218):
        box(x,-.369,.279,.408,.027,.432,19)
        box(x,-.394,.384,.167,.031,.041,16)
    tray(1.137)
    for x in (-.341,.341):
        box(x,-.127,1.684,.054,.321,.194,17)
    rod((-.368,-.197,1.685),(.368,-.197,1.685),.037,16,8)
    rod((-.298,-.197,1.685),(.298,-.197,1.685),.14,21,12)
    box(0,-.324,1.521,.576,.016,.316,21)


proxies={k:[proxy(0,1.05,(d-.15)/2,1.2,2.1,d+.15)] for k,d in
         zip("fit belt checklist radios staging brace bottles wipe".split(),(.42,.27,.42,.42,.42,.23,.42,.42))}


items = {
    fit: ("Mirror sizing wall","height",None,(-1.8,1.59,0,0)),
    belt: ("Utility belt board","pouches",None,(-0.6,1.59,0,0)),
    checklist: ("Equipment issue board","record",None,(0.6,1.59,0,0)),
    radios: ("Handset charge wall","comms",None,(1.8,1.59,0,0)),
    staging: ("Lit staging counter","prep",None,(-1.8,-1.59,0,0)),
    brace: ("Protective pad rack","padding",None,(-0.6,-1.59,0,0)),
    bottles: ("Hydration bottle wall","flask",None,(0.6,-1.59,0,0)),
    wipe: ("Kit cleaning panel","towels",None,(1.8,-1.59,0,0)),
}
route = [(-2.99,0),(2.99,0)]
