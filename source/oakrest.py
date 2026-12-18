"""Oakrest cottage. Honey oak, berry linen, peacock trim and fieldstone."""
from source.mesh import box, pot, rod


title = "Oakrest   /   Cottage interior"
sides = (-1,1)


def bed():
    for i in sides:
        box(i*.58,0,.36,.09,2.12,.17,1)
        for j in sides:
            h = .96 if j==1 else .61
            box(i*.58,j*1.03,h/2,.115,.115,h,1)
            pot(i*.58,j*1.03,h,[(0,.08),(.065,.09),(.12,.025)],3,6)
        box(0,i*1.03,.37,1.1,.09,.24,2)
    box(0,1.03,.7,1.1,.09,.4,2)
    box(0,1.03,.91,1.16,.12,.07,3)
    box(0,0,.46,1.1,1.98,.20,8)
    box(0,.72,.62,.88,.4,.14,8)
    box(0,-.29,.57,1.14,1.42,.1,9)
    for i in sides:
        box(i*.567,-.25,.45,.06,1.27,.27,9)
    for y in (-.82,-.74,.31):
        box(0,y,.624,1.14,.035,.012,15)
    for i in sides:
        for j in sides:
            rod((0,-.23+j*.16,.63),(i*.16,-.23,.63),.024,8)


def chair():
    for i in sides:
        box(i*.225,-.20,.225,.07,.07,.45,1)
        box(i*.225,.205,.55,.07,.07,1.1,1)
        pot(i*.225,.205,1.1,[(0,.05),(.08,.016)],3,6)
        box(i*.225,0,.20,.055,.41,.065,2)
    box(0,0,.452,.55,.51,.085,3)
    box(0,.205,.99,.44,.07,.13,2)
    box(0,.205,.67,.44,.07,.07,2)
    for i in (-1,0,1):
        box(i*.105,.205,.81,.06,.05,.245,11)
    # Seat the brass stud 10 mm into the front face of the upper rail.
    rod((0,.18,.99),(0,.13,.99),.055,15,4)


def table():
    for i in sides:
        x = i*.63
        box(x,0,.06,.16,.77,.12,1)
        box(x,0,.40,.105,.135,.64,2)
        box(x,0,.69,.13,.76,.10,1)
        for j in sides:
            rod((x,0,.33),(x,.31*j,.69),.06,3)
    box(0,0,.25,1.55,.085,.105,1)
    for j in range(5):
        box(0,(j-2)*.18,.78,1.86,.176,.09,2 if j%2 else 3)
    for i in sides:
        for j in sides:
            pot(i*.63,j*.36,.824,[(0,.025),(.007,.025)],5,6)


def chest():
    box(0,0,.285,1.10,.59,.49,2)
    for z in (.09,.46):
        box(0,0,z,1.16,.64,.075,1)
    box(0,0,.565,1.17,.66,.105,3)
    for i in sides:
        box(i*.405,0,.621,.088,.68,.028,5)
        for j in sides:
            box(i*.405,j*.245,.035,.13,.12,.07,1)
            box(i*.405,j*.32,.32,.09,.047,.63,5)
            for z in (.105,.465):
                rod((i*.405,j*.34,z),(i*.405,j*.356,z),.026,15,6)
    box(0,-.342,.49,.18,.044,.196,15)
    rod((0,-.365,.495),(0,-.38,.495),.035,5,6)
    box(0,-.375,.455,.025,.02,.062,5)


def bookcase():
    box(0,.164,.94,1.13,.046,1.79,0)
    for i in sides:
        box(i*.56,0,.93,.09,.42,1.86,1)
    for h in (.07,.625,1.18,1.78):
        box(0,0,h,1.16,.41,.08,2)
    box(0,0,1.86,1.31,.48,.10,3)
    for row,h in enumerate((.11,.665,1.22)):
        for j in range(6):
            x = -.431+.17*j
            if (row,j) in [(1,0),(1,1),(2,4),(2,5),(0,5)]:
                continue
            height = .30+.05*((j+2*row)%4)
            box(x,-.032,h+height/2,.157,.29,height,(11,9,3,12,1)[(j+row)%5])
            box(x,-.18,h+height*.72,.133,.012,.026,8)
    for j in range(3):
        box(-.34,-.02,.715+j*.1,.31,.28,.098,3+j%2)


def hearth():
    box(0,0,.1,1.87,.89,.20,6)
    box(0,.245,.79,1.52,.16,1.2,5)
    for i in sides:
        for j in range(4):
            box(i*.66,0,.325+.25*j,.35,.67,.242,6 if j%2 else 7)
    box(0,0,1.30,1.7,.7,.20,7)
    box(0,0,1.45,1.93,.83,.12,1)
    box(0,0,1.77,1.27,.54,.52,6)
    box(0,0,2.08,1.38,.60,.12,7)
    for i in sides:
        rod((-.42,i*.12,.27),(.42,i*.12,.27),.07,1,6)
    for i in range(5):
        h = (.35,.48,.63,.41,.31)[i]
        pot((i-2)*.145,-.04,.30,[(0,.11),(.14,.124),(h,.006)],10 if i%2 else 15,5)
    for i in sides:
        pot(i*.73,-.27,1.51,[(0,.062),(.20,.062)],8,6)
        pot(i*.73,-.27,1.71,[(0,.04),(.10,.005)],15,5)


# Name, search terms, box dimensions in glTF meters, placement in author space.
items = {
    bed: ("Berry quilt bed","linen sleep bedroom", (1.24,.62,2.17), (-2.46,.2,0,0)),
    chair: ("Spindle chair","seat dining backrest", (.53,.49,.5), (.08,-1.29,0,155)),
    table: ("Trestle dining table","oak dining surface", (1.86,.825,.90), (0,-.35,0,0)),
    chest: ("Ironbound coffer","storage lock valuables", (1.17,.635,.68), (-2.45,-1.58,0,0)),
    bookcase: ("Scribe’s bookcase","library shelf books", (1.21,1.91,.44), (-.65,1.48,0,0)),
    hearth: ("Candlelit hearth","fireplace chimney stone", (1.86,2.14,.81), (1.58,1.38,0,0)),
}
route = [(1.64,1.9),(1.64,0)]
