from source.mesh import box, rod, pot, loft, palette
from math import sin, cos, pi

palette.extend("47272b 704134 995733 bd7540 d79b59 f5ce87 415332 75863e b1bd52 db4b2e ef9922 305d5e".split())
theme = ["rural","farm","spice"]
category = "structure"


def leaf(x,y,z,t,l,w,h,c):
    def ring(u,v,b):
        return [(x+l*u*cos(t)-a*v*sin(t),y+l*u*sin(t)+a*v*cos(t),z+b+d)
                for a,d in [(-1,-.008),(1,-.008),(1,.008),(-1,.008)]]
    loft([ring(0,.009,0),ring(.45,w,h*.8+.044),ring(1,.005,h)],c)


title = "Clove Bud Harvest and Grading"


def tree():
    pot(0,0,0,[(0,.201),(1.656,.081)],17,6)
    for i in range(5):
        t=i*2.4
        z=1.117+i*.194
        r=.706-.054*i
        x,y=r*cos(t),r*sin(t)
        rod((0,0,z-.31),(x,y,z+.21),.051,18,4)
        pot(x,y,z+.063,[(0,.129),(.218,.512),(.559,.063)],22+i%2,6)
        pot(x+.172,y,z+.396,[(0,.036),(.127,.068)],25,4)


def spray():
    pot(0,0,0,[(0,.079),(.042,.077),(.084,.026),(.461,.019)],18,7)
    for i in range(6):
        t=i*1.048
        x,y=.114*cos(t),.114*sin(t)
        leaf(0,0,.146+i*.032,t,.226,.047,.023,22+i%3)
        rod((0,0,.317),(x,y,.512),.011,23,6)
        pot(x,y,.491,[(0,.016),(.063,.023),(.091,.046),(.127,.023)],25,6)


def ladder():
    for s in (-1,1):
        rod((s*.347,-.168,.062),(s*.161,.125,2.521),.047,18,6)
        box(s*.347,-.168,.048,.113,.192,.096,17)
    for j in range(9):
        x=.353-.019*j
        box(0,-.153+.031*j,.196+j*.259,x*2,.087,.061,20)
    rod((0,.109,2.266),(0,.921,.074),.049,17)
    box(0,.921,.044,.237,.179,.088,18)


def comb():
    box(0,0,.061,.427,.29,.122,19)
    box(0,.262,.062,.073,.389,.068,17)
    for i in range(12):
        x=(i-5.5)*.034
        rod((x,-.111,.066),(x,-.322,.132),.013,21,6)
    for s in (-1,1):
        box(.192*s,0,.164,.039,.279,.142,18)
    box(0,.122,.158,.409,.041,.127,20)


def sling():
    pot(0,0,0,[(0,.151),(.222,.287),(.414,.237)],20,10)
    for z,r in ((.098,.237),(.207,.302),(.392,.255)):
        pot(0,0,z,[(0,r),(.044,r)],17,10)
    for s in (-1,1):
        rod((s*.214,0,.421),(0,.095,.891),.023,18,6)
    for i in range(9):
        t=2*pi*i/9
        pot(.146*cos(t),.146*sin(t),.39,[(0,.051),(.078,.061),(.139,.026)],25 if i%2 else 16,6)


def mat():
    box(0,0,.027,1.416,.869,.054,20)
    for s in (-1,1):
        rod((s*.69,-.456,.061),(s*.69,.456,.061),.052,18,8)
    for i in range(7):
        x=(i-3)*.169
        for j in range(3):
            y=(j-1)*.226
            rod((x-.036,y-.061,.058),(x+.036,y+.061,.069),.023,17,6)
            pot(x+.036,y+.061,.046,[(0,.031),(.064,.039)],16,6)


def sieve():
    for s in (-1,1):
        box(.392*s,0,.319,.064,.494,.638,17)
        box(0,.244*s,.554,.924,.053,.163,18)
    for j in range(11):
        box((j-5)*.066,0,.522,.028,.461,.048,21)
    box(0,0,.156,.83,.517,.097,20)
    for i in range(5):
        pot((i-2)*.117,.029,.194,[(0,.046),(.065,.042)],16,6)
    box(0,.248,.642,.769,.062,.051,19)


def measure():
    box(0,0,.048,.693,.324,.096,18)
    for i in range(3):
        x=(i-1)*.214
        h=.119+i*.089
        pot(x,0,.09,[(0,.091),(h,.096)],25 if i==0 else 19,10)
        for j in range(i+1):
            box(x,-.092,.137+j*.061,.061,.019,.013,21)
        pot(x,0,.083+h,[(0,.099),(.027,.099)],16,10)


categories={"tree":"vegetation","comb":"tool","measure":"tool","sling":"furniture","sieve":"furniture"}
items = {
    tree: ("Clove crown tree","canopy",(0.22,1.67,0.22),(-3.77,1.61,0,0)),
    spray: ("Crimson bud spray","botanical",None,(-1.21,1.61,0,0)),
    ladder: ("Tripod orchard ladder","harvest",(0.56,2.25,0.463),(1.29,1.61,0,0)),
    comb: ("Clove picking comb","tool",None,(3.75,1.61,0,0)),
    sling: ("Shoulder gathering sling","basket",None,(-3.77,-1.66,0,0)),
    mat: ("Whole clove drying roll","mat",None,(-1.21,-1.66,0,0)),
    sieve: ("Stem separating screen","sieve",(0.773,0.599,0.504),(1.29,-1.66,0,0)),
    measure: ("Nested spice measures","measure",None,(3.75,-1.66,0,0)),
}
route = [(-5.442,0),(5.442,0)]
