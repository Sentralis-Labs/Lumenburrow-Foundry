"""Royal Feast Service. Carved pastry and brass serving dishes."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("361a29 643339 985034 b96b3b d99448 eabd6f f8d997 fff0cb 691e40 9d2542 cd3e45 214555 387d7d 568044 804996 ebaa2b".split())
theme=["classic","banquet","medieval"]


def gem(x,y,z,r):
    loft([[(x+d,k,z+h) for d,h in [(0,-r),(r*.66,0),(0,r),(-r*.66,0)]] for k in (y+.033,y-.033)],31)


title="Royal Feast Service"
category="food"


def salver(r):
    pot(0,0,0,[(0,.67*r),(.044,.688*r),(.08,r),(.102,r)],31,12)


def pie():
    salver(.422)
    pot(0,0,.097,[(0,.286),(.192,.336),(.246,.247)],20,10)
    for i in range(10):
        a=i*pi/5
        pot(.302*cos(a),.302*sin(a),.26,[(0,.061),(.071,.054)],21,6)
    for i in range(5):
        a=i*2*pi/5
        rod((0,0,.343),(.202*cos(a),.202*sin(a),.343),.021,22)
    pot(0,0,.331,[(0,.047),(.091,.054),(.131,.011)],25,6)


def ship():
    loft([[(x,y,z) for x,y in [(-w,0),(-.63*w,-d),(.761*w,-d),(w,0),(.761*w,d),(-.63*w,d)]] for w,d,z in [(.368,.121,0),(.561,.201,.178),(.523,.178,.242)]],20)
    for i in range(5):
        x=(i-2)*.134
        rod((x,-.169,.161),(x,-.221,.161),.042,18,7)
    rod((0,0,.204),(0,0,.941),.024,17,7)
    loft([[(x,y,z) for x,z in [(-.291,.337),(.232,.337),(.19,.811),(-.137,.811)]] for y in (.017,-.019)],22)
    gem(.012,-.026,.596,.161)
    loft([[(x,y,z) for x,z in [(0,.833),(.252,.912),(0,.963)]] for y in (.02,-.02)],25)


def goblets():
    salver(.395)
    for i in range(3):
        a=i*pi*2/3
        x,y=.201*sin(a),.201*cos(a)
        pot(x,y,.096,[(0,.113),(.031,.091),(.066,.032),(.19,.027),(.263,.108),(.393,.127)],31,9)
        pot(x,y,.487,[(0,.106),(.012,.11)],24,9)


def roast():
    salver(.489)
    pot(0,0,.097,[(0,.237),(.12,.298),(.286,.251),(.344,.124)],18,10)
    for s in (-1,1):
        rod((s*.147,-.071,.247),(s*.274,-.229,.169),.114,19,8)
        rod((s*.258,-.216,.18),(s*.349,-.342,.109),.042,23,6)
        for i in range(3):
            pot(s*.317,.109*i,.094,[(0,.073),(.086,.079),(.121,.037)],29,6)


def tower():
    pot(0,0,0,[(0,.179),(.083,.121),(.693,.041)],31,8)
    for i in range(3):
        z=.083+.211*i
        r=.318-.064*i
        pot(0,0,z,[(0,r),(.036,r)],22,9)
        for j in range(6-i):
            a=j*2*pi/(6-i)
            pot(.701*r*cos(a),.701*r*sin(a),z+.031,[(0,.053),(.054,.079),(.093,.042)],19+i,6)


def jug():
    pot(0,0,0,[(0,.133),(.105,.217),(.277,.184),(.391,.093),(.488,.151)],27,10)
    pot(0,0,.44,[(0,.133),(.072,.177)],31,10)
    for i in range(7):
        a=pi*i/7
        b=pi*(i+1)/7
        rod((.117+.189*sin(a),0,.293+.156*cos(a)),(.117+.189*sin(b),0,.293+.156*cos(b)),.032,31,6)
    gem(0,-.191,.187,.088)
    rod((-.083,0,.429),(-.221,0,.547),.074,31,7)


items={
    pie:("Crown pie","berry crest",(.716,.306,.714),(-2.167,1.711,0,0)),
    ship:("Bread ship","pastry sail",(.877,.326,.349),(.126,1.592,0,0)),
    goblets:("Toast tray","three cups",(.685,.343,.681),(2.177,1.682,0,0)),
    roast:("Herbed roast","brass platter",(.873,.304,.844),(-2.278,-1.717,0,0)),
    tower:("Tiered pastries","cake plates",(.489,.556,.493),(.075,-1.629,0,0)),
    jug:("Wine ewer","scroll handle",(.413,.442,.397),(2.199,-1.735,0,0)),
}
route=[(-3.701,0),(3.856,0)]
