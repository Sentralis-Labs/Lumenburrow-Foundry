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
palette.extend("a62b51 d44766 f7767f ffaca1 ffd1b5 a07161 b98e6d dbb885".split())
theme=["painted","flamingo","lagoon"]


def pool(r,h):
    paint(0,0,0,[(0,.89*r),(.77*h,r),(h,.778*r)],[[37,38,37],[39,38,39]],9)


title="Painted Flamingo Flock"
category="animal"


def bird(neck,knee,ankle,beak,fan=0):
    for s in (-1,1):
        u=.073*s
        foot=(0,u,.035) if s==1 else (ankle[0],u,ankle[1])
        bend=(-.064,u,.421) if s==1 else (knee[0],u,knee[1])
        rod((0,u,.798),bend,.027,33,7)
        rod(bend,foot,.023,34,6)
        if foot[2]==.035:
            box(foot[0]+.041,u,.025,.162,.087,.05,32)
        else:
            rod(foot,(foot[0]+.09,u,foot[2]-.074),.027,32,6)
    paint(0,0,.715,[(0,.124),(.14,.241),(.275,.211),(.331,.061)],[[33,34],[35,34,34],[36,35]],9)
    rod((-.1,0,.917),(-.398,0,1.005),.104,33,6)
    for s in (-1,1):
        for j in range(4):
            rod((.099,s*.114,.94),(-.331+j*.059,s*(.145+fan*(1-j*.145)),.892+.035*j+fan*.585),.052,(16,32,33,35)[j],6)
    prev=(.144,0,.934)
    for i,(x,z) in enumerate(neck):
        rod(prev,(x,0,z),.057-i*.004,35,8)
        prev=(x,0,z)
    paint(x,0,z-.089,[(0,.047),(.071,.108),(.151,.092),(.188,.033)],[[34],[35],[36]],9)
    for s in (-1,1):
        rod((x+.039,s*.062,z+.021),(x+.039,s*.103,z+.021),.026,16,7)
    dx,dz=beak
    p=(x+dx,0,z+dz)
    rod((x,0,z-.018),p,.052,36,7)
    rod(p,(p[0]+dz*.45+dx*.54,0,p[2]-.115),.046,16,7)


def sentinel():
    bird([(.31,1.173),(.151,1.396),(.122,1.578),(.267,1.701)],(-.075,.427),(.074,.035),(.161,-.043))


def step():
    bird([(.334,1.151),(.297,1.336),(.409,1.463)],(.171,.432),(.373,.122),(.139,-.066))


def feeding():
    bird([(.417,.873),(.586,.62),(.51,.298)],(-.183,.405),(-.193,.035),(.127,-.095))


def rest():
    bird([(.29,1.091),(.106,1.268),(-.117,1.239)],(-.196,.447),(.143,.574),(.098,-.075))


def dance():
    bird([(.263,1.148),(.175,1.422),(.318,1.631)],(.129,.463),(-.164,.228),(.164,.058),.462)


def glide():
    bird([(.437,1.066),(.726,1.072),(.902,.962)],(-.31,.497),(-.523,.227),(.136,-.084),.257)


items={
    sentinel:("Lagoon sentinel","standing",(.391,1.785,.391),(-2.221,1.635,0,0)),
    step:("Wading step","wading",(.427,1.549,.418),(0,1.635,0,0)),
    feeding:("Filter feeding","feeding",(.457,1.011,.429),(2.221,1.635,0,0)),
    rest:("One leg roost","resting",(.435,1.311,.414),(-2.221,-1.635,0,0)),
    dance:("Courtship fan","display",(.455,1.725,.571),(0,-1.635,0,0)),
    glide:("Running launch","running",(.482,1.122,.475),(2.221,-1.635,0,0)),
}
route=[(-3.689,0),(3.689,0)]
