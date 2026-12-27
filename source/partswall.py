from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("182225 30383c 526065 758689 a5b4b4 d3d9d2 12332f 204e42 316b55 58916d 633e30 91603e b78151 d7ab71 91242b d64837".split())
category="structure"
theme=["workshop","fasteners","storage"]


title="Hardware Bins and Dispensers"


def wall():
    box(0,0,.082,2.018,.986,.164,22)
    box(0,.357,1.235,1.977,.163,2.358,27)
    for x in (-.938,.938):
        box(x,.252,1.246,.143,.186,2.389,23)


def bin(x,y,z,w,d,h,c):
    box(x,y,z,w,d,.066,c)
    for s in (-1,1):
        box(x+s*(w-.059)/2,y,z+h/2,.059,d,h,c)
    box(x,y+d/2-.033,z+h/2,w,.066,h,c)
    box(x,y-d/2+.031,z+h*.257,w,.066,h*.531,c)


def pockets():
    wall()
    for i in range(4):
        for j in range(3):
            x=(j-1)*.581
            z=.242+i*.553
            bin(x,-.047,z,.547,.701,.409,23+(i+j)%2)
            if (i+j)%2:
                for dx in (-.102,.103):
                    pot(x+dx,-.103,z+.011,[(0,.073),(.293,.071),(.299,.106),(.367,.106)],20,6)


def hooks():
    wall()
    for i in range(5):
        x=(i-2)*.355
        for z in (.626,1.297,1.978):
            rod((x,.301,z),(x,-.365,z),.047,19)
            box(x,-.349,z,.113,.097,.174,31)
            for j in range(1+i%3):
                rod((x,.105-j*.138,z),(x,.199-j*.138,z),.129,20,6)


def spools():
    wall()
    for z in (.591,1.314,2.018):
        for x in (-.442,.442):
            rod((x,.316,z),(x,-.418,z),.096,17,8)
            rod((x,.187,z),(x,-.293,z),.228,19,10)
            for y in (-.312,.188):
                rod((x,y-.057,z),(x,y+.043,z),.316,24,10)
            box(x+.177,-.093,z-.206,.096,.126,.431,20)


def chute():
    wall()
    for i in range(3):
        x=(i-1)*.548
        loft([[(x+a*w,y+.092,z) for a,y in ((-1,-.221),(1,-.221),(1,.214),(-1,.214))]
              for w,z in ((.117,.62),(.239,1.549),(.239,2.251))],23+i%2)
        box(x,-.139,1.897,.282,.059,.409,19)
        box(x,-.001,.693,.272,.328,.263,17)
        box(x,-.204,.673,.151,.237,.137,31)
        bin(x,-.094,.198,.516,.774,.297,28)


def tier():
    for x in (-.969,.969):
        box(x,0,.064,.192,1.524,.128,18)
        rod((x,-.606,.074),(x,.556,1.43),.109,22)
        box(x,.529,.707,.153,.183,1.414,22)
    for i in range(3):
        y,z=-.463+i*.474,.227+i*.499
        bin(0,y,z,2.083,.527,.374,27+i)
        for x in (-.512,0,.512):
            box(x,y,z+.182,.068,.509,.392,26)


def trough():
    for x in (-.826,.826):
        box(x,0,.473,.187,.88,.946,23)
    bin(0,0,.894,2.532,1.03,.609,24)
    for i in range(5):
        y=(i-2)*.171
        rod((-.961,y,.984),(1.181,y,.984),.083,19+i%3,8)
    box(0,-.442,1.204,.531,.211,.124,31)


def wheel():
    pot(0,0,0,[(0,.723),(.13,.711),(.286,.161),(1.897,.141)],17,8)
    for z in (.556,1.311):
        pot(0,0,z,[(0,.876),(.106,.876)],23,12)
        for i in range(8):
            a=i*tau/8
            rod((0,0,z+.216),(.829*cos(a),.829*sin(a),z+.216),.163,27)
        pot(0,0,z+.099,[(0,.866),(.142,.866)],24,12)
    pot(0,0,1.79,[(0,.197),(.166,.188)],31,8)


def stud():
    box(0,0,.411,1.777,.973,.822,22)
    box(0,0,.821,1.934,1.112,.097,27)
    for i in range(6):
        x=(i-2.5)*.288
        pot(x,0,.84,[(0,.074),(.913,.074)],18,8)
        for j in range(i%4+2):
            pot(x,0,.859+j*.128,[(0,.138),(.136,.137)],20,6)
        pot(x,0,1.683,[(0,.091),(.13,.084)],31,7)
    box(0,-.486,.483,1.41,.114,.354,23)


items={
    pockets:("Open bolt pockets","pegboard",(1.981,2.341,.817),(-4.5,1.8,0,0)),
    hooks:("Hanging nut hooks","wall",(1.938,2.387,.788),(-1.5,1.8,0,0)),
    spools:("Hardware strip reels","dispensing",(1.974,2.379,.889),(1.5,1.8,0,0)),
    chute:("Gravity feed hoppers","levers",(1.927,2.376,.904),(4.5,1.8,0,0)),
    tier:("Stepped sorting bins","compartments",(2.012,1.524,1.383),(-4.5,-1.8,0,0)),
    trough:("Long stock trough","rods",(2.357,1.372,.951),(-1.5,-1.8,0,0)),
    wheel:("Radial parts pan","dividers",(1.587,1.638,1.586),(1.5,-1.8,0,0)),
    stud:("Stud dispenser island","hex",(1.823,1.386,1.016),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
