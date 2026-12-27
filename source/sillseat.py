from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("412b32 5d3931 844936 a46244 c78a5a e6ae71 f4d69c fff4da 364d44 526f52 89a46e b6c991 b96152 e98772 f8b493 98baba".split())
category="furniture"
theme=["cozy","canal","reading"]


title="Cozy Canal Window Seats"


def soft(x,y,z,w,d,h,c):
    r=min(.116,w*.215,d*.215)
    loft([[(x+a,y+b,Z) for a,b in ((-w/2+r,-d/2),(w/2-r,-d/2),(w/2,-d/2+r),
           (w/2,d/2-r),(w/2-r,d/2),(-w/2+r,d/2),(-w/2,d/2-r),(-w/2,-d/2+r))]
          for Z in (z,z+h)],c)


def pillow(x,y,z,c):
    pot(x,y,z,[(0,.112),(.172,.27),(.343,.223),(.417,.089)],c,8)


def seat():
    soft(0,0,0,2.131,.883,.403,18)
    soft(0,0,.39,2.205,.946,.167,22)


def bay():
    seat()
    soft(0,.386,.421,2.123,.187,1.817,20)
    box(0,.284,1.413,1.876,.083,1.358,31)
    for x in (-.417,.417):
        box(x,.227,1.416,.092,.107,1.472,23)
    box(0,.216,1.614,1.901,.12,.098,23)
    pillow(.617,-.074,.529,29)


def stack():
    seat()
    soft(-.774,0,.515,.609,.88,1.532,19)
    for i in range(4):
        z=.62+i*.363
        box(-.774,-.449,z+.14,.49,.053,.304,17)
        for j in range(3):
            box(-.918+j*.149,-.473,z+.12,.134,.129,.247,25+(j+i)%5)
    pillow(.725,0,.543,26)


def nest():
    pot(0,0,0,[(0,.777),(.391,.828),(.51,.724)],19,10)
    pot(0,0,.484,[(0,.754),(.124,.719)],26,10)
    for i in range(5):
        a=i*tau/8
        pillow(.624*cos(a),.621*sin(a),.567,22 if i%2 else 29)


def basket():
    seat()
    for x in (-.667,0,.667):
        soft(x,-.38,.079,.562,.246,.269,20)
        box(x,-.519,.239,.214,.063,.052,17)
    rod((-.917,.184,.737),(.918,.184,.737),.229,26,10)


def chaise():
    seat()
    soft(-.891,0,.517,.376,.92,.572,26)
    rod((-.727,-.337,.754),(-.143,-.337,.553),.103,29)
    pillow(-.541,.109,.562,23)


def lap():
    seat()
    for y in (-.35,.35):
        box(.37,y,.767,.742,.104,.481,20)
    soft(.37,0,.984,.913,.936,.092,19)
    soft(.416,0,1.052,.569,.447,.081,23)
    pillow(-.672,.067,.536,29)


def corner():
    seat()
    soft(-.657,.517,0,.835,.824,.496,18)
    soft(-.657,.52,.477,.872,.846,.137,27)
    soft(-.989,.221,.51,.223,1.349,.38,25)
    pillow(-.568,.556,.6,22)


def canopy():
    seat()
    for x in (-.979,.979):
        pot(x,.311,.543,[(0,.092),(1.378,.075)],18,7)
    soft(0,0,1.862,2.198,1.114,.152,25)
    for x in (-.967,.967):
        for i in range(4):
            pot(x,.309-.221*i,1.038,[(0,.142),(.893,.119)],28+i%2,6)


items={
    bay:("Sage canal bay seat","window",(2.126,2.184,.889),(-4.5,1.8,0,0)),
    canopy:("Canopied day seat","drapes",(2.131,1.936,.987),(-1.5,1.8,0,0)),
    stack:("Bookshelf nook","reading",(2.028,1.211,.876),(1.5,1.8,0,0)),
    corner:("Corner cushion return","cubby",(2.071,.736,1.084),(4.5,1.8,0,0)),
    nest:("Circular pillow nest","lounge",(1.544,.744,1.512),(-4.5,-1.8,0,0)),
    chaise:("Sloped reading chaise","bolster",(2.066,.798,.888),(-1.5,-1.8,0,0)),
    lap:("Lap table seat","writing",(2.102,.937,.866),(1.5,-1.8,0,0)),
    basket:("Basket window bench","storage",(2.101,.798,.881),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
