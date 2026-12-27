"""Cue Lights and Backstage Communications. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["theatre","stage","backstage"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("201e28 493433 865747 b38560 e0b46a f3e4c7 481a33 81273e f5b437 41404a 958c88 b53e47".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)

title = "Cue Lights and Backstage Communications"

def tower():
    pot(0,0,0,[(0,.317),(.117,.313)],I,8)
    rod((0,0,.097),(0,0,1.206),.052,B,8)
    for i,c in enumerate((C,G,W)):
        z=1.167+i*.283
        pot(0,0,z,[(0,.176),(.071,.173)],D,10)
        pot(0,0,z+.063,[(0,.151),(.231,.152)],c,10)
    pot(0,0,2.013,[(0,.181),(.108,.092)],I,10)


def arrows():
    for s in sides:
        box(s*.493,0,.062,.167,.562,.124,I)
        box(s*.493,0,.574,.088,.095,.971,H)
    box(0,0,1.258,1.446,.228,.614,D)
    for s in sides:
        c=G if s<0 else C
        box(s*.36,-.114,1.263,.497,.049,.072,c)
        for z in sides:
            rod((.62*s,-.125,1.263),(.424*s,-.125,1.263+.182*z),.054,c)
        box(.592*s,-.136,1.263,.084,.08,.083,c)
    box(0,0,1.588,1.517,.337,.086,F)


def station():
    box(0,0,.067,.526,.632,.134,D)
    box(0,.071,.869,.266,.168,1.583,H)
    box(0,0,1.407,.486,.326,.614,I)
    for i in range(5):
        box(.043,-.162,1.427+.05*i,.241,.035,.024,D)
    box(.055,-.169,1.246,.181,.041,.084,G)
    box(-.238,-.148,1.408,.101,.127,.457,S)
    for z in (1.207,1.607):
        box(-.243,-.151,z,.158,.187,.129,F)
    bend([(-.243,-.156,1.17),(-.254,-.15,.88),(-.042,-.15,.776),(.081,-.15,1.155)],.019,D)


def headset():
    pot(0,0,0,[(0,.369),(.106,.349)],D,8)
    box(0,.098,.652,.118,.104,1.157,B)
    rod((0,.122,1.183),(0,-.225,1.183),.081,T,8)
    bend([(.316*cos(i*pi/8),-.109,.907+.343*sin(i*pi/8)) for i in range(9)],.046,I)
    for s in sides:
        rod((.217*s,-.109,.919),(.392*s,-.109,.919),.153,F,10)
        rod((.202*s,-.109,.919),(.251*s,-.109,.919),.134,D,10)
    bend([(-.36,-.138,.89),(-.298,-.322,.763),(.016,-.361,.756)],.02,B)
    box(.02,-.36,.754,.126,.086,.093,D)


def pedal():
    box(0,0,.048,.636,.491,.096,I)
    for s in sides:
        x=.153*s
        loft([[(x+u,y,z+a*y) for u,y in [(-.119,-.206),(.119,-.206),(.119,.193),(-.119,.193)]]
              for z,a in ((.084,0),(.184,.241))],F if s<0 else D)
        for i in range(5):
            box(x,-.139+i*.054,.151+i*.013,.206,.024,.021,B)
        box(x,.153,.224,.194,.046,.028,G if s<0 else W)
    box(0,.243,.126,.643,.061,.126,H)


def relay():
    box(0,0,.614,.766,.612,1.228,F)
    box(0,-.311,.762,.657,.054,.771,D)
    for i in range(4):
        x=(i-1.5)*.149
        for j in range(3):
            rod((x,-.334,.732+.157*j),(x,-.383,.732+.157*j),.055,C if i==j else W,8)
        box(x,-.351,.492,.084,.096,.143,G)
    box(0,-.315,.212,.533,.041,.117,I)
    for s in sides:
        box(.356*s,0,.183,.104,.656,.366,D)


def radio():
    box(0,0,.451,.407,.401,.902,H)
    box(0,0,.909,1.071,.543,.114,I)
    box(0,0,1.038,.973,.283,.17,S)
    for i in range(4):
        x=(i-1.5)*.234
        box(x,0,1.231,.18,.127,.341,D)
        box(x,-.063,1.329,.114,.031,.061,B)
        box(x,-.063,1.209,.083,.027,.053,G)
        rod((x-.057,0,1.399),(x-.057,0,1.686),.018,I)


def repeater():
    box(0,0,.073,.879,.684,.146,O)
    for s in sides:
        box(s*.381,.061,.319,.118,.128,.432,I)
        stud(s*.381,-.001,.431,.069)
    box(0,0,.486,.742,.452,.451,D)
    rod((0,-.201,.486),(0,-.257,.486),.193,P,12)
    box(0,-.124,.724,.781,.712,.063,F)
    for s in sides:
        box(s*.352,-.342,.507,.061,.279,.409,F)
    for i in range(-2,3):
        x=i*.081
        box(x,-.263,.48,.019,.029,.398,I)
    box(0,-.266,.481,.451,.028,.027,I)


items = {
    tower: ("Three lens cue tower","indicator",(.518,1.986,.522),(-4.5,1.967,0,0)),
    arrows: ("Direction cue panel","entrance",(1.271,1.535,.472),(-1.5,1.967,0,0)),
    station: ("Backstage handset","talkback",(.487,1.643,.389),(1.5,1.967,0,0)),
    headset: ("Boom headset stand","communications",(.658,1.217,.533),(4.5,1.967,0,0)),
    pedal: ("Twin floor call switch","foot",(.63,.193,.51),(-4.5,-1.967,0,0)),
    relay: ("Cue relay cabinet","relay",(.759,1.203,.621),(-1.5,-1.967,0,0)),
    radio: ("Crew radio dock","charging",(.887,1.361,.432),(1.5,-1.967,0,0)),
    repeater: ("Hooded cue repeater","beacon",(.819,.731,.647),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
