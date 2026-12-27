from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("231629 362039 572e50 74395a 442436 74402e a3672d d59842 f2bc58 ffe4a0 164b46 207665 40ac80 8ad294 8cbfc0 d6efe6".split())
category="structure"
theme=["fantasy","magic","garden"]


title="Magical Plant Growth Alcoves"


def jewel(x,y,z,r,c):
    pot(x,y,z-r,[(0,.12*r),(r,r),(2*r,.09*r)],c,5)


def leaf(a,b,c):
    rod(a,b,.114,c,4)
    jewel(*b,.118,c)


def spray(x,y,z):
    for i in range(5):
        a=tau*i/5
        leaf((x,y,z),(x+.243*cos(a),y+.239*sin(a),z+.258+.122*(i%2)),26+i%4)
    jewel(x,y,z+.366,.166,24)


def ring(x,y,z,r,c):
    def p(i):
        a=tau*i/10
        return (x+r*cos(a),y,z+r*sin(a))
    for i in range(10):
        rod(p(i),p(i+1),.057,c,6)


def base():
    box(0,0,.153,2.094,1.209,.306,17)
    box(0,0,.319,2.141,1.247,.077,23)
    box(0,.477,1.197,1.973,.154,1.866,18)


def eye():
    base()
    ring(0,.316,1.294,.829,23)
    pot(0,0,.336,[(0,.35),(.64,.113),(.902,.482)],17,7)
    spray(0,0,1.214)
    for x in (-.76,.76):
        jewel(x,.398,1.293,.213,25)


def shell():
    base()
    for i in range(9):
        a=i*tau/16
        rod((0,.227,.322),(.953*cos(a),.196,1.126+1.238*sin(a)),.091,22 if i%2 else 23)
    for x in (-.559,0,.559):
        pot(x,-.23,.332,[(0,.133),(.532,.283)],19,7)
        spray(x,-.229,.839)


def twins():
    base()
    for s in (-1,1):
        x=s*.499
        pot(x,0,.341,[(0,.336),(.15,.344),(1.168,.121)],17,6)
        ring(x,.169,1.64,.452,24)
        rod((x,.164,1.203),(x,.441,1.203),.085,22)
        spray(x,0,1.436)
    jewel(0,.282,.767,.273,27)


def veil():
    base()
    box(0,.084,2.131,2.136,.851,.193,17)
    for i in range(7):
        x=(i-3)*.278
        z=1.189+.177*abs(i-3)
        rod((x,-.106,2.121),(x,-.106,z),.041,22)
        jewel(x,-.106,z,.132,24+i%2)
    for i in range(4):
        spray((i-1.5)*.457,0,.334)


def spiral():
    base()
    pot(0,0,.308,[(0,.184),(2.067,.124)],22,7)
    for i in range(5):
        x=(-1)**i*.528
        z=.476+i*.331
        rod((0,0,z-.105),(x,-.117,z),.099,23)
        spray(x,-.117,z)
    jewel(0,0,2.411,.213,25)


def spring():
    base()
    for i in range(3):
        y=.227-.322*i
        z=1.544-.477*i
        box(0,y,(z+.29)/2,1.762,.399,z-.29,17)
        box(0,y,z,1.829,.422,.097,27)
        for x in (-.597,.597):
            spray(x,y,z)
    jewel(0,.274,1.912,.273,30)


def lantern():
    base()
    for x in (-.819,.819):
        pot(x,-.421,.31,[(0,.13),(1.832,.103)],22,6)
    pot(0,0,2.01,[(0,1.013),(.216,.712),(.537,.18)],19,6)
    jewel(0,0,2.578,.133,25)
    pot(0,0,.313,[(0,.471),(.478,.581),(.92,.292)],27,7)
    spray(0,0,1.184)


def thorn():
    base()
    for s in (-1,1):
        for i in range(4):
            z=.377+i*.452
            rod((s*.814,-.041,z),(s*.427,-.179,z+.457),.122,27,5)
            jewel(s*.427,-.179,z+.457,.139,24)
            rod((s*.427,-.179,z+.457),(s*.858,.449,z+.316),.062,26)
    pot(0,0,.299,[(0,.268),(.812,.17)],22,6)
    jewel(0,0,1.289,.311,29)


items={
    veil:("Dew curtain niche","pendants",(2.012,2.105,1.048),(-4.5,1.8,0,0)),
    eye:("Eye blossom niche","orb",(2.021,2.047,1.025),(-1.5,1.8,0,0)),
    shell:("Fanned seed alcove","rays",(2.034,2.137,1.144),(1.5,1.8,0,0)),
    lantern:("Capped vine alcove","spire",(2.054,2.447,1.326),(4.5,1.8,0,0)),
    spiral:("Alternating sprout niche","staff",(2.043,2.086,1.113),(-4.5,-1.8,0,0)),
    spring:("Cascade moss altar","basins",(2.019,2.153,1.157),(-1.5,-1.8,0,0)),
    twins:("Paired flower halos","rings",(2.031,2.084,1.069),(1.5,-1.8,0,0)),
    thorn:("Thorn heart alcove","bud",(2.019,2.108,1.109),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
