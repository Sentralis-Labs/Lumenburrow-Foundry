"""Miniature Port Cliff Neighborhoods. Modular game scenery."""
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

title = "Miniature Port Cliff Neighborhoods"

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

def twins():
    shore()
    ledge(0,.051,.41,.74,.489)
    for s in sides:
        tile(s*.181,.064,.41,.311,.331,.254)


def rotunda():
    shore()
    pot(0,0,.138,[(0,.421),(.287,.344)],18,8)
    pot(0,0,.416,[(0,.259),(.263,.259)],22,8)
    pot(0,0,.678,[(0,.289),(.241,.046)],29,8)
    for i in range(8):
        a=tau*i/8
        box(.243*cos(a),.243*sin(a),.554,.063,.059,.123,17)


def tiers():
    shore()
    for i in range(3):
        x=(i-1)*.254
        y=i*.093-.101
        z=.291+.181*i
        ledge(x,y,z,.243,.319)
        tile(x,y,z,.211,.232,.19)


def bridge():
    shore()
    for s in sides:
        ledge(s*.292,0,.468,.202,.419)
        tile(s*.292,.068,.468,.173,.227,.269)
    box(0,0,.447,.496,.189,.051,30)
    box(0,0,.514,.431,.039,.097,16)


def belvedere():
    shore()
    ledge(0,.127,.471,.641,.361)
    tile(0,.122,.471,.519,.277,.256)
    box(0,-.132,.471,.701,.228,.052,30)
    for s in sides:
        rod((s*.282,-.224,.47),(s*.282,-.058,.238),.04,17)
    box(0,-.216,.537,.679,.028,.117,22)


def yard():
    shore()
    ledge(0,.068,.362,.667,.554)
    for s in sides:
        tile(s*.238,.112,.362,.173,.311,.199)
    box(0,-.182,.426,.551,.058,.141,22)
    pot(0,.057,.354,[(0,.069),(.214,.056),(.332,.015)],24,6)


def turret():
    shore()
    ledge(0,.094,.394,.593,.501)
    tile(-.092,.084,.394,.318,.281,.211)
    box(.179,.071,.619,.221,.223,.537,22)
    box(.179,.071,.871,.279,.261,.119,24)
    pot(.179,.071,.913,[(0,.181),(.231,.033)],30,6)


def arcade():
    shore()
    ledge(0,.128,.319,.718,.318)
    for i in range(5):
        box((i-2)*.139,-.097,.329,.054,.129,.372,22)
    box(0,0,.509,.697,.328,.062,20)
    tile(0,.026,.529,.572,.273,.242)

items = {
    twins: ("Twin eaves row","coastal tile",(1.032,0.8,.946),(-1.35,1.071,0,0)),
    rotunda: ("Cliff council dome","coastal tile",(1.032,0.919,.946),(-0.45,1.071+.3*3**.5,0,0)),
    tiers: ("Rising roof district","coastal tile",(1.032,0.979,.946),(0.45,1.071,0,0)),
    bridge: ("Bridge cottages","coastal tile",(1.032,0.873,.946),(1.35,1.071+.3*3**.5,0,0)),
    belvedere: ("Overlook balcony","coastal tile",(1.032,0.863,.946),(-1.35,-1.071,0,0)),
    yard: ("Cypress courtyard","coastal tile",(1.032,0.697,.946),(-0.45,-1.071-.3*3**.5,0,0)),
    turret: ("Copper roof manor","coastal tile",(1.032,1.144,.946),(0.45,-1.071,0,0)),
    arcade: ("Clifftop colonnade","coastal tile",(1.032,0.907,.946),(1.35,-1.071-.3*3**.5,0,0)),
}
route = [(-2.029,0),(2.029,0)]
