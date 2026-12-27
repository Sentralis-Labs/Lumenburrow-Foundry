from math import sin, cos, tau
from source.mesh import box, rod, pot, loft, palette

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["medieval", "infirmary", "village"]
category = "structure"


def brass(x,y,z,r):
    rod((x,y+.034,z),(x,y-.047,z),r,29,8)
    rod((x,y-.036,z),(x,y-.074,z),r*.39,17,6)

title = "Infirmary Heating and Bed Warmers"


def jacket():
    # Plaster heat jacket, tile bands and an enclosed front grate.
    pot(0,0,0,[(0,.563),(.156,.563),(.239,.445),(1.58,.445)],21,10)
    for z in (.211,.933,1.513):
        pot(0,0,z,[(0,.491),(.102,.491)],24,10)
        for i in range(10):
            a=tau*i/10
            box(.476*cos(a),.476*sin(a),z+.048,.063,.063,.068,29)
    pot(0,0,1.59,[(0,.506),(.226,.238),(.607,.238)],18,10)
    pot(0,0,2.136,[(0,.291),(.121,.291)],17,10)
    box(0,-.426,.568,.564,.181,.551,16)
    box(0,-.518,.571,.428,.046,.369,28)
    for x in (-.142,-.047,.047,.142):
        box(x,-.556,.573,.039,.06,.407,17)
    brass(0,-.428,1.266,.167)


def pans():
    box(0,0,.074,1.424,.593,.148,17)
    for x in (-.608,.608):
        box(x,.08,.896,.105,.151,1.741,18)
    for z in (.328,1.502):
        box(0,.063,z,1.305,.186,.095,19)
    for i in (-1,0,1):
        x=i*.41
        rod((x,-.073,.407),(x,-.073,1.713-.092*abs(i)),.044,17,8)
        rod((x,-.072,1.386),(x,-.072,1.514),.071,25,8)
        rod((x,.012,.39),(x,-.144,.39),.186,18,12)
        rod((x,-.139,.39),(x,-.184,.39),.153,29,10)
        for j in range(5):
            a=j*tau/5
            rod((x+.092*cos(a),-.183,.39+.092*sin(a)),
                (x+.092*cos(a),-.199,.39+.092*sin(a)),.02,17,6)


def flask():
    # Stoneware warmers held in individual felt-lined pockets.
    box(0,0,.062,1.072,.535,.124,17)
    for x in (-.465,.465):
        box(x,0,.406,.077,.462,.727,19)
    rod((-.491,0,.744),(.491,0,.744),.051,18,8)
    for y in (-.223,.223):
        box(0,y,.206,.965,.067,.199,24)
    for i in range(3):
        x=(i-1)*.286
        pot(x,0,.111,[(0,.11),(.281,.131),(.37,.056),(.419,.056)],21+i%2,8)
        pot(x,0,.514,[(0,.061),(.078,.061)],29,8)
        pot(x,0,.311,[(0,.135),(.056,.135)],24,8)


def canopy():
    # Arched rib cage to hold the linen clear in a fantasy warming scene.
    for y in (-.346,.346):
        box(0,y,.039,1.375,.087,.078,17)
    for x in (-.547,-.187,.187,.547):
        for i in range(8):
            def curve(j):
                a=tau*j/16
                return (x,.346*cos(a),.05+.441*sin(a))
            rod(curve(i),curve(i+1),.033,19)
        for side in (-1,1):
            box(x,side*.346,.076,.082,.099,.091,29)
    rod((-.641,0,.482),(.641,0,.482),.036,24,8)
    for y in (-.244,.244):
        rod((-.563,y,.357),(.563,y,.357),.027,25,6)


def kiln():
    # Removable soapstone blocks within a plaster warming niche.
    box(0,0,.113,1.422,.931,.226,17)
    box(0,.179,.606,1.199,.421,.917,21)
    for x in (-.566,.566):
        box(x,-.132,.627,.136,.537,.887,21)
    for z in (.311,.624,.937):
        box(0,-.122,z,1.158,.609,.079,18)
    for i in (-1,0,1):
        for j in (0,1):
            x=i*.326
            z=.456+j*.313
            box(x,-.221,z,.287,.421,.218,30 if i!=j else 31)
            box(x,-.439,z,.181,.051,.077,29)
    box(0,0,1.099,1.371,.966,.137,24)
    box(0,0,1.198,1.193,.762,.086,21)
    box(0,.117,1.317,.913,.493,.177,21)
    for x in (-.311,0,.311):
        brass(x,-.124,1.315,.05)


