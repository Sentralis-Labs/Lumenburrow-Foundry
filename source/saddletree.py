from source.mesh import loft,pot,rod,box,faces,palette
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


theme=["painted","coaching","stable"]


title="Painted Coaching Inn Tack Room"
category="structure"


def loop(x,y,z,w,h,r,c,n=10):
    def ring(j):
        a=2*pi*j/n
        return [(x+(w+r*cos(b))*cos(a),y+r*sin(b),z+(h+r*cos(b))*sin(a)) for b in [k*pi/3 for k in range(6)]]
    for j in range(n):loft([ring(j),ring(j+1)],c)


def stand(w,d,h):
    for s in (-1,1):
        x=s*w
        box(x,0,.087,.136,2*d,.174,20)
        box(x,0,h*.524,.104,.113,h*.952,21)
        box(x,0,h,.151,.172,.181,22)
    box(0,0,h,2*w+.14,.108,.113,20)


def saddle():
    stand(.391,.367,.92)
    box(0,0,.918,.723,.424,.206,25)
    for s in (-1,1):
        box(0,s*.21,.805,.692,.065,.321,24)
        box(0,s*.244,.699,.683,.023,.046,27)
        box(-.122,s*.261,.709,.071,.038,.514,20)
        loop(-.122,s*.269,.376,.078,.102,.017,27,8)
    for j in range(9):
        x=(j-4)*.076
        loft([[(u,v,.999 if k==0 else 1.264+.92*u*u) for v,k in ((-.174,0),(.174,0),(.174,1),(-.174,1))] for u in (x-.038,x+.038)],21 if j%3 else 20)
    pot(.241,0,1.301,[(0,.069),(.116,.038),(.159,.078)],22,7)


def bridles():
    stand(.769,.265,1.679)
    box(0,.009,1.435,1.593,.103,.253,22)
    for j in range(3):
        x=(j-1)*.478
        rod((x,0,1.479),(x,-.219,1.479),.049,27,6)
        loop(x,-.146,1.006,.179,.532,.033,20 if j%2 else 28,10)
        box(x,-.148,.782,.354,.061,.062,21)
        for s in (-1,1):box(x+s*.163,-.157,.787,.057,.073,.093,27)


def rugs():
    stand(.652,.401,1.303)
    for s in (-1,1):
        rod((s*.652,.331,.141),(s*.652,0,1.277),.047,22,5)
    for j in range(4):
        x=(j-1.5)*.283
        h=.578+j*.114
        box(x,0,1.379,.272,.24,.104,25 if j%2 else 28)
        for s in (-1,1):
            box(x,s*.108,1.355-h/2,.271,.047,h,24 if j%2 else 29)
            box(x,s*.132,1.432-h,.271,.019,.032,23)
            for i in range(5):box(x+.051*(i-2),s*.109,1.324-h,.024,.034,.079,27)


def groom():
    box(0,0,.317,1.047,.591,.634,21)
    for i in range(3):
        z=.119+i*.196
        box(0,-.303,z,.979,.061,.163,24+i%2)
        for x in (-.31,.31):rod((x,-.328,z),(x,-.391,z),.047,27,6)
    box(0,0,.672,1.162,.702,.092,20)
    for j in range(3):
        x=-.382+.174*j
        paint(x,.155,.711,[(0,.074),(.179+j*.041,.076),(.249+j*.041,.036)],[(28,29),(22,23)])
    for x in (.149,.391):
        box(x,0,.749,.152,.404,.068,22)
        for j in range(6):box(x,.063*(j-2.5),.821,.134,.04,.081,23 if j%2 else 21)


def collar():
    stand(.49,.334,1.431)
    box(0,-.115,1.42,.23,.211,.104,27)
    loop(0,-.167,.884,.367,.566,.113,20,12)
    loop(0,-.231,.887,.368,.566,.064,22,12)
    for s in (-1,1):
        box(s*.364,-.158,.853,.153,.287,.125,27)
        loop(s*.412,-.248,.728,.079,.082,.019,17,7)


def shoes():
    box(0,0,.105,1.352,.682,.21,20)
    box(0,.082,.684,1.226,.153,1.119,25)
    box(0,.078,1.264,1.343,.261,.115,22)
    for i in range(3):
        x=(i-1)*.376
        for k in range(2):
            z=.557+.487*k
            box(x,-.04,z-.131,.044,.159,.056,27)
            for j in range(7):
                def p(a):return (x+.134*cos(a*pi/7),-.086,z-.142*sin(a*pi/7))
                rod(p(j),p(j+1),.036,17 if k else 19,4)
            for s in (-1,1):box(x+s*.134,-.086,z+.047,.054,.059,.119,18)


items={
    saddle:("Stirrup saddle horse","saddle",(.874,1.136,.603),(-2.282,1.761,0,0)),
    bridles:("Bridle pegs","reins",(1.639,1.713,.337),(0,1.761,0,0)),
    rugs:("Wool rug airing bar","blankets",(1.394,1.375,.468),(2.282,1.761,0,0)),
    groom:("Grooming drawers","brushes",(1.089,.816,.612),(-2.282,-1.761,0,0)),
    collar:("Draught collar frame","harness",(1.114,1.491,.516),(0,-1.761,0,0)),
    shoes:("Iron shoe board","farrier",(1.274,1.291,.437),(2.282,-1.761,0,0)),
}
route=[(-3.677,0),(3.674,0)]
