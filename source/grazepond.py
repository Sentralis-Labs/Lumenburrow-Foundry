from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["farm","pasture","rural"]
category = "structure"


title = "Pasture Pond Access and Bank Protection"


def bank():
    box(0,0,.056,3,2.438,.112,17)
    box(0,.49,.131,3,1.455,.058,23)
    box(0,-.699,.194,3,1.04,.24,19)
    box(0,-.795,.336,3,.847,.07,24)


def steps():
    bank()
    for i in range(3):
        y=.249*i-.342
        h=.377-.073*i
        box(0,y,h/2,1.638,.259,h,30)
        for s in (-1,1):
            box(s*.859,y,h-.056,.123,.264,.211,7)


def gravel():
    bank()
    for i in range(6):
        for j in range(4):
            x=(i-2.5)*.441
            y=(j-1.119)*.284
            pot(x,y,.132,[(0,.251),(.16-.027*j,.197),(.269-.064*j,.146)],30+i%2,6)


def arms():
    bank()
    for s in (-1,1):
        for i in range(3):
            x=s*(.952-.167*i)
            y=-.877+.687*i
            box(x,y,.671,.123,.124,1.302,18)
        for z in (.644,1.171):
            rod((s*.952,-.877,z),(s*.618,.497,z),.071,20)
    box(0,.49,.232,1.297,.113,.286,17)


def crib():
    bank()
    for i in range(4):
        rod((-1.5,-.104,.241+.133*i),(1.5,-.104,.241+.133*i),.082,18,8)
    for i in range(5):
        x=(i-2)*.638
        box(x,.021,.417,.094,.108,.681,17)
        pot(x,.311,.137,[(0,.292),(.216,.197),(.314,.121)],30,6)


def marsh():
    bank()
    for i in range(7):
        x=.388*(i-3)
        y=.106+.14*(i%2)
        pot(x,y,.144,[(0,.286),(.136,.179)],18,6)
        for j in (-1,0,1):
            rod((x,y,.246),(x+j*.184,y+.123,.739+.251*((j+i)%3)),.042,24+j)
    for x in (-1.186,0,1.186):
        box(x,-.39,.766,.095,.11,.962,18)
    rod((-1.229,-.39,1.186),(1.229,-.39,1.186),.036,20)


def floatbed():
    bank()
    for x in (-.957,.957):
        rod((x,-.207,.277),(x,.986,.277),.146,30,10)
    for i in range(6):
        box(0,.007+.166*i,.43,2.193,.162,.096,19+i%2)
    for x in (-1.097,1.097):
        box(x,-.293,.697,.127,.131,.948,17)
        rod((x,-.316,1.047),(x*.913,.694,.447),.027,21,6)


def guard():
    bank()
    for i in range(6):
        x=(i-2.5)*.491
        box(x,-.038,.684,.107,.102,1.206,17)
        box(x,-.038,1.293,.137,.133,.078,21)
    for z in (.449,.814,1.137):
        box(0,-.087,z,3,.095,.118,18)
    for i in range(5):
        rod(((i-2.5)*.491,-.035,.434),((i-1.5)*.491,-.035,1.111),.049,19)


def intake():
    bank()
    pot(0,.581,.129,[(0,.41),(.112,.41),(.17,.361)],30,12)
    pot(0,.581,.291,[(0,.302),(.039,.302)],16,10)
    for i in range(5):
        box((i-2)*.134,.577,.349,.068,.553,.049,7)
    rod((0,.631,.221),(0,-.537,.526),.083,30,8)
    box(0,-.594,.607,.539,.436,.541,24)
    box(0,-.594,.891,.619,.513,.098,18)



items = {
    steps: ("Submerged stone steps","approach",(3,0.38,2.43),(-4.5,2.89,0,0)),
    gravel: ("Gravel hoof apron","ford",(3,0.42,2.43),(-1.5,2.89,0,0)),
    arms: ("Tapered drinking lane","guide",(3,1.3,2.43),(1.5,2.89,0,0)),
    crib: ("Log bank revetment","shore",(3,0.75,2.43),(4.5,2.89,0,0)),
    marsh: ("Protected reed buffer","margin",(3,1.26,2.43),(-4.5,-2.89,0,0)),
    floatbed: ("Float supported pad","pontoon",(3,1.16,2.43),(-1.5,-2.89,0,0)),
    guard: ("Shore exclusion rail","fence",(3,1.33,2.43),(1.5,-2.89,0,0)),
    intake: ("Screened pond intake","pump",(3,0.94,2.43),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
