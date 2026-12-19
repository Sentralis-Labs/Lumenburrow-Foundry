"""Cinderfair construction recipes. Front faces -Y in author space."""
from .mesh import box, rod, pot, loft

sides = (-1, 1)


def canopy():
    for i in sides:
        for j in sides:
            x,y = i*1.28,j*.62
            box(x,y,1.12,.13,.13,2.24,1)
            box(x,y,.13,.21,.21,.26,6)
            box(x,y,2.05,.16,.16,.08,3)
            rod((x,y,1.7),(x-i*.45,y,2.2),.068,2)
        box(0,i*.62,2.235,2.8,.15,.15,2)
        box(i*1.28,0,2.46,.13,.13,.68,1)
        pot(i*1.28,0,2.78,[(0,.12),(.13,.09),(.26,.015)],15,8)
    for k in range(9):
        x = (k-4)*.34
        c = 9 if k%2==0 else 8
        for i in sides:
            roof(x,i,c)
            box(x,.93*i,2.1,.339,.045,.19,c)
            pot(x,.93*i,1.99,[(0,.04),(.06,.055)],15,6)


def roof(x,i,c):
    for y,z,v,w in [(0,2.79,.5,2.37),(.5,2.37,.94,2.18)]:
        loft([[(x+a,b*i,d+h) for a,b,d in
               [(-.17,y,z),(.17,y,z),(.17,v,w),(-.17,v,w)]][::i]
              for h in [0,.04]],c)


def counter():
    for i in range(12):
        box((i-5.5)*.18,0,.45,.175,.62,.82,1+i%2)
    for i in sides:
        box(0,i*.32,.15,2.2,.08,.13,3)
        box(0,i*.32,.74,2.2,.08,.12,0)
        for j in sides:
            box(i*1.06,j*.32,.43,.095,.12,.86,1)
    for i in range(4):
        box(0,(i-1.5)*.21,.9,2.34,.206,.08,3)


def crate():
    for k in range(5):
        box((k-2)*.14,0,.35,.136,.64,.64,2+k%2)
    for i in sides:
        for j in sides:
            box(0,i*.34,.35+j*.30,.76,.08,.1,1)
            box(i*.33,j*.34,.35,.1,.086,.50,1)
            box(i*.33,0,.35+j*.30,.1,.60,.1,1)
        rod((-.28,i*.352,.1),(.28,i*.352,.60),.065,3)


def barrel():
    pot(0,0,0,[(0,.30),(.20,.35),(.47,.37),(.74,.35),(.94,.30)],2)
    for z,r in [(.04,.33),(.23,.37),(.68,.37),(.87,.33)]:
        pot(0,0,z,[(0,r),(.056,r)],6)
    pot(0,0,.94,[(0,.27),(.01,.27)],3)
    pot(.19,0,.95,[(0,.048),(.02,.048)],0,8)


def apples():
    box(0,0,.032,.66,.48,.064,1)
    for i in sides:
        box(i*.31,0,.1445,.04,.48,.161,3)
        box(0,i*.22,.1445,.58,.04,.161,2)
    for i in range(3):
        for j in sides:
            x,y = (i-1)*.185,j*.095
            pot(x,y,.065,[(0,.06),(.11,.1),(.18,.065)],10 if i!=1 else 13,8)
            rod((x,y,.24),(x+.02,y,.285),.012,0)


def jug():
    pot(0,0,0,[(0,.12),(.07,.16),(.28,.21),(.42,.095),(.53,.095)],11)
    for z,r in [(.24,.214),(.49,.119),(.12,.185)]:
        pot(0,0,z,[(0,r),(.035,r)],15)
    pot(0,0,.53,[(0,.074),(.002,.074)],5)
    rod((.078,0,.46),(.26,0,.4),.038,12,6)
    pot(.26,0,.36,[(0,.033),(.04,.044),(.08,.032)],12,8)
    rod((.26,0,.4),(.18,0,.22),.038,12,6)


