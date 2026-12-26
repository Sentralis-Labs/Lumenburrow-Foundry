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



title="Painted Flowering Cherry Trees"
category="vegetation"


def tree(h,bend,r,crowns):
    paint(0,0,0,[(0,r*1.32),(.181,r),(h,.72*r)],[[20,32],[33,20,32]],7)
    joint=(bend,0,h+.382)
    rod((0,0,h-.092),joint,.728*r,20,6)
    for j,(x,y,z,w,t) in enumerate(crowns):
        rod(joint,(x,y,z),r*.53,33,5)
        paint(x,y,z-t,[(0,.341*w),(.681*t,w),(1.564*t,.761*w),(2*t,.297*w)],
              [[34,35],[35,36,35,36,36],[37,36,37]],6)


def weep():
    tree(1.615,.094,.181,[(0,0,2.566,1.131,.764),(-1,.104,1.831,.666,1.14),(.813,.348,1.713,.725,1.22),(.115,-.847,1.506,.548,1.041)])


def fan():
    tree(1.099,0,.164,[(-1.404,.074,2.562,.771,.779),(-.411,-.088,2.894,.801,.724),(.593,.114,2.974,.754,.837),(1.53,.091,2.316,.698,.701)])


def cascade():
    tree(1.771,.562,.216,[(-.275,0,3.359,1.171,.638),(.979,.121,3.106,1.041,.683),(1.937,-.053,2.286,.903,.824),(2.468,.172,1.332,.622,.764)])


def column():
    tree(1.386,-.034,.174,[(0,0,3.859,.818,1.272),(-.577,.213,2.793,.568,.921),(.558,.13,2.517,.553,1.034),(0,-.509,2.213,.587,.837)])


def dwarf():
    tree(.308,.128,.099,[(-.498,-.106,1.134,.688,.371),(.557,.137,1.354,.611,.439),(.072,.176,1.729,.632,.39)])


def canopy():
    tree(2.241,-.118,.256,[(-1.141,.368,3.646,1.148,.657),(.983,.617,3.876,1.266,.783),(.064,-.848,3.561,1.434,.73),(.167,.142,4.524,1.487,.737)])


items={
    weep:("Weeping cherry","trailing",(.315,1.747,.315),(-5.25,3.252,0,0)),
    fan:("Fan trained cherry","espalier",(.286,1.218,.286),(0,3.252,0,0)),
    cascade:("Cascading cherry","windswept",(.38,1.805,.38),(4.328,3.252,0,0)),
    column:("Columnar cherry","upright",(.29,1.523,.29),(-5.25,-3.252,0,0)),
    dwarf:("Dwarf cherry","patio",(.178,.569,.178),(0,-3.252,0,0)),
    canopy:("Wide crown cherry","shade",(.458,2.411,.458),(5.025,-3.252,0,0)),
}
route=[(-7.411,0),(7.512,0)]
