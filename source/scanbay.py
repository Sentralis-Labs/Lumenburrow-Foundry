"""Hospital Imaging Equipment. Static fictional props without markings."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("20202a 2d3340 46505d 687480 96a1ad bbc9c9 e3e4e1 fff4dd 19475a 276380 6296a1 317063 87b74a d13729 f47728 ffc148".split())
theme=["classic","hospital","imaging"]
title="Hospital Imaging Equipment"
category="furniture"


def scanner():
    box(0,0,.197,1.816,1.072,.394,19)
    def section(i,r,s):
        a=(i-.5)*pi/6
        return (r*cos(a),s,1.177+r*sin(a))
    for i in range(12):
        loft([[section(i,r,y),section(i+1,r,y),section(i+1,R,y),section(i,R,y)] for y,r,R in [(-.522,.577,1.038),(.53,.577,1.038)]],22 if i not in (1,5) else 26)
        loft([[section(i,.554,y),section(i+1,.554,y),section(i+1,.686,y),section(i,.686,y)] for y in (-.562,-.501)],25)
    box(.812,-.538,1.198,.212,.065,.277,17)
    box(.814,-.58,1.217,.168,.023,.152,26)


def table():
    box(0,.186,.094,.69,1.277,.188,19)
    box(0,.238,.462,.506,.861,.684,22)
    for i in range(4):
        box(0,.248,.476+.084*i,.573,.918,.059,20)
    box(0,0,.819,.714,2.092,.091,22)
    box(0,0,.896,.649,2.071,.087,26)
    box(0,.791,.976,.473,.359,.119,23)


def wheels(x,y):
    for a in (-x,x):
        for b in (-y,y):
            rod((a-.031,b,.076),(a+.031,b,.076),.076/cos(pi/8),17,8)
    box(0,0,.181,2*x+.084,2*y+.079,.124,19)


def screen(x,y,z,w,h):
    box(x,y,z,w,.081,h,17)
    box(x,y-.042,z,w-.065,.023,h-.066,24)
    for j in range(3):
        box(x-.121*w,y-.056,z+(.269-.124*j)*h,w*(.516-j*.089),.015,.018,26)


def cart():
    wheels(.224,.22)
    box(0,.052,.553,.363,.326,.673,21)
    box(0,0,.92,.674,.592,.11,22)
    for i in range(5):
        box(i*.103-.206,-.183,.986,.061,.074,.039,25)
    box(0,.157,1.126,.163,.109,.365,19)
    screen(0,.126,1.356,.663,.452)
    rod((.315,.044,.899),(.352,.043,1.162),.053,26,7)


def shield():
    wheels(.518,.204)
    box(0,0,.699,1.126,.142,.937,25)
    for s in (-1,1):
        box(.527*s,0,1.101,.075,.157,1.804,19)
    box(0,0,1.561,1,.08,.846,26)
    box(0,0,1.976,1.173,.164,.098,21)
    box(.398,-.104,1.094,.089,.104,.263,17)


def panel():
    box(0,0,.062,.703,.631,.124,19)
    box(0,.16,1.116,.198,.192,2.079,20)
    box(0,.051,1.365,.367,.244,.828,19)
    box(0,-.113,1.349,.689,.165,.786,22)
    box(0,-.198,1.359,.587,.034,.672,21)
    box(0,-.231,1.359,.352,.044,.013,18)
    box(0,-.231,1.359,.013,.044,.352,18)


def console():
    for s in (-1,1):
        box(.695*s,0,.396,.203,.744,.792,20)
    box(0,0,.804,1.772,.842,.094,22)
    for s in (-1,1):
        box(.383*s,.187,1.018,.119,.11,.37,18)
        screen(.383*s,.145,1.253,.736,.483)
        box(.383*s,-.147,.878,.512,.198,.056,17)
        for i in range(3):
            box(.383*s,-.2+.056*i,.913,.446,.029,.022,19)


items={
    scanner:("Ring scanner","open bore",None,(-3,2.334,0,0)),
    table:("Imaging couch","table pad",None,(0,2.334,0,0)),
    cart:("Ultrasound cart","probe monitor",(.611,1.541,.535),(3,2.334,0,0)),
    shield:("Rolling divider","screen barrier",(1.129,1.989,.294),(-3,-2.334,0,0)),
    panel:("Detector stand","upright panel",(.634,2.128,.491),(0,-2.334,0,0)),
    console:("Scan workstation","dual display",None,(3,-2.334,0,0)),
}
proxies={
    "scanner":[proxy(0,.302,0,1.86,.604,1.043),proxy(0,1.949,0,1.63,.446,1.036)]+[proxy(s*.761,1.165,0,.462,1.122,1.041) for s in (-1,1)],
    "table":[proxy(0,.379,-.192,.638,.758,1.169),proxy(0,.854,0,.714,.182,2.092)],
    "console":[proxy(s*.695,.389,0,.203,.778,.744) for s in (-1,1)]+[proxy(0,.804,0,1.772,.094,.842),proxy(0,1.172,-.145,1.498,.642,.13)],
}
route=[(-5.455,0),(5.476,0)]
