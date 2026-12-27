from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("25303a 36484c 536467 748281 94a59b dfc79e 674233 a26b42 e5a84e 155a5c 39948e 85503f".split())
theme = ["medieval","river","warehouse"]
category = "structure"


title = "River Consignment Registers"


def counter():
    box(0,0,.104,1.269,.748,.208,22)
    box(0,0,.544,1.123,.641,.723,23)
    for x in (-.486,.486):
        box(x,-.329,.538,.107,.093,.757,22)
    box(0,0,.916,1.302,.746,.124,20)
    box(0,-.337,.541,.68,.061,.276,25)
    for i in (-1,0,1):
        box(.157*i,-.379,.542,.041,.04,.17-.051*abs(i),24)


def sticks():
    counter()
    box(0,0,1.109,1.086,.424,.291,22)
    for i in range(8):
        x=(i-3.5)*.121
        h=.396+.072*(i*3%5)
        box(x,0,1.213+h/2,.076,.129,h,21)
        for j in range(1+i%4):
            box(x,-.064,1.213+h-.072*(j+1),.079,.012,.018,17)


def bills():
    for x in (-.515,.515):
        box(x,0,.949,.124,.18,1.898,22)
        box(x,0,.086,.218,.749,.172,23)
    for i in range(5):
        z=.419+i*.327
        box(0,.03,z,1.048,.178,.22,25)
        box(0,-.078,z-.071,1.048,.132,.129,23)
        for j in range(3):
            x=(j-1)*.291
            box(x,-.069,z+.036,.222,.042,.193+.063*((i+j)%2),21)
            box(x,-.134,z-.061,.072,.064,.047,24)


def token():
    counter()
    for i in range(4):
        x=(i-1.5)*.259
        pot(x,0,.956,[(0,.124),(.102,.124),(.144,.032),(.697,.032)],22,8)
        for j in range(2+(i*3)%5):
            pot(x,0,1.054+j*.084,[(0,.098),(.089,.098)],24 if i%2 else 26,8)


def ledger():
    counter()
    for i in range(4):
        y=(i-1.5)*.144
        box(0,y,1.041+.033*i,1.029,.154,.191,22)
        for x in (-.238,.238):
            box(x,y,1.151+.033*i,.463,.145,.073,21)
            for j in range(2):
                box(x,y+.051*j,1.189+.033*i,.327,.021,.007,17)
    box(0,-.307,1.098,1.183,.067,.231,23)


def rollcase():
    box(0,0,.127,1.238,.794,.254,22)
    for x in (-.508,.508):
        box(x,0,.891,.116,.676,1.421,23)
    for i in range(3):
        z=.302+i*.419
        box(0,0,z,1.127,.649,.084,22)
        for j in range(3):
            x=(j-1)*.281
            rod((x,-.369,z+.171),(x,.304,z+.171),.131,21,10)
            rod((x,-.391,z+.171),(x,-.362,z+.171),.057,27 if i==j else 25,8)
    box(0,0,1.594,1.293,.771,.137,23)


def sealbag():
    counter()
    for s in (-1,1):
        x=s*.27
        pot(x,0,.965,[(0,.182),(.133,.233),(.361,.102),(.445,.14)],25+s%2 if s>0 else 23,8)
        pot(x,0,1.303,[(0,.127),(.054,.127)],24,8)
        rod((x,-.092,1.328),(x,-.242,1.177),.032,22)
        box(x,-.234,1.184,.109,.058,.146,21)


def board():
    box(0,0,.116,1.506,.782,.232,22)
    box(0,.021,1.157,1.327,.152,2.033,25)
    for x in (-.628,.628):
        box(x,-.057,1.153,.149,.127,2.127,23)
    for i in range(6):
        z=.471+i*.275
        box(0,-.062,z,1.244,.097,.034,20)
        for j in range(4):
            if (i+j*2)%5:
                box((j-1.5)*.246,-.091,z+.109,.167,.092,.158,(21,24,26)[(i+j)%3])


def debt():
    counter()
    for x in (-.436,.436):
        box(x,.163,1.341,.139,.156,.792,22)
    rod((-.563,.157,1.649),(.563,.157,1.649),.067,24,8)
    for i in range(5):
        x=(i-2)*.147
        rod((x,.153,1.643),(x,-.107,1.382),.029,18)
        box(x,-.089,1.287,.114,.117,.284,21)
        rod((x,-.127,1.276),(x,-.168,1.276),.043,27,6)



items = {
    sticks: ("Notched debt sticks","credit",(1.31,1.9,0.75),(-3,2.18,0,0)),
    bills: ("Freight bill pockets","paper",(1.24,1.92,0.75),(-1,2.18,0,0)),
    token: ("Stacked toll markers","fees",(1.31,1.66,0.75),(1,2.18,0,0)),
    ledger: ("Inclined double ledger","accounts",(1.31,1.3,0.75),(3,2.18,0,0)),
    rollcase: ("Contract tube cabinet","deeds",(1.29,1.66,0.79),(-3,-2.18,0,0)),
    sealbag: ("Paired remittance bags","coin",(1.31,1.42,0.75),(-1,-2.18,0,0)),
    board: ("Berth assignment board","berth",(1.5,2.22,0.78),(1,-2.18,0,0)),
    debt: ("Pendant debt tags","record",(1.31,1.74,0.75),(3,-2.18,0,0)),
}
route = [(-5.442,0),(5.442,0)]
