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
palette.extend("392239 6c3341 9e4354 e46983 f49cb5 ffd1cf fff0d9 3b5c6a".split())
theme=["painted","cherry","courtyard"]



title="Painted Blossom Courtyard"
category="structure"


def pillar(x,y,h):
    box(x,y,.142,.336,.331,.284,18)
    box(x,y,h/2+.11,.197,.199,h-.22,29)
    box(x,y,h-.13,.283,.256,.102,27)
    box(x,y,.348,.235,.235,.115,20)


def roof(z,w,n):
    d=w/n
    for i in range(n):
        x=(i-(n-1)/2)*d
        t=z+.176*(2*x/w)**6
        for s in (-1,1):
            rod((x,0,t+.381),(x,s*.762,t),d*.548,17 if i%2 else 39,6)
    box(0,0,z+.41,w,.216,.183,17)
    box(0,0,z+.023,w-.42,.391,.228,21)
    for s in (-1,1):
        rod((0,0,z+.286),(0,s*.571,z+.026),.098,22,6)
        box(0,s*.528,z+.059,w-.244,.166,.167,21)


def gate():
    for x in (-1.458,1.458):
        pillar(x,0,2.667)
        box(x,0,2.542,.647,.331,.147,30)
    box(0,0,2.691,4,.329,.178,20)
    roof(2.786,3.96,19)
    box(0,-.216,2.571,1.114,.144,.498,24)
    for x in (-.305,0,.305):
        rod((x,-.216,2.571),(x,-.306,2.571),.123,27,6)


def wall():
    box(0,0,.179,4,.433,.358,18)
    box(0,0,1.055,4,.223,1.445,38)
    for x in (-1.818,0,1.818):
        box(x,0,1.069,.163,.301,1.484,29)
    for z in (.427,1.633):box(0,0,z,4,.281,.116,21)
    for j in range(20):
        box((j-9.5)*.2,0,1.814,.193,.558,.189,39 if j%2 else 17)


def rail():
    for x in (-1.804,0,1.804):pillar(x,0,1.106)
    for z in (.273,.867):box(0,0,z,4,.141,.138,29)
    box(0,0,1.102,4,.237,.148,20)
    for i in range(12):
        box((i-5.5)*.302,0,.571,.083,.077,.561,21)


def basin():
    pot(0,0,0,[(0,.476),(.163,.436),(.381,.343),(.511,.541),(.743,.648)],18,10)
    pot(0,0,.731,[(0,.558),(.031,.556)],26,10)
    for x in (-.237,.237):box(x,0,.779,.068,1.283,.073,22)
    rod((-.429,-.212,.835),(.516,-.124,.835),.029,27,7)
    pot(.451,-.128,.804,[(0,.106),(.146,.122)],22,8)


def beacon():
    paint(0,0,0,[(0,.344),(.139,.317),(.244,.126),(1.112,.111),(1.256,.346)],[[17],[18],[39,18],[17]],8)
    pot(0,0,1.245,[(0,.293),(.463,.283)],23,8)
    for j in range(8):
        a=pi*j/4
        box(.283*cos(a),.283*sin(a),1.472,.049,.049,.491,20)
    paint(0,0,1.693,[(0,.437),(.106,.494),(.352,.123),(.498,.051)],[[17],[39,17],[27]],8)


def screen():
    for x in (-.922,.922):
        pillar(x,0,1.867)
        box(x,0,.101,.29,.765,.202,20)
    for z in (.398,1.784):box(0,0,z,2.186,.163,.119,21)
    for j in range(11):box(.156*(j-5),0,1.084,.078,.082,1.317,22)
    for z in (.753,1.231):box(0,-.047,z,1.812,.067,.073,29)
    for j in range(5):
        a=j*pi*.4
        rod((.253*cos(a),-.021,1.131+.253*sin(a)),(.253*cos(a),-.104,1.131+.253*sin(a)),.184,36,7)
    rod((0,-.035,1.131),(0,-.163,1.131),.154,27,9)


items={
    gate:("Blossom gate","entrance",None,(0,2.674,0,0)),
    wall:("Tiled plaster wall","boundary",(4,1.891,.283),(-4,2.674,0,0)),
    rail:("Vermilion balustrade","fence",(4,1.136,.201),(4,2.674,0,0)),
    basin:("Water basin and dipper","garden", (1.118,.778,1.116),(-3,-1.891,0,0)),
    beacon:("Octagonal stone lamp","lantern",(.494,2.022,.492),(0,-1.891,0,0)),
    screen:("Cherry lattice","divider",(2.051,1.847,.281),(3,-1.891,0,0)),
}
proxies={"gate":[proxy(s*1.458,1.142,0,.294,2.284,.318) for s in (-1,1)]+[proxy(0,2.767,0,4,.815,.969)]}
route=[(-6.643,0),(6.664,0)]
