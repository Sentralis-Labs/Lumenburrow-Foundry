from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","seaplane","lake"]


from source.collision import box as proxy

title="Retro Seaplane Terminal"
category="structure"


def frame():
    for s in (-1,1):
        box(s*1.356,0,1.364,.288,.417,2.728,18)
        for z in (.34,2.164):
            box(s*1.356,0,z,.287,.521,.087,24)
    box(0,0,2.583,3,.478,.378,17)
    box(0,-.241,2.61,2.768,.048,.077,29)


def gate():
    frame()
    for j in range(3):
        x=(j-1)*.516
        for s in (-1,1):
            rod((x-.081,-.257,2.558+s*.1),(x+.092,-.257,2.558),.04,26,6)


def window():
    frame()
    box(0,0,.493,2.443,.193,.986,22)
    box(0,0,1.631,2.481,.111,1.526,23)
    for x in (-.615,.615):
        box(x,0,1.612,.122,.229,1.611,17)
        rod((x+.114,-.059,1.711),(x+.358,-.059,2.125),.039,25,5)
    box(0,-.126,.96,2.438,.371,.116,24)


def counter():
    frame()
    box(0,0,.53,2.448,.592,1.06,18)
    box(0,-.06,1.051,2.495,.862,.103,26)
    for i in range(5):
        box((i-2)*.451,-.301,.579,.307,.048,.67,22)
    box(.622,0,1.322,.116,.175,.554,17)
    box(.622,0,1.57,.716,.143,.377,29)
    box(.622,-.078,1.57,.462,.052,.078,26)


def canopy():
    box(0,0,.182,3,3,.228,18)
    for s in (-1,1):
        box(0,s*1.406,.229,3,.188,.458,22)
        box(0,s*1.471,.328,3,.058,.091,24)
    for j in range(5):
        box(.545*(j-2),0,.321,.214,2.662,.099,19)


def pier():
    box(0,0,.179,3,2.964,.318,17)
    for s in (-1,1):
        box(s*1.269,0,.141,.436,3,.282,28)
    for j in range(10):
        box(0,(j-4.5)*.3,.369,3,.295,.092,22 if j%2 else 23)
    box(0,0,.41,.11,3,.018,26)


def screen():
    frame()
    box(0,0,1.234,2.495,.241,2.468,18)
    box(0,-.142,1.445,2.137,.097,1.337,16)
    for i in range(4):
        z=1.006+.294*i
        box(-.831,-.202,z,.152,.044,.145,28 if i==0 else 24)
        box(-.224,-.202,z,.727+.053*i,.044,.063,26)
        box(.644,-.202,z,.467,.044,.081,23)


items={
    gate:("Departure gate","gate",None,(-3,2.69,0,0)),
    window:("Lake panorama window","window",(3,2.772,.44),(0,2.69,0,0)),
    counter:("Check in bay","counter",(3,2.772,.636),(3,2.69,0,0)),
    canopy:("Terminal canopy","canopy",(3,.458,3),(-3,-2.69,0,0)),
    pier:("Pontoon deck","deck",(3,.419,3),(0,-2.69,0,0)),
    screen:("Route board wall","board",(3,2.772,.446),(3,-2.69,0,0)),
}
proxies={"gate":[proxy(s*1.356,1.197,0,.288,2.394,.44) for s in (-1,1)]+[proxy(0,2.583,0,3,.378,.478)]}
route=[(-5.439,0),(5.439,0)]
