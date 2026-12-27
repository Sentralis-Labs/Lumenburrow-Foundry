"""Commercial Broilers and Roasting Stations. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("181f21 242e33 455057 666e74 979fa2 cad2cb ededdf fff4d3 16382b 276353 428c84 85a991 963f20 b86d2a e5a336 ffd871".split())
theme = ["commercial","kitchen","catering"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Commercial Broilers and Roasting Stations"


def plinth():
    box(0,0,.069,1.481,.854,.138,17)
    box(0,0,.506,1.581,.948,.748,20)
    box(0,0,.894,1.6,.995,.052,21)


def dial(x,z):
    rod((x,-.456,z),(x,-.503,z),.081,17,10)
    rod((x,-.496,z),(x,-.521,z),.057,29,8)
    box(x,-.525,z+.021,.017,.016,.059,23)

def drawers():
    plinth()
    for i in range(3):
        z = .256+i*.239
        box(0,-.481,z,1.475,.038,.202,25)
        box(0,-.523,z,.841,.079,.053,21)


def fuel():
    plinth()
    for s in sides:
        for i in range(5):
            box(.504*s,-.486,.291+.113*i,.401,.049,.052,18)
    box(0,-.481,.518,.431,.061,.625,25)
    dial(0,.557)


def oven():
    plinth()
    box(0,-.49,.491,1.432,.061,.623,17)
    box(0,-.523,.466,1.238,.025,.41,18)
    for i in range(3):
        box(0,-.541,.344+i*.123,1.126,.017,.019,20)
    box(0,-.541,.748,1.332,.067,.071,22)


def warmer():
    plinth()
    for s in sides:
        box(.442*s,-.49,.443,.607,.062,.562,26)
        for i in range(6):
            box(.442*s,-.531,.237+.077*i,.489,.038,.029,21)
    dial(0,.616)
    dial(0,.374)


def salamander():
    box(0,0,.068,1.204,.761,.136,21)
    box(0,.294,.451,1.141,.153,.856,20)
    box(0,0,.866,1.249,.798,.249,22)
    for i in range(9):
        box((i-4)*.118,-.036,.721,.049,.613,.067,29)
        box((i-4)*.118,0,.152,.043,.706,.041,17)
    for s in sides:
        rod((s*.442,-.38,.864),(s*.442,-.451,.864),.069,17,8)


def spit():
    box(0,0,.063,1.397,.727,.126,19)
    for s in sides:
        box(s*.578,0,.612,.136,.52,1.146,21)
    for i in range(3):
        z = .323+i*.329
        rod((-.686,0,z),(.686,0,z),.037,20,8)
        for s in sides:
            rod((s*.292,0,z-.131),(s*.292,0,z+.131),.045,17)
            for t in sides:
                rod((s*.292,0,z+t*.106),(s*.191,0,z+t*.106),.022,19)


def grill():
    box(0,0,.101,1.132,.741,.202,21)
    for i in range(13):
        box((i-6)*.079,0,.212,.048,.653,.034,17)
    rod((-.541,.312,.223),(.541,.312,.223),.082,18,8)
    for s in sides:
        rod((s*.412,.311,.215),(s*.412,-.216,.619),.066,17)
    box(0,-.214,.619,1.093,.112,.078,19)
    loft([[(x,y,z) for x,y,z in ((-.457,-.188,.596),(.457,-.188,.596),(.457,.293,.24),(-.457,.293,.24))],
          [(x,y+.067,z+.084) for x,y,z in ((-.457,-.188,.596),(.457,-.188,.596),(.457,.293,.24),(-.457,.293,.24))]],20)


def lamps():
    box(0,0,.039,1.398,.687,.078,21)
    box(0,-.021,.097,1.256,.547,.066,29)
    for s in sides:
        box(.61*s,.261,.527,.076,.084,.979,19)
    box(0,.267,1.016,1.357,.109,.099,18)
    for i in range(3):
        x=(i-1)*.421
        rod((x,.266,1.021),(x,0,1.021),.047,20)
        pot(x,0,.769,[(0,.182),(.154,.093),(.261,.057)],26,10)
        pot(x,0,.722,[(0,.117),(.066,.132)],31,8)

items = {
    drawers: ("Grease collection drawers","drip tray",(1.6,.92,.99),(-2.4,1.280,0,0)),
    fuel: ("Burner intake base","vent cabinet",(1.6,.92,.995),(-0.8,1.280,0,0)),
    oven: ("Windowed roasting chamber","oven",(1.6,.92,.995),(0.8,1.280,0,0)),
    warmer: ("Plate warmer compartments","hot storage",(1.6,.92,.995),(2.4,1.280,0,0)),
    salamander: ("Overhead radiant broiler","salamander",(1.249,.991,.798),(-2.4,1.280,0.92,0)),
    spit: ("Triple fork rotisserie","roasting spit",(1.397,1.185,.727),(-0.8,1.280,0.92,0)),
    grill: ("Raised contact grill","ridges",(1.132,.68,.741),(0.8,1.280,0.92,0)),
    lamps: ("Carving station lamps","heated board",(1.398,1.068,.687),(2.4,1.280,0.92,0)),
}
route = [(-2.8,0),(2.8,0)]
