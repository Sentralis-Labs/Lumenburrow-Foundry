"""Miniature Coastal Stairs and Bluff Lifts. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("222231 3a434b 49565a 6a7773 898f7e bdb798 e1cd9f ffe7b5 15524e 27857a 61b299 913b32 b6422b d76439 dd944d eab855".split())
theme = ["miniature","port","bluff"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Miniature Coastal Stairs and Bluff Lifts"

def shore():
    pot(0,0,0,[(0,.552),(.032,.6),(.058,.6)],16,6)
    pot(0,0,.058,[(0,.6),(.028,.6)],31,6)
    pot(0,0,.086,[(0,.6),(.023,.6)],17,6)
    pot(0,0,.108,[(0,.581),(.047,.568)],25,6)
    for i in range(4):
        box((i-1.5)*.136,-.374+.041*(i%2),.156,.101,.026,.011,26)


def ledge(x,y,z,w,d):
    box(x,y,(z+.108)/2,w,d,z-.152,18)
    box(x,y,z-.023,w+.014,d+.014,.046,20)


def tile(x,y,z,w,d,h):
    box(x,y,z+h/2,w,d,h,22)
    box(x,y-d/2,z+.074,.058,.018,.148,16)
    box(x+w/2,y,z+h*.667,.011,d*.41,h*.231,17)
    loft([[(x+s*a,y+t*b,z+c) for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
          for a,b,c in ((w*.554,d*.55,h),(w*.554,d*.55,h+.032),(w*.419,.017,h+.136))],28)

def stairs(x,y,z,n=6,s=1):
    for i in range(n):
        box(x+i*.084*s,y,z+i*.052,.088,.176,.086,21+i%2)


def switchback():
    shore()
    ledge(0,.193,.728,.519,.225)
    stairs(-.31,-.182,.183,7)
    stairs(.194,-.014,.539,5,-1)
    box(.203,-.104,.316,.081,.112,.361,17)
    box(.203,-.104,.47,.117,.178,.092,30)


def elevator():
    shore()
    ledge(0,.159,.684,.628,.246)
    for s in sides:
        box(s*.142,-.053,.506,.048,.072,.739,16)
    box(0,-.057,.872,.392,.211,.079,30)
    box(0,-.133,.381,.239,.211,.228,22)
    box(0,-.133,.498,.256,.237,.043,28)
    rod((0,-.128,.492),(0,-.128,.881),.019,17)


def chain():
    shore()
    ledge(.239,0,.736,.209,.384)
    rod((-.314,0,.161),(.179,0,.737),.112,17)
    for i in range(6):
        box(-.282+i*.076,0,.221+i*.086,.057,.248,.059,30)
    box(-.038,0,.546,.192,.269,.142,28)
    box(-.038,0,.611,.209,.279,.056,31)


def spiral():
    shore()
    pot(0,0,.142,[(0,.207),(.779,.194),(.822,.267)],18,8)
    for i in range(14):
        a=i*tau/14
        box(.245*cos(a),.245*sin(a),.183+i*.056,.162,.161,.067,21+i%2)
    pot(0,0,.958,[(0,.219),(.067,.221)],30,8)


def cleft():
    shore()
    for s in sides:
        ledge(s*.259,.04,.523,.231,.421)
    for i in range(9):
        box(0,-.339+i*.068,.181+i*.047,.309,.072,.072,21+i%2)
    box(0,.213,.561,.311,.121,.094,28)


def incline():
    shore()
    ledge(0,.206,.576,.49,.208)
    for s in sides:
        rod((s*.138,-.306,.131),(s*.138,.141,.597),.039,16)
    box(0,-.179,.327,.331,.174,.177,24)
    box(0,-.179,.429,.359,.201,.052,29)
    tile(0,.177,.576,.263,.161,.154)


def basket():
    shore()
    ledge(-.176,0,.679,.234,.382)
    box(-.181,0,.814,.073,.127,.331,16)
    box(.039,0,.949,.534,.082,.079,30)
    rod((.246,0,.524),(.246,0,.922),.023,17)
    pot(.246,0,.39,[(0,.101),(.184,.144)],29,8)
    box(0,0,.166,.762,.339,.072,18)


def chute():
    shore()
    ledge(0,.211,.702,.53,.197)
    for s in sides:
        rod((s*.191,-.278,.147),(s*.191,.181,.719),.053,29)
    for i in range(7):
        box(0,-.257+i*.066,.184+i*.082,.382,.074,.081,18)
    box(0,-.311,.193,.451,.129,.094,31)

items = {
    switchback: ("Folding terrace stairs","coastal tile",(1.032,0.728,.946),(-1.35,1.071,0,0)),
    elevator: ("Red hood lift","coastal tile",(1.032,0.912,.946),(-0.45,1.071+.3*3**.5,0,0)),
    chain: ("Chain haul sled","coastal tile",(1.032,0.736,.946),(0.45,1.071,0,0)),
    spiral: ("Round ascent","coastal tile",(1.032,1.025,.946),(1.35,1.071+.3*3**.5,0,0)),
    cleft: ("Cleft staircase","coastal tile",(1.032,0.608,.946),(-1.35,-1.071,0,0)),
    incline: ("Inclined cabin","coastal tile",(1.032,0.866,.946),(-0.45,-1.071-.3*3**.5,0,0)),
    basket: ("Suspended cargo bucket","coastal tile",(1.032,0.981,.946),(0.45,-1.071,0,0)),
    chute: ("Twin runner chute","coastal tile",(1.032,0.744,.946),(1.35,-1.071-.3*3**.5,0,0)),
}
route = [(-2.029,0),(2.029,0)]