def carousel():
    pot(0,0,0,[(0,.396),(.143,.396),(.204,.139)],17,10)
    pot(0,0,.157,[(0,.097),(1.61,.081)],18,8)
    pot(0,0,1.707,[(0,.161),(.131,.161),(.251,.056)],29,8)
    for i in range(5):
        a=tau*i/5
        x,y=cos(a),sin(a)
        rod((0,0,1.631),(.551*x,.551*y,1.484),.047,19,6)
        p,q=.461*x,.461*y
        rod((p-.176*y,q+.176*x,1.477),(p+.176*y,q-.176*x,1.477),.049,17,8)
        for j in range(3):
            t=(j-1)*.113
            box(p+t*y,q-t*x,1.117,.141,.141,.767,23+(j+i)%3)
            box(p+t*y,q-t*x,.817,.144,.144,.063,21)
    pot(0,0,.176,[(0,.294),(.371,.294),(.478,.141)],28,8)


def shield():
    for x in (-.704,.704):
        box(x,0,.068,.159,.71,.136,17)
        box(x,0,.777,.093,.118,1.503,18)
        pot(x,0,1.467,[(0,.076),(.106,.085),(.176,.03)],29,6)
    for z in (.288,1.397):
        box(0,0,z,1.401,.115,.116,19)
    for i in range(7):
        x=(i-3)*.182
        for side in (-1,1):
            loft([[(x,-.167,z),(x+.088*side,0,z),(x+.067*side,.042,z),(x,-.121,z)]
                  for z in ((.317,1.391) if side>0 else (1.391,.317))],29 if side>0 else 19)
    box(0,-.162,.897,1.273,.073,.097,24)
    for x in (-.489,0,.489):
        brass(x,-.197,.897,.064)


def trolley():
    # Covered ember carrier on two short axles.
    for x in (-.469,.469):
        rod((x,-.439,.147),(x,.439,.147),.043,16,8)
        for y in (-.389,.389):
            rod((x,y-.049,.147),(x,y+.049,.147),.147,17,10)
            brass(x,y,.147,.056)
        box(x,0,.233,.107,.662,.183,17)
    box(0,0,.352,1.258,.679,.087,18)
    box(-.064,0,.599,.947,.572,.434,16)
    for x in (-.433,-.248,-.063,.122,.307):
        box(x,-.297,.559,.057,.048,.218,28)
    box(-.064,0,.831,1.033,.622,.079,19)
    box(-.064,0,.913,.699,.442,.107,29)
    for y in (-.25,.25):
        rod((.498,y,.359),(.783,y,1.032),.046,18,6)
    rod((.773,-.342,1.021),(.773,.342,1.021),.057,24,8)


items = {
    jacket: ("Plaster heat jacket", "tile grate", (1.081,2.21,1.057),(-4.5,1.5,.125,0)),
    pans: ("Perforated warming pans", "rack brass pans", (1.316,1.717,.472),(-1.5,1.5,.125,0)),
    carousel: ("Blanket warming carousel", "linen hanging", (1.018,1.813,1.024),(1.5,1.5,.125,0)),
    shield: ("Pleated heat reflector", "brass shield", (1.473,1.53,.41),(4.5,1.5,.125,0)),
    kiln: ("Soapstone warming niche", "blocks recess", (1.376,1.293,.922),(-4.5,-1.5,.125,0)),
    canopy: ("Arched linen cradle", "bed ribs", (1.327,.478,.742),(-1.5,-1.5,.125,0)),
    flask: ("Stoneware warmer carrier", "felt flask", (1.021,.709,.502),(1.5,-1.5,.125,0)),
    trolley: ("Covered ember trolley", "transport warming", (1.255,.956,.786),(4.5,-1.5,.125,0)),
}
route = [(-5.936,0),(5.936,0)]
route_height = 1.045
