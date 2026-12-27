from math import sin, cos, tau
from source.mesh import box, loft, rod, pot, palette
from source.collision import box as proxy

palette.extend("241921 3e2121 562d24 6a3225 854028 a65632 ce763e e99e5b 2f493c 476754 678563 8eab74 193a3c 2c5a56 598876 8eb699".split())
category = "structure"
theme = ["forest","tree","decay","habitat"]


def moss(x,y,z,r):
    pot(x,y,z,[(0,r),(.286*r,.887*r),(.592*r,.443*r)],25,6)
    pot(x+.146*r,y,z+.287*r,[(0,.682*r),(.343*r,.434*r)],27,5)

title = "Log Decay and Wet Cavities"


def rim(x,y,z,r,h,n,water,skip=()):
    pot(x,y,z,[(0,.868*r),(.129*h,r)],16,n)
    if water:
        pot(x,y,z+.113*h,[(0,.922*r),(.308*h,.816*r)],29,n)
    for i in range(n):
        if i in skip:
            continue
        u,v=i*tau/n,(i+1)*tau/n
        t=h*(.772+.061*(i%5))
        for a,b,col in ((.723,.853,20+i%3),(.844,1.014,16+i%3)):
            loft([[(x+s*r*cos(j),y+s*r*sin(j),z+k) for s,j in ((a,u),(b,u),(b,v),(a,v))]
                  for k in (.062*h,t)],col)


def basin():
    rim(0,0,0,.921,.883,13,True)
    for x in (-.244,.339):
        pot(x,.104,.348,[(0,.143),(.042,.118)],31,6)
    for i in range(5):
        a=(i+.5)*tau/13
        moss(.827*cos(a),.827*sin(a),.652+.053*i,.132)


def cleft():
    rim(-.516,0,0,.682,1.421,10,True,(6,7))
    rim(.612,0,0,.738,.881,11,False,(4,5,6))
    for i in range(4):
        pot(.512,-.29+i*.175,.078,[(0,.12),(.438+.147*i,.061)],19+i,5)


def dust():
    pot(0,0,0,[(0,.881),(.326,.722)],16,9)
    for i in range(9):
        x=(i-4)*.246
        y=.35*sin(2*i)
        rod((x*.417,y,.19),(x,y*1.713,.473),.169,18+i%4,5)
        pot(x*.761,y,.288,[(0,.17),(.36,.086)],21+i%2,4)
    moss(.062,.428,.404,.298)


def shell():
    rod((-1.322,0,.203),(1.322,0,.203),.203,17,6)
    for i in range(8):
        x=(i-3.5)*.324
        for s in (-1,1):
            rod((x,0,.208),(x,s*.62,.614+.171*((i+s)%3)),.171,18+i%3,4)
        rod((x,-.383,.382),(x,.356,.363),.119,22,5)
    for i in range(4):
        moss((2*i-3.5)*.324,.577,.542+.171*((2*i+1)%3),.259)


def trough():
    for i in range(7):
        a=(i-3)*.411
        y=.777*sin(a)
        z=.966-.777*cos(a)
        rod((-1.265+.086*(i%3),y,z),(1.264-.101*(i%2),y,z),.189,17+i%3,6)
    box(0,0,.391,2.183,.804,.216,29)
    for x in (-1.098,1.098):
        box(x,0,.464,.143,1.093,.264,21)
    moss(.729,-.684,.601,.233)


def chimney():
    rim(0,0,0,.652,2.313,9,False,(7,))
    for i in range(5):
        x=.613*cos(i*1.522)
        y=.613*sin(i*1.522)
        rod((x,y,.74),(1.44*x,1.412*y,.146),.135,16,6)
    for i in range(3):
        moss(-.482,.32-i*.202,1.691+i*.112,.242)


def pockets():
    box(0,0,.116,2.471,.795,.232,16)
    for i in range(3):
        x=(i-1)*.81
        y=.272*(-1)**i
        rim(x,y,.173,.531,.681-.088*i,8,True)
        moss(x,y-.416,.173+(.681-.088*i)*.771,.174)


def shelves():
    pot(0,0,0,[(0,.71),(.612,.518)],17,8)
    for i in range(5):
        x=.317*(-1)**i
        pot(x,0,.407+i*.306,[(0,.419),(.471,.334)],18+i%3,5)
        pot(x,-.261,.776+i*.306,[(0,.361),(.121,.341)],21,7)
        moss(x,-.289,.886+i*.306,.334)


items = {
    cleft: ("Split wet sockets", "twin cavities", (2.318,.74,1.042),(-4.5,1.8,0,0)),
    chimney: ("Char heart chimney", "burnt cavity", (.997,1.786,.872),(-1.5,1.8,0,0)),
    shelves: ("Moss fracture steps", "fractured shelves", (.967,1.812,.769),(1.5,1.8,0,0)),
    basin: ("Heartwood rain bowl", "rain pool", (1.416,.748,1.351),(4.5,1.8,0,0)),
    dust: ("Crumbling fiber heap", "mulch fragments", None,(-4.5,-1.8,0,0)),
    shell: ("Stripped bark ribs", "exposed fibers", (2.57,.539,1.116),(-1.5,-1.8,0,0)),
    trough: ("Waterlogged half shell", "wet trough", (2.309,.504,1.366),(1.5,-1.8,0,0)),
    pockets: ("Linked knot pools", "open cavities", (2.473,.591,.869),(4.5,-1.8,0,0)),
}
route = [(-5.898,0),(5.898,0)]