def lantern():
    pot(0,0,0,[(0,.17),(.08,.17),(.1,.12),(.42,.12),(.45,.19),(.58,.06)],5,8)
    pot(0,0,.09,[(0,.14),(.34,.14)],15,8)
    for i in sides:
        for j in sides:
            box(i*.099,j*.099,.26,.027,.027,.36,5)
        rod((i*.077,0,.56),(i*.077,0,.71),.019,6)
    box(0,0,.71,.18,.03,.03,6)


def bench():
    for i in sides:
        box(0,i*.109,.45,1.65,.213,.09,3)
        for j in sides:
            rod((i*.59,j*.18,.00817),(i*.59,j*.12,.43),.082,1)
        box(i*.59,0,.36,.16,.46,.09,2)
    box(0,0,.29,1.27,.09,.095,2)


def banner():
    pot(0,0,0,[(0,.28),(.13,.28),(.25,.14)],6,8)
    box(0,0,1.19,.088,.088,2.16,1)
    box(0,0,2.18,1.13,.09,.09,2)
    pot(0,0,2.25,[(0,.06),(.12,.13),(.32,.01)],15,6)
    box(0,-.065,1.62,.87,.035,1.14,11)
    for i in sides:
        box(i*.39,-.086,1.62,.035,.015,1.13,15)
        rod((0,-.1,1.31),(i*.208,-.1,1.63),.035,15)
        rod((0,-.1,1.95),(i*.208,-.1,1.63),.035,15)
    for x,z in [(0,1.31),(0,1.95),(.208,1.63),(-.208,1.63)]:
        rod((x,-.08,z),(x,-.145,z),.042,15,6)
    pot(0,-.07,.85,[(0,.016),(.2,.055)],15,6)


def bread():
    pot(0,0,0,[(0,.19),(.12,.25),(.17,.25),(.18,.23)],3)
    for z in [.04,.135]:
        pot(0,0,z,[(0,.23 if z<.1 else .26),(.026,.23 if z<.1 else .26)],1)
    for i in [-1,0,1]:
        height = .52-.065*abs(i)
        def center(h):
            return i*(.135+.13*(h-.14)), (h-.14)*.25
        from math import cos, sin, tau
        rings = []
        for h,r in [(.145,.058),(.21,.078),(height-.06,.078),(height-.018,.055),(height,.024)]:
            x,y = center(h)
            rings.append([(x+r*cos(j*tau/8),y+r*sin(j*tau/8),h) for j in range(8)])
        loft(rings,15)
        for h in [.245,.31,.375]:
            x,y = center(h)
            rod((x-.037,y-.06,h-.012),(x+.037,y-.06,h+.012),.021,8,6)


def fence():
    for i in sides:
        box(i*.915,0,.52,.12,.15,1.04,1)
        box(i*.915,0,.95,.14,.17,.075,6)
        pot(i*.915,0,1.04,[(0,.085),(.14,.012)],3,4)
    for h in [.27,.81]:
        box(0,0,h,1.84,.12,.14,2)
    rod((-.89,0,.27),(.89,0,.81),.075,3)


def fir():
    pot(0,0,0,[(0,.24),(.95,.14)],1,8)
    for z,r,c in [(.55,.97,14),(1.26,.79,11),(1.95,.57,12)]:
        pot(0,0,z,[(0,r*.7),(.18,r),(1.46,.015)],c,9)


