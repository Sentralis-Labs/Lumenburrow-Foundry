"""Stylized Meadow Fox Family. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "animal"
palette.extend("251c2e 432537 763437 a83e2b c65427 ed7d32 ffaa43 ffce77 29482c 447345 95ad50 ced96a 9a6244 cb9769 ffe3ac fff9e6".split())
theme = ["stylized","fox","meadow"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Stylized Meadow Fox Family"


def puff(x,y,z,a,b,h,c):
    rings([(x,y,z+h*t,a*r,b*r) for t,r in ((-1,.36),(-.264,1),(.503,.867),(1,.317))],c,7)


def pointed(rows,c):
    loft([[(x,y+r*cos(i*tau/8),z+s*sin(i*tau/8)) for i in range(8)]
          for x,y,z,r,s in rows],c)


def face(x,z,tip,tilt,blink):
    puff(x,0,z,.186,.186,.158,21)
    pointed([(x+.055,0,z-.043,.159,.08),(x+.17,0,z-.046,.091,.062),
             (x+.273,0,z+tilt,.04,.031)],30)
    puff(x+.274,0,z+tilt+.013,.04,.042,.034,16)
    for side in sides:
        y = side*.118
        rings([(x-.024,y,z+.04,.093,.082),(x-.041,y*1.37,z+.19,.055,.049),
               (x+tip,y*1.6,z+.293,.011,.014)],16)
        rings([(x+.034,y,z+.09,.035,.053),(x+.012,y*1.393,z+.184,.018,.033),
               (x+tip+.023,y*1.54,z+.256,.008,.01)],23)
        puff(x+.121,y*.985,z+.024,.032,.026,.012 if blink else .042,16)
        if not blink:
            box(x+.146,y*.99,z+.038,.014,.017,.013,31)


def fox(hip,chest,head,brush,feet,tip=-.045,tilt=-.023,blink=False):
    a,h = hip
    b,t = chest
    x,z = head
    pointed([(a-.119,0,h,.071,.087),(a,0,h,.143,.166),
             (b,0,t,.153,.18),(b+.108,0,t,.087,.098)],20)
    puff(b+.047,0,t,.143,.161,.172,30)
    rod((b,0,t),(x,0,z),.113,21,7)
    face(x,z,tip,tilt,blink)
    end,mid,base = brush
    ex,ey,ez = end
    mx,my,mz = mid
    bx,by,bz = base
    pointed([(ex,ey,ez,.026,.023),(mx,my,mz,.135,.144)],30)
    pointed([(mx,my,mz,.135,.144),(bx,by,bz,.143,.161),(a,0,h,.072,.082)],21)
    for i,(px,pz) in enumerate(feet):
        y = (-1 if i%2==0 else 1)*.085
        u,v = hip if i<2 else chest
        joint = (u*.56+px*.44+(-.048 if i<2 else .022),y,v*.49+pz*.51)
        rod((u,y,v),joint,.069 if i<2 else .056,20,6)
        rod(joint,(px,y,pz+.036),.042,17,6)
        puff(px+.021,y,pz+.035,.07,.05,.035,16)


def watch():
    fox((-.203,.402),(.18,.446),(.286,.604),
        [(-.978,.036,.219),(-.702,.07,.174),(-.472,.046,.302)],
        [(-.236,0),(-.153,0),(.213,0),(.146,0)])


def trail():
    fox((-.21,.42),(.137,.352),(.282,.192),
        [(-.95,.01,.359),(-.717,-.05,.444),(-.454,-.062,.465)],
        [(-.415,0),(-.127,0),(.041,0),(.297,0)],-.144,-.133)


def sit():
    fox((-.124,.167),(.038,.384),(.086,.608),
        [(-.739,-.183,.185),(-.513,-.145,.151),(-.322,-.082,.167)],
        [(-.033,0),(-.09,0),(.133,0),(.163,0)],-.011,.038)


def bow():
    fox((-.195,.444),(.107,.2),(.273,.233),
        [(-.759,.01,.687),(-.589,.024,.629),(-.412,.031,.466)],
        [(-.33,0),(-.18,0),(.361,0),(.281,0)],-.087,-.044)


def nap():
    fox((-.187,.172),(.117,.183),(.273,.158),
        [(-.771,-.171,.177),(-.604,-.174,.159),(-.363,-.12,.176)],
        [(-.06,0),(-.089,0),(.312,0),(.197,0)],-.157,-.105,True)


def leap():
    fox((-.145,.342),(.092,.625),(.228,.766),
        [(-.935,.003,.166),(-.665,.021,.197),(-.364,.012,.28)],
        [(-.293,0),(-.191,0),(.342,.399),(.254,.33)],-.102,.019)


def howl():
    fox((-.197,.384),(.163,.478),(.246,.707),
        [(-.871,-.141,.567),(-.633,-.117,.399),(-.438,-.05,.346)],
        [(-.326,0),(-.103,0),(.171,0),(.262,0)],-.131,.146,True)


def stalk():
    fox((-.26,.234),(.156,.252),(.372,.312),
        [(-1.06,.014,.201),(-.777,.029,.149),(-.494,.015,.206)],
        [(-.413,0),(-.196,0),(.302,.097),(.149,0)],-.132,-.028)


items = {
    watch: ("Watchful meadow vixen","standing",(.55,.65,.28),(-3.15,1.35,0,0)),
    trail: ("Scent following fox","sniffing",(.58,.51,.28),(-1.05,1.35,0,0)),
    sit: ("Seated sentinel fox","listening",(.41,.67,.29),(1.05,1.35,0,0)),
    bow: ("Play bow fox","playing",(.53,.49,.29),(3.15,1.35,0,0)),
    nap: ("Dozing fox","sleeping",(.55,.34,.29),(-3.15,-1.35,0,0)),
    leap: ("Pouncing fox","launch",(.47,.72,.27),(-1.05,-1.35,0,0)),
    howl: ("Calling meadow fox","howling",(.54,.69,.29),(1.05,-1.35,0,0)),
    stalk: ("Low stalking fox","hunting",(.61,.39,.27),(3.15,-1.35,0,0)),
}
route = [(-3.696,0),(3.696,0)]
