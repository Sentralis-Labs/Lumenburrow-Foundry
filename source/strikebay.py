"""Strikebay. Compact recreational bowling alley."""
title="Strikebay   /   City lanes"
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
palette.extend("21213c 303353 475576 967453 c58550 e7ad6b f0c079 fce8ba a73752 e54d50 16576b 209797 80d5c6".split())
theme=["urban","modern"]
category="structure"


def maple():
    box(0,0,.072,4,1.732,.144,17)
    for j in range(11):
        box(0,(j-5)*.109,.162,4,.109,.076,21+(j//2)%2)
    for s in [-1,1]:
        box(0,.857*s,.132,4,.067,.186,26)
        box(0,.713*s,.132,4,.214,.071,18)


def runway():
    maple()
    for j in range(-3,4):
        x=-.8+abs(j)*.154
        for s in [-1,1]:
            rod((x,j*.15,.201),(x-.096,j*.15+s*.046,.201),.012,19)


def approach():
    box(0,0,.093,4,2.297,.186,20)
    for j in range(15):
        box(0,(j-7)*.149,.192,4,.149,.016,21+j%2)
    box(1.913,0,.199,.069,2.206,.006,24)
    for j in range(-3,4):
        pot(.095,.147*j,.199,[(0,.025),(.005,.025)],17,6)


def deck():
    maple()
    for j in range(4):
        for k in range(j+1):
            x=.063+.241*j
            y=(k-.5*j)*.273
            pot(x,y,.2,[(0,.056),(.106,.079),(.251,.037),(.316,.052),(.371,.03)],23,7)
            pot(x,y,.428,[(0,.049),(.044,.047)],25,7)
    box(1.741,0,.391,.518,1.684,.443,16)
    for s in [-1,1]:
        box(1.594,.783*s,.718,.52,.112,1.051,17)
    box(1.43,0,1.136,.463,1.661,.344,26)
    box(1.194,0,1.14,.042,1.386,.083,28)


def ball(x,y,z,c):
    pot(x,y,z,[(0,.059),(.067,.128),(.162,.129),(.223,.065)],c,9)
    for i in [-1,0,1]:
        pot(x+i*.043,y-.02+.028*(i==0),z+.217,[(0,.013),(.012,.013)],16,4)


def returner():
    box(.493,0,.369,.693,.762,.738,26)
    box(.493,0,.754,.711,.778,.149,27)
    rod((.108,0,.524),(.157,0,.524),.195,16,10)
    box(-.594,0,.183,.133,.451,.366,17)
    for s in [-1,1]:
        box(-.269,s*.097,.336,.965,.066,.075,18)
    for i in range(3):
        ball(-.592+i*.27,0,.321,[25,28,20][i])


def screen():
    pot(0,0,0,[(0,.449),(.092,.42)],17,8)
    box(0,0,.626,.224,.212,1.167,26)
    box(0,-.087,1.306,1.218,.224,.642,17)
    box(0,-.208,1.307,1.104,.042,.543,16)
    for j in range(4):
        for i in range(8):
            box((i-3.5)*.128,-.237,1.491-.127*j,.094,.019,.074,28 if (i+j)%3 else 25)
    box(0,-.303,.907,.762,.408,.104,18)
    for i in range(6):
        box((i-2.5)*.094,-.354,.964,.073,.091,.039,22 if i==0 else 27)


def rack():
    for s in [-1,1]:
        box(s*.729,0,.597,.11,.516,1.194,26)
        box(s*.729,0,.054,.186,.712,.108,17)
    for j in range(3):
        z=.217+j*.342
        for s in [-1,1]:
            box(0,s*.097,z,1.452,.068,.082,18)
        for i in range(4):
            ball((i-1.5)*.313,0,z-.009,[24,28,27,21,25][(i+2*j)%5])


items={
    approach:("Approach","foul line",None,(-4,0,0,0)),
    runway:("Lane repeat","aim arrows",None,(0,0,0,0)),
    deck:("Ten pins","pin deck",None,(4,0,0,0)),
    returner:("Ball return","track hood",(1.435,.554,.549),(-3.947,-2.514,0,0)),
    screen:("Frame console","score screen",(.711,1.414,.509),(.09,-2.618,0,0)),
    rack:("House balls","tier rack",(1.491,1.166,.442),(3.959,-2.609,0,0)),
}
proxies={
    "approach":[proxy(0,.1,0,4,.2,2.297)],
    "runway":[proxy(0,.1,0,4,.2,1.732)],
    "deck":[proxy(0,.1,0,4,.2,1.732),proxy(1.634,.751,0,.69,1.096,1.665)],
}
route=[(-5.752,0),(3.554,0)]
route_height=1.121