def handcart():
    from math import sin, cos, tau
    # Level deck, resting on the axle and two front feet.
    for i in range(6):
        box((i-2.5)*.16,0,.49,.156,1.30,.08,2+i%2)
    rod((-.73,0,.4),(.73,0,.4),.065,5,8)
    for side in sides:
        x = side*.63
        for j in range(12):
            def arc(angle, radius, offset):
                return (x+offset, radius*cos(angle), .4+radius*sin(angle))
            a,b = j*tau/12,(j+1)*tau/12
            loft([[arc(angle,r,dx) for angle,r in [(a,.32),(a,.4),(b,.4),(b,.32)]]
                  for dx in (-.052,.052)], 1 if j%2 else 2)
            if j%2 == 0:
                rod((x,0,.4),arc(a,.34,0),.033,3)
        rod((x-side*.067,0,.4),(x+side*.085,0,.4),.105,6,8)
        rod((x+side*.085,0,.4),(x+side*.11,0,.4),.061,15,6)
        box(side*.31,-.52,.415,.08,2.24,.09,1)
        box(side*.31,-1.50,.415,.094,.29,.103,11)
        box(side*.31,-.55,.19,.09,.10,.38,1)
        for end in sides:
            box(side*.48,end*.58,.71,.08,.09,.52,1)
            box(side*.48,end*.58,.93,.09,.1,.055,6)
        for height in (.62,.82):
            box(side*.47,0,height,.06,1.32,.14,11 if height>.7 else 2)
        box(0,side*.62,.62,.88,.06,.14,2)


def balance():
    from math import sin, cos, tau
    pot(0,0,0,[(0,.15),(.045,.15),(.08,.09)],11,8)
    pot(0,0,.08,[(0,.055),(.07,.029),(.41,.029),(.46,.055)],15,8)
    box(0,0,.52,.62,.04,.042,5)
    rod((0,-.046,.52),(0,.046,.52),.047,15,8)
    pot(0,0,.55,[(0,.028),(.043,.047),(.096,.005)],15,6)
    for side in sides:
        x = .28*side
        pot(x,0,.15,[(0,.057),(.05,.135),(.066,.135)],15,10)
        pot(x,0,.216,[(0,.123),(.003,.123)],3,10)
        for j in range(3):
            angle = tau*j/3
            rod((x,0,.52),(x+.126*cos(angle),.126*sin(angle),.208),.008,6)


items = {
    handcart: ('vehicle','Teal vendor handcart','wagon cargo cart transport'),
    balance: ('equipment','Brass balance scale','vendor scales weighing pans'),
    canopy: ('structure','Striped festival shelter','awning stall shade'),
    counter: ('furniture','Plank sales counter','table shop display'),
    crate: ('storage','Braced shipping crate','box cargo stack'),
    barrel: ('storage','Iron-bound cask','ale beer cooper'),
    apples: ('food','Orchard fruit tray','apple produce vendor'),
    jug: ('pottery','Glazed cider pitcher','drink ceramic vessel'),
    lantern: ('lighting','Amber travel lantern','lamp light handle'),
    bench: ('furniture','Trestle bench','seat tavern rest'),
    banner: ('signage','Diamond pennant','flag guild marker'),
    bread: ('food','Baker’s loaf basket','bakery provision'),
    fence: ('structure','Pasture rail','boundary barrier modular'),
    fir: ('vegetation','Tiered evergreen','pine tree forest'),
}

# Ground plane x,y, elevation, rotation in degrees
layout = {
    'canopy': [(0,0,0,0)], 'counter': [(0,-.38,0,0)],
    'apples': [(-.70,-.38,.94,0)], 'bread': [(1.96,-.68,.70,0)],
    'jug': [(.84,-.44,.94,-16)], 'bench': [(-2.6,-1.6,0,-28)],
    'crate': [(1.96,-.68,0,12),(3.10,-1.47,.53,0)],
    'barrel': [(-1.93,-.28,0,0),(-2.65,.12,0,0)],
    'balance': [(.14,-.38,.94,0)], 'handcart': [(3.10,-1.47,0,0)],
    'lantern': [(-1.98,-.28,.95,0)],
    'banner': [(3.12,.18,0,18)], 'fence': [(2.28,1.39,0,0),(-2.28,1.39,0,0)],
    'fir': [(-3.96,1.55,0,0),(-2.12,2.68,0,0),(2.57,2.66,0,0)]
}
