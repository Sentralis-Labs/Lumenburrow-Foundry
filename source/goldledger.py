from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])



from source.collision import box as proxy
theme=["painted","medieval","exchange"]


def coin(x,y,z,r):
    rod((x,y+.051,z),(x,y-.061,z),r,27,12)
    rod((x,y-.055,z),(x,y-.075,z),r*.813,23,12)
    rod((x,y-.067,z),(x,y-.088,z),r*.545,27,4)

title="Painted Money Changer Furniture"
category="furniture"


def desk(w,d,h):
    for x in (-w*.409,w*.409):
        for y in (-d*.366,d*.366):box(x,y,h/2,.094,.092,h,20)
        box(x,0,.159,.106,d*.846,.072,22)
    box(0,0,.153,w*.869,.072,.077,21)
    box(0,0,h-.1,w*.913,d*.84,.13,24)
    box(0,0,h,w,d,.09,22)


def exchange():
    desk(1.81,.837,.871)
    box(0,0,.919,1.619,.691,.019,25)
    for j in range(4):
        u=(j-1.5)*.383
        for k in range(1+j):pot(u,-.034,.924+.044*k,[(0,.111),(.046,.111)],27 if k%2 else 23,7)
        box(u,.286,.958,.282,.106,.062,31)


def scales():
    desk(1.439,.626,.783)
    paint(0,0,.817,[(0,.144),(.111,.132),(.143,.053),(.859,.036)],[[24,25],[27],[27,23]],7)
    box(0,0,1.592,1.101,.067,.076,27)
    for s in (-1,1):
        for t in (-1,1):
            rod((s*.417,0,1.593),(s*.417,t*.173,1.212),.012,20,5)
        pot(s*.417,0,1.077,[(0,.101),(.148,.217)],27,8)
    pot(-.417,0,1.218,[(0,.084),(.085,.057)],18,7)


def beads():
    box(0,0,.074,1.17,.54,.148,21)
    for s in (-1,1):box(s*.474,0,.686,.078,.156,1.32,24)
    box(0,0,1.344,1.098,.197,.097,22)
    for j in range(5):
        z=.334+.211*j
        rod((-.474,0,z),(.474,0,z),.021,23,5)
        for k in range(4):
            u=-.336+k*.147 if k<=j else .347-(3-k)*.147
            box(u,0,z,.122,.117,.138,29 if k>j else 27)


def chest():
    box(0,0,.328,1.354,.671,.656,24)
    for j in range(5):box((j-2)*.252,-.344,.315,.238,.031,.539,25)
    for k in range(4):
        box(0,0,.689+.081*k,1.332,.712-.106*k,.092,20+k%2)
    for s in (-1,1):
        box(.448*s,0,.352,.137,.746,.704,17)
        for k in range(4):box(.448*s,0,.694+.081*k,.137,.749-.106*k,.101,17)
        for v in (.118,.516):box(s*.448,-.38,v,.064,.023,.064,27)
    coin(0,-.39,.594,.163)


def registry():
    desk(1.63,.757,.848)
    for s in (-1,1):
        box(s*.271,-.062,.942,.535,.493,.114,28)
        box(s*.263,-.062,1.014,.507,.459,.052,31)
        for j in range(5):box(s*.265,-.195+.07*j,1.039,.356,.013,.007,20)
    pot(.691,.194,.884,[(0,.091),(.131,.119),(.192,.077)],16,8)
    rod((.691,.194,1.036),(.821,.231,1.479),.024,23,6)
    rod((.756,.212,1.291),(.819,.23,1.487),.058,31,6)


def drawers():
    box(0,0,.715,1.223,.484,1.43,20)
    for j in range(5):
        for k in (-1,0,1):
            box(k*.389,-.246,.179+j*.265,.359,.097,.232,24+(k+j)%2)
            box(k*.389,-.312,.179+j*.265,.156,.056,.057,27)
    box(0,0,1.467,1.321,.583,.094,22)
    box(0,0,.056,1.271,.535,.112,21)


items={
    exchange:("Coin sorting table","coins",(1.795,.975,.832),(-2.753,1.954,0,0)),
    scales:("Assay balance","scale",(1.416,.964,.623),(0,1.954,0,0)),
    beads:("Counting frame","abacus",(1.053,1.341,.317),(2.753,1.954,0,0)),
    chest:("Reinforced strongbox","chest",(1.321,.951,.736),(-2.753,-1.954,0,0)),
    registry:("Open ledger desk","ledger",(1.616,1.024,.749),(0,-1.954,0,0)),
    drawers:("Coin drawer cabinet","drawers",(1.222,1.496,.578),(2.753,-1.954,0,0)),
}
route=[(-4.626,0),(4.626,0)]
