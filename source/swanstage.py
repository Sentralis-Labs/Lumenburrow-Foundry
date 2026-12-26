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
palette.extend("4d3263 7e5389 b97494 f6c4bc 99b5d1 6073a1 2e365a 653f30".split())
theme=["painted","ballet","swan"]


def pearl(x,y,z,r,c=31,n=7):
    paint(x,y,z-r,[(0,r*.42),(.877*r,r),(1.711*r,.771*r),(2*r,.301*r)],[[c],[c,c,35,c],[c]],n)


title="Painted Swan Ballet Stage"
category="structure"


def floor():
    box(0,.007,.1,3,2.986,.2,38)
    for j in range(10):
        box(0,.3*j-1.35,.225,3,.3,.05,36 if j%3 else 19)
    box(0,-1.493,.124,2.897,.014,.031,27)


def wing(x):
    for j in range(5):
        y=.517*j-1.036
        paint(x,y,.25,[(0,.223),(.2,.266),(1.412,.149),(3.112,.27)],[[28],[28,29,28,32],[29,28,29,30]],8)
        pot(x,y,1.546,[(0,.176),(.161,.164)],27,8)
    box(x,0,3.435,.493,3,.146,27)


def left():
    floor()
    wing(-1.212)


def right():
    floor()
    for y in (-1.214,1.214):
        paint(1.201,y,.25,[(0,.28),(.162,.256),(2.796,.141),(3.11,.245)],[[27],[32,28,29],[27]],9)
    box(1.201,0,3.423,.423,3,.126,27)
    for j in range(9):
        y=.24*(j-4)
        h=2.411+.051*(j-4)**2
        rod((1.201,y,3.36),(1.201,y,h),.024,27,6)
        pearl(1.201,y,h,.117,31,6)
    box(1.201,0,.396,.422,2.183,.292,32)


def lake():
    floor()
    box(0,1.342,1.764,3,.14,3.028,38)
    rod((.464,1.219,2.473),(.464,1.281,2.473),.532,31,16)
    for i in range(6):
        box(0,1.241,.357+i*.214,3,.075,.214,37 if i%2 else 17)
        for j in range(3):
            box(-1+j*.962+.186*(i%2),1.188,.36+.214*i,.489,.042,.049,36)
    for x,z in [(-1,2.452),(-.372,2.927),(-.822,1.962),(1.234,2.042)]:
        box(x,1.25,z,.042,.071,.233,27)
        box(x,1.238,z,.171,.079,.04,27)


def footlights():
    floor()
    for j in range(7):
        x=j*.418-1.254
        pot(x,-1.281,.25,[(0,.163),(.098,.179),(.144,.129)],27,9)
        pearl(x,-1.281,.416,.121)


def crown():
    floor()
    for s in (-1,1):
        x=1.212*s
        paint(x,0,.25,[(0,.283),(.212,.269),(.355,.178),(2.662,.182),(2.808,.279)],[[16],[27],[33,32,34,33],[27]],10)
    box(0,0,3.138,3,.539,.16,27)
    for j in range(7):
        x=.415*(j-3)
        pot(x,0,3.218,[(0,.205),(.241,.166),(.81-.124*abs(j-3),.025)],29,8)
        pearl(x,0,4.042-.124*abs(j-3),.085,27)


items={
    floor:("Moonlit dance floor","stage",None,(-3,2.743,0,0)),
    left:("Velvet side drape","left curtain",None,(0,2.743,0,0)),
    right:("Pearl festoon wing","right curtain",None,(3,2.743,0,0)),
    lake:("Moon lake backdrop","water stars",None,(-3,-2.743,0,0)),
    footlights:("Orchestra edge lights","lamps",None,(0,-2.743,0,0)),
    crown:("Royal entrance","arch",None,(3,-2.743,0,0)),
}
deck=proxy(0,.125,0,3,.25,3)
proxies={
    "floor":[deck],
    "left":[deck,proxy(-1.212,1.879,0,.54,3.258,3)],
    "right":[deck,proxy(1.201,.396,0,.422,.292,2.183),proxy(1.201,2.778,0,.413,.976,2.173)]+[proxy(1.201,1.867,-s*1.214,.56,3.234,.56) for s in (-1,1)],
    "lake":[deck,proxy(0,1.764,-1.288,3,3.028,.251)],
    "footlights":[deck,proxy(0,.394,1.281,2.866,.288,.358)],
    "crown":[deck,proxy(0,3.478,0,3,.84,.539)]+[proxy(s*1.212,1.654,0,.566,2.808,.566) for s in (-1,1)],
}
route=[(-5.61,0),(5.61,0)]
