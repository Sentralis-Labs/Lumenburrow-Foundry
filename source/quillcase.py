from source.mesh import pot,rod,box,faces,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])



theme=["painted","tudor","books"]


def bindings(x,y,z,n,w,seed):
    for j in range(n):
        u=x+w*(j-(n-1)/2)
        h=w*(2.57+.25*((seed+3*j)%6))
        box(u,y,z+h/2,w*.963,w*1.713,h,[24,28,18,25,20][(seed+j)%5])
        for t in (.194,.847):
            box(u,y-w*.858,z+t*h,.82*w,.008,.127*w,23)


def knob(x,y,z,r):
    rod((x,y,z),(x,y-.063,z),r,27,7)

title="Painted Bookseller Displays"
category="structure"


def book(x,y,z,w,c):
    box(x,y,z+w*.091,w,w*1.28,w*.182,c)
    box(x,y,z+w*.184,w*.913,w*1.228,w*.063,23)
    box(x,y,z+w*.269,w,w*1.28,w*.107,c)
    box(x,y,z+w*.321,w*.683,w*.987,w*.022,27)
    box(x,y,z+w*.335,w*.578,w*.862,w*.016,c)


def rack():
    paint(0,0,0,[(0,.526),(.169,.501),(.244,.173),(1.946,.147)],[[19,20],[21],[18]],10)
    for i in range(3):
        z=.351+.529*i
        paint(0,0,z,[(0,.742),(.101,.708)],[[20,21]],8)
        for s in (-1,1):
            bindings(0,s*.397,z+.101,5,.103,i)
    knob(0,0,1.937,.111)


def case():
    box(0,0,.137,2.218,.741,.274,19)
    for s in (-1,1):
        box(.988*s,0,1.176,.154,.531,2.089,20)
        box(.988*s,-.272,1.291,.088,.047,1.721,27)
    box(0,0,2.21,2.176,.641,.143,19)
    for j in range(4):
        z=.251+j*.486
        box(0,0,z,1.907,.518,.093,19)
        bindings(0,-.121,z+.0465,9,.109,j)


def folio():
    paint(0,0,0,[(0,.517),(.138,.526),(.272,.147),(1.012,.093),(1.174,.438)],[[19,20],[21],[20],[19,20]],8)
    box(0,0,1.213,1.28,.932,.097,19)
    box(0,0,1.287,1.16,.812,.051,28)
    for x in (-.276,.276):
        box(x,0,1.354,.526,.778,.091,23)
        for j in range(7):
            w=.407 if j%3 else .278
            box(x,-.294+j*.093,1.402,w,.018,.01,18 if j!=6 else 29)
    box(0,-.264,1.326,.035,.824,.012,29)


def chest():
    box(0,0,.29,1.322,.813,.58,19)
    box(0,0,.622,1.413,.91,.114,20)
    box(0,.389,.96,1.276,.11,.696,18)
    for j in range(3):book((j-1)*.418,-.034,.679,.375,[28,25,18][j])
    for x in (-.427,.427):
        box(x,-.412,.291,.087,.051,.582,17)
        knob(x,-.429,.484,.063)
    box(0,.317,1.027,1.134,.048,.43,24)
    for j in range(5):box((j-2)*.184,.281,1.019,.119,.034,.19,27)


def scrolls():
    box(0,0,.104,1.559,.516,.208,19)
    for s in (-1,1):box(s*.642,0,.922,.136,.398,1.669,20)
    for i in range(3):
        z=.283+.501*i
        box(0,0,z,1.337,.492,.113,19)
        for j in range(4):
            x=(j-1.5)*.268
            h=.266+.041*((i+j)%3)
            pot(x,0,z+.0565,[(0,.101),(h,.104)],23,7)
            pot(x,0,z+.148,[(0,.11),(.051,.114)],28 if j%2 else 24,7)
    box(0,0,1.81,1.553,.533,.118,19)


def window():
    for j in range(4):
        h=.211+j*.166
        y=(j-1.5)*.46
        box(0,y,h/2,1.428,.46,h,19+j%2)
        for k in range(3):
            book((k-1)*.426,y,h,.312,[18,24,28,30][(j+k)%4])


items={
    rack:("Octagon book carousel","rack",(1.161,1.872,1.177),(-3,2.063,0,0)),
    case:("Oak folio shelves","shelf",(2.131,2.265,.643),(0,2.063,0,0)),
    folio:("Illuminated folio","lectern",(.918,1.386,.843),(3,2.063,0,0)),
    chest:("Travelling book chest","chest",(1.329,.807,.818),(-3,-2.063,0,0)),
    scrolls:("Parchment pigeonholes","scroll",(1.435,1.798,.502),(0,-2.063,0,0)),
    window:("Stepped binding display","display",(1.409,.559,1.802),(3,-2.063,0,0)),
}
route=[(-4.83,0),(4.82,0)]
