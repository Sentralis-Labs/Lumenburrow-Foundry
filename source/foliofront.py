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

title="Painted Tudor Bookshop Modules"
category="structure"


def beam():
    for x in (-1.375,1.375):
        box(x,0,1.5,.25,.387,3,19)
        box(x,0,.264,.249,.494,.528,17)
    box(0,0,2.863,2.516,.451,.274,19)
    box(0,-.227,2.776,2.528,.044,.064,21)


def entry():
    beam()
    for s in (-1,1):
        box(s*1.041,0,1.381,.491,.249,2.762,23)
        box(s*.833,0,1.298,.173,.431,2.596,20)
        rod((s*1.061,-.094,1.714),(s*1.061,-.376,1.714),.041,19,6)
        paint(s*1.061,-.355,1.422,[(0,.079),(.063,.132),(.266,.13),(.321,.037)],[[19],[27,23],[19]],6)
    box(0,0,2.524,1.712,.381,.433,24)
    for s in (-1,1):
        box(s*.193,-.197,2.535,.367,.048,.232,23)
        for j in range(3):box(s*.191,-.223,2.47+.057*j,.256,.016,.017,21)


def window():
    beam()
    box(0,0,1.379,2.56,.208,2.758,22)
    box(0,-.122,1.612,2.293,.162,1.837,24)
    for x in (-1.093,0,1.093):
        box(x,-.339,1.618,.078,.336,1.815,19)
    for z in (.747,1.471,2.478):
        box(0,-.314,z,2.389,.49,.101,20)
    for s in (-1,1):
        for j in range(3):
            x=.544*s+.305*(j-1)
            box(x,-.208,1.973,.279,.035,.842,25 if j!=1 else 18)
            rod((x-.122,-.234,1.796),(x+.129,-.234,2.156),.018,26,4)
        bindings(.549*s,-.342,.7975,7,.131,3+s)


def wall():
    beam()
    box(0,0,1.375,2.578,.234,2.75,23)
    for x in (-.634,0,.634):box(x,-.122,1.39,.104,.125,2.78,19)
    for z in (.331,1.088,2.247):box(0,-.158,z,2.557,.108,.127,20)
    for j in range(4):
        x=(j-1.5)*.631
        s=(-1)**j
        rod((x-.29*s,-.14,1.117),(x+.29*s,-.14,2.214),.091,19,4)


def upper():
    beam()
    box(0,0,1.372,2.55,.183,2.744,22)
    for i in range(3):
        x=(i-1)*.776
        box(x,-.127,1.493,.701,.13,1.449,18)
        for s in (-1,1):
            for z in (1.202,1.799):
                box(x+.153*s,-.199,z,.26,.076,.535,24+i%2)
        for z in (.812,2.189):box(x,-.187,z,.726,.334,.119,20)
    for s in (-1,1):
        rod((1.19*s,-.09,.211),(.052*s,-.09,.664),.076,19,5)


def floor():
    box(0,0,.041,3,3,.082,19)
    for j in range(6):
        for i in range(6):
            box(-1.25+i*.5,-1.25+j*.5,.1035,.5,.5,.043,20+(i+j)%2)


def sign():
    beam()
    box(0,0,1.372,2.562,.234,2.744,23)
    for x in (-.887,.887):
        rod((x,0,2.556),(x,-.721,2.556),.059,17,7)
        rod((x,-.658,2.548),(x,-.658,2.182),.041,27,6)
    box(0,-.646,1.797,2.184,.149,.851,19)
    box(0,-.728,1.797,2.036,.046,.709,28)
    for x in (-.32,.32):
        box(x,-.772,1.795,.568,.049,.472,23)
        for j in range(4):box(x,-.795,1.672+.082*j,.383,.027,.023,21)
    for x in (-.857,.857):knob(x,-.741,1.803,.065)


items={
    entry:("Open book doorway","entry",None,(-3,2.683,0,0)),
    window:("Display bay","glass",(3,3,.798),(0,2.683,0,0)),
    wall:("Braced plaster panel","timber",(3,3,.459),(3,2.683,0,0)),
    upper:("Upper reading windows","upper",(3,3,.495),(-3,-2.683,0,0)),
    floor:("Marquetry floor","floor",(3,.125,3),(0,-2.683,0,0)),
    sign:("Bookseller signboard","sign",(3,3,.493),(3,-2.683,0,0)),
}
proxies={"entry":[proxy(s*1.123,1.155,0,.754,2.31,.45) for s in (-1,1)]+[proxy(0,2.655,0,3,.69,.43)]}
route=[(-5.38,0),(5.34,0)]
