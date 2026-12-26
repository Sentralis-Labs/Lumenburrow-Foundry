"""Painted Tournament Mounts. Six fantasy riding animals at rest."""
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


title="Painted Tournament Mounts"
theme=["painted","tournament","mount"]
category="animal"


def shape(x,y,z,w,d,h,c,n=8):
    from source.mesh import loft
    loft([[(x+w*r*cos(i*2*pi/n),y+d*r*sin(i*2*pi/n),z+h*t) for i in range(n)]
          for t,r in [(-1,.458),(-.27,1),(.51,.923),(1,.47)]],c)


def legs(w,d,h,c,bend=.123):
    for s in (-1,1):
        for t in (-1,1):
            x,y=w*s,d*t
            box(x,y-.042,.078,.175,.236,.156,16)
            joint=(x,y+t*bend,h*.493)
            rod((x,y,.104),joint,.071,20,6)
            rod(joint,(x*.8,y*.797,h),.119,c,7)


def saddle(z,w,c):
    for s in (-1,1):
        box(s*w,0,z-.091,.068,.633,.518,c)
        box(s*w,0,z-.294,.092,.651,.066,27)
        rod((s*w,0,z-.069),(s*(w+.081),0,z-.069),.119,23,6)
    box(0,0,z+.147,w*2+.046,.631,.109,c)
    box(0,0,z+.221,.444,.431,.093,20)
    for y in (-.246,.246):
        box(0,y,z+.292,.461,.096,.211,21)


def head(y,z,r,c,beak=False):
    shape(0,y,z,r,1.216*r,1.09*r,c)
    if beak:
        rod((0,y-r*.694,z),(0,y-r*2.011,z-r*.44),.109,27,6)
    else:
        shape(0,y-r*.946,z-.52*r,r*.752,r*.873,r*.683,22,7)
        if c==17:
            rod((0,y-r*1.412,z-.531*r),(0,y-r*1.92,z-.531*r),.177,30,10)
            for side in (-1,1):
                rod((side*.073,y-r*1.89,z-.525*r),(side*.073,y-r*1.95,z-.525*r),.036,20,6)
        else:
            rod((0,y-r*1.137,z-.53*r),(0,y-r*1.312,z-.53*r),r*.708,20,10)
            for side in (-1,1):
                rod((side*.504*r,y-r*1.213,z-.42*r),(side*.871*r,y+.034,z-.245*r),.021,27,5)
    for s in (-1,1):
        rod((s*.613*r,y-r*.449,z+.19*r),(s*.927*r,y-.725*r,z+.19*r),.043,16,7)
        rod((s*.9*r,y-.704*r,z+.245*r),(s*.967*r,y-.759*r,z+.245*r),.014,31,5)
        rod((s*.144*r,y,z+.679*r),(s*.829*r,y+.079,z+r*1.517),r*.263,c,5)


def charger():
    legs(.247,.543,1.135,21)
    shape(0,0,1.124,.379,.828,.414,21,10)
    saddle(1.377,.354,29)
    rod((0,-.429,1.17),(0,-.742,1.812),.214,21,9)
    head(-.846,1.818,.237,21)
    for j in range(4):
        rod((0,-.354-j*.066,1.397+j*.114),(0,-.289-j*.06,1.533+j*.113),.091,20,6)
    rod((0,.664,1.238),(0,1.034,.49),.114,20,7)


def unicorn():
    legs(.204,.459,.987,31)
    shape(0,0,.984,.323,.719,.332,31)
    saddle(1.174,.296,25)
    rod((0,-.389,1.036),(0,-.59,1.682),.174,31,8)
    head(-.682,1.671,.213,31)
    paint(0,-.828,1.78,[(0,.085),(.118,.079),(.242,.053),(.44,.006)],[[27],[23],[27]],7)
    for i in range(3):
        rod((0,.594,1.041),(i*.107-.107,.998,.537+i*.097),.083,24+i,6)
        rod((0,-.549,1.488+i*.112),(.167,-.304,1.306+i*.121),.074,24+i,6)


def stag():
    legs(.161,.446,1.248,22,.066)
    shape(0,0,1.191,.293,.677,.327,22)
    saddle(1.39,.269,17)
    rod((0,-.366,1.22),(0,-.587,1.921),.148,22,8)
    head(-.661,1.973,.181,22)
    for s in (-1,1):
        rod((s*.076,-.636,2.061),(s*.502,-.59,2.482),.046,23,6)
        for i in range(2):
            rod((s*(.217+i*.174),-.622,2.196+i*.172),(s*(.169+i*.167),-.723,2.468+i*.182),.034,23,5)
    shape(0,.636,1.309,.079,.137,.156,31,6)


def ram():
    legs(.225,.372,.642,20)
    shape(0,0,.758,.407,.674,.422,23,10)
    saddle(1.038,.364,28)
    head(-.603,1.036,.259,20)
    shape(0,-.59,1.269,.195,.199,.11,31,6)
    for s in (-1,1):
        for j in range(7):
            a,b=j*.745,(j+1)*.745
            def curl(t):
                r=.224-.017*t
                return (s*(.233+t*.024),-.62+r*sin(t),1.143+r*cos(t))
            rod(curl(a),curl(b),.073-.005*j,27 if j%2 else 22,5)


def runner():
    for s in (-1,1):
        box(.214*s,-.113,.054,.168,.39,.108,27)
        rod((.214*s,0,.084),(.213*s,.129,.511),.049,27,6)
        rod((.213*s,.129,.511),(.162*s,0,.872),.119,24,7)
    shape(0,0,.962,.433,.633,.383,25)
    saddle(1.226,.377,17)
    rod((0,-.346,1.052),(0,-.613,1.733),.125,25,7)
    head(-.644,1.773,.185,26,True)
    for i in range(-2,3):
        rod((0,.402,1.042),(i*.143,.879,1.577-abs(i)*.143),.083,24+i%3,6)
    for s in (-1,1):
        shape(s*.326,-.264,1.022,.174,.364,.231,26,6)


def boar():
    legs(.249,.44,.621,17)
    shape(0,0,.772,.47,.841,.46,18)
    saddle(1.042,.44,29)
    head(-.681,.802,.343,17)
    for s in (-1,1):
        rod((s*.17,-.949,.576),(s*.391,-1.202,.706),.067,31,6)
        rod((s*.391,-1.202,.706),(s*.402,-1.187,.903),.046,31,5)
    for i in range(4):
        box(0,-.358-i*.116,1.192,.104,.101,.124+i*.039,16)


items={
    charger:("Chestnut charger","mane horse",(.687,1.521,1.619),(-2.671,2.331,0,0)),
    unicorn:("Seafoam unicorn","horn steed",(.598,1.386,1.452),(0,2.342,0,0)),
    stag:("Golden stag","antlers deer",(.596,1.511,1.344),(2.633,2.341,0,0)),
    ram:("Curl horn ram","wool sheep",(.724,1.173,1.343),(-2.625,-2.389,0,0)),
    runner:("Jade runner","feather bird",(.814,1.347,1.312),(0,-2.452,0,0)),
    boar:("Iron boar","tusk saddle",(.906,1.241,1.639),(2.693,-2.464,0,0)),
}
route=[(-4.734,0),(4.791,0)]
