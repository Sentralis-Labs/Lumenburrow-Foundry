"""Enchanted Seed Loan Desks. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["enchanted","seeds","botanical"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("2d1932 502647 824660 ab7048 e7a24c f7df96 13463e 2c8667 f9bb3c 6f4937 91ce89 ab5038".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def pod(x,y,z,r,c=P):
    pot(x,y,z,[(0,.31*r),(.76*r,r),(1.51*r,.82*r),(2.34*r,.127*r)],c,5 if r<.07 else 7)


def leaf(x,y,z,s,r):
    loft([[(x+s*u+v,y+t,h+z) for v,t in [(-d,0),(0,-d),(d,0),(0,d)]]
          for h,u,d in [(0,0,.019),(.42*r,.385*r,.195*r),(.95*r,.863*r,.01)]],F if s<0 else B)


def knot(x,y,z,r):
    bend([(x,y,z),(x+r,y,z+r*.778),(x,y,z+1.456*r),
              (x-r,y,z+.778*r),(x,y,z)],.023,T)

title = "Enchanted Seed Loan Desks"

def ledger():
    box(0,0,.145,1.246,.66,.29,O)
    for s in sides:
        box(.458*s,0,.652,.11,.447,.773,H)
        leaf(.461*s,0,.439,s,.294)
    box(0,0,1.097,1.641,.936,.165,D)
    box(0,-.159,1.177,.89,.508,.083,F)
    for s in sides:
        box(.216*s,-.159,1.221,.401,.438,.037,W)
        pod(.607*s,.191,1.163,.146)
    knot(0,-.404,.633,.311)
    rod((0,-.41,1.03),(0,-.435,1.161),.034,T)


def pearls():
    box(0,0,.103,1.337,.601,.206,D)
    for s in sides:
        x=.54*s
        rod((x,0,.161),(x,0,1.688),.071,H)
        leaf(x,0,1.451,s,.32)
        pod(x,0,1.66,.092)
    for i in range(5):
        z=.491+i*.233
        rod((-.581,0,z),(.581,0,z),.027,T)
        for j in range(5):
            x=-.374+.151*j+(.138 if j>=i else 0)
            pod(x,0,z-.061,.065,G if j>=i else F)


def sort():
    pot(0,0,0,[(0,.454),(.149,.386)],O,8)
    pot(0,0,.127,[(0,.147),(.799,.115)],H,8)
    pot(0,0,.836,[(0,.31),(.128,.674)],D,10)
    for i in range(6):
        x,y=.396*cos(i*pi/3),.396*sin(i*pi/3)
        pot(x,y,.943,[(0,.157),(.144,.203)],F,7)
        pod(x,y,1.067,.126,P if i%2 else G)
    pod(0,0,.94,.184,W)


def chute():
    box(0,0,.079,1.33,.618,.158,D)
    box(-.436,.123,.783,.16,.218,1.412,H)
    pot(-.43,0,1.273,[(0,.082),(.329,.354)],T,8)
    pod(-.43,0,1.551,.212)
    for j in range(4):
        x,z=-.373+.247*j,1.262-.214*j
        box(x,0,z,.339,.314,.071,F)
        box(x+.134,.07,z-.115,.064,.139,.255,O)
        pod(x,0,z+.018,.068,W)
    pot(.413,0,.137,[(0,.177),(.374,.264)],O,8)


def dishes():
    pot(0,0,0,[(0,.376),(.123,.344)],S,8)
    box(0,0,.519,.17,.191,.857,O)
    box(0,0,.958,1.727,.558,.112,H)
    for i in range(4):
        x=(i-1.5)*.421
        pot(x,0,.991,[(0,.131),(.081,.199)],T,8)
        pod(x,0,1.055,.093+.024*i)
        for s in sides:
            leaf(x,.082,1.041,s,.19)


def stamp():
    pot(0,0,0,[(0,.311),(.861,.269)],O,10)
    pot(0,0,.839,[(0,.391),(.136,.452)],H,10)
    pot(0,-.037,.948,[(0,.184),(.054,.201)],C,8)
    pot(0,-.037,.993,[(0,.151),(.149,.092)],T,8)
    pod(0,-.037,1.127,.164,G)
    for s in sides:
        leaf(0,-.034,1.113,s,.379)
    knot(0,-.317,.287,.182)
    stud(0,-.269,.287,.052)
    stud(0,-.269,.552,.052)


def nest():
    box(0,0,.712,.711,.417,1.424,S)
    for s in sides:
        leaf(.231*s,0,1.241,s,.561)
        leaf(.256*s,0,.461,s,.52)
    pod(0,0,1.381,.206,P)
    box(0,-.238,1.011,.539,.182,.236,D)
    box(0,-.331,1.054,.411,.048,.041,G)
    box(0,-.362,.587,.649,.466,.163,O)
    for i in range(3):
        pod((i-1)*.186,-.416,.658,.097)


def exchange():
    pot(0,0,0,[(0,.382),(.122,.403)],D,8)
    pot(0,0,.102,[(0,.132),(1.539,.067)],T,8)
    knot(0,-.061,1.506,.201)
    rod((-.66,0,1.389),(.66,0,1.519),.049,H)
    for s in sides:
        x=.586*s
        z=.698+.067*s
        for t in sides:
            rod((x,0,z+.75),(x+.197*t,0,z+.092),.017,W)
        pot(x,0,z,[(0,.139),(.151,.243)],F,8)
        pod(x,0,z+.14,.124 if s<0 else .087)


items = {
    ledger: ("Library loan ledger","desk",(1.342,1.13,.792),(-4.5,1.967,0,0)),
    pearls: ("Pearl count frame","abacus",(1.174,1.615,.519),(-1.5,1.967,0,0)),
    sort: ("Petal sort wheel","seed",(1.163,1.15,1.084),(1.5,1.967,0,0)),
    chute: ("Amber seed chute","release",(1.186,1.449,.583),(4.5,1.967,0,0)),
    dishes: ("Seed measure dishes","sizing",(1.434,1.159,.587),(-4.5,-1.967,0,0)),
    stamp: ("Leaf seal stamper","pledge",(.693,1.129,.711),(-1.5,-1.967,0,0)),
    nest: ("Seed return nest","drop",(.756,1.45,.632),(1.5,-1.967,0,0)),
    exchange: ("Seed exchange balance","trade",(1.38,1.461,.587),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
