"""Retro Roller Skaters. Static athletes with quad skates."""
from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
palette.extend("753d2f ab6141 da9467 f9c08b".split())
title="Retro Roller Skaters"
theme=["retro","roller","skater"]
category="animal"


def ball(p,r,c,n=6):
    x,y,z=p
    pot(x,y,z-r,[(0,.469*r),(.953*r,r),(1.674*r,.752*r),(2*r,.318*r)],c,n)


def boot(x,y,lift,c):
    box(x,y-.054,lift+.154,.178,.353,.143,26)
    box(x,y,lift+.246,.169,.187,.15,c)
    for d in (-.158,.057):
        for s in (-1,1):
            rod((x+s*.048,y+d,lift+.056),(x+s*.113,y+d,lift+.056),.056,29,6)


def athlete(hips,feet,hands,slope,c,trim,skin,gear):
    x,y,z=hips
    for s,(fx,fy,lift) in zip((-1,1),feet):
        boot(fx,fy,lift,c)
        hip=(x+.096*s,y,z)
        knee=((fx+hip[0])/2,fy*.51+y*.49-.153,(z+lift+.261)/2)
        rod((fx,fy,lift+.213),knee,.075,17,7)
        rod(knee,hip,.096,c,7)
        ball(knee,.128,trim,7)
    pot(x,y,z-.069,[(0,.168),(.182,.192)],17,8)
    a,b=x+slope[0],y+slope[1]
    rod((x,y,z),(a,b,z+.443),.211,c,9)
    rod((x+.302*slope[0],y+.302*slope[1],z+.131),(x+.445*slope[0],y+.445*slope[1],z+.198),.222,trim,9)
    for s,end in zip((-1,1),hands):
        shoulder=(a+.153*s,b,z+.362)
        elbow=((end[0]+shoulder[0])/2+.1*s,(end[1]+b)/2+.066,(end[2]+shoulder[2])/2-.067)
        rod(shoulder,elbow,.082,c,6)
        rod(elbow,end,.061,skin,6)
        ball(elbow,.104,trim,6)
        ball(end,.084,26,6)
    h=z+.612
    ball((a,b,h),.211,skin,9)
    for s in (-1,1):
        rod((a+.078*s,b-.142,h),(a+.078*s,b-.196,h),.047,26,7)
        rod((a+.078*s,b-.186,h),(a+.078*s,b-.21,h),.028,16,6)
    rod((a-.049,b-.177,h-.074),(a+.049,b-.177,h-.069),.014,16,5)
    pot(a,b,h+.048,[(0,.221),(.094,.215),(.182,.111)],trim,9)
    if gear=="visor":
        box(a,b-.162,h+.073,.384,.243,.056,16)
        box(a,b-.202,h,.327,.063,.083,23)
    elif gear=="phones":
        for s in (-1,1):
            rod((a+s*.169,b,h+.015),(a+s*.278,b,h+.015),.091,c,8)
    elif gear=="pony":
        ball((a,b+.204,h+.149),.118,16)
        ball((a,b+.27,h+.011),.128,16)
    elif gear=="star":
        for i in range(3):
            box(a,b-.142+i*.109,h+.224,.081,.093,.121,29)
    elif gear=="cap":
        box(a,b+.174,h+.086,.268,.239,.051,26)
        ball((a,b,h+.225),.051,c)
    else:
        for s in (-1,1):
            ball((a+s*.193,b+.025,h+.147),.122,18)


def sprint():
    athlete((.016,0,.773),[(-.198,.376,.132),(.168,-.198,0)],[(-.409,-.674,1.284),(.497,.162,.812)],(-.03,-.252),29,24,33,"visor")


def glide():
    athlete((0,0,.897),[(-.169,.137,0),(.183,-.169,0)],[(-.786,.032,1.239),(.788,.038,1.293)],(.019,-.084),18,27,32,"phones")


def wave():
    athlete((-.026,0,.91),[(-.263,-.178,0),(.123,.074,0)],[(-.392,-.22,.886),(.292,-.246,1.872)],(-.063,-.046),23,29,35,"pony")


def corner():
    athlete((-.093,.027,.783),[(-.122,-.097,0),(.378,.296,0)],[(-.761,-.296,.787),(.267,.041,1.574)],(-.227,-.111),28,18,34,"star")


def crouch():
    athlete((0,.072,.634),[(-.218,-.131,0),(.22,-.119,0)],[(-.158,-.751,.93),(.154,-.743,.897)],(.015,-.252),22,24,33,"cap")


def balance():
    athlete((-.094,0,.908),[(-.132,.041,0),(.418,.354,.322)],[(-.786,-.304,1.426),(.423,-.231,1.536)],(-.077,-.167),27,29,34,"buns")


items={
    sprint:("Speed racer","forward stride",(.581,1.476,.64),(-2.484,1.961,0,0)),
    glide:("Headphone glider","arms wide",(.614,1.652,.432),(0,1.961,0,0)),
    wave:("Waving marshal","one hand",(.616,1.641,.511),(2.421,1.961,0,0)),
    corner:("Corner carver","leaning turn",(.755,1.477,.526),(-2.431,-1.85,0,0)),
    crouch:("Low sprinter","tucked stance",(.635,1.376,.715),(0,-1.85,0,0)),
    balance:("One foot balance","raised leg",(.627,1.684,.596),(2.486,-1.85,0,0)),
}
route=[(-4.811,0),(4.858,0)]
