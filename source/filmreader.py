"""Microfilm Readers and Copy Equipment. Original Classic scenery."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["microfilm","research","archive"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("272f36 434a4c 66543e a17a46 d59748 f7efdb 274343 40625a dbad55 5c6265 a9b6b6 a94943".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)


def bend(points,r,c,n=6):
    for a,b in zip(points,points[1:]):
        rod(a,b,r,c,n)


def spool(x,y,z,r,c,n=10):
    rod((x,y+.109,z),(x,y-.056,z),r*.84,D,n)
    for t in sides:
        rod((x,y+t*.05,z),(x,y+t*.079,z),r,c,n)
    rod((x,y-.067,z),(x,y-.113,z),r*.223,B,8)

title = "Microfilm Readers and Copy Equipment"

def roll():
    box(0,0,.452,1.044,.687,.904,S)
    box(0,0,.909,1.219,.832,.077,B)
    box(0,.132,1.309,1.086,.491,.737,F)
    box(0,-.118,1.379,.896,.061,.496,D)
    box(0,-.151,1.383,.789,.028,.401,W)
    for s in sides:
        spool(s*.397,-.192,1.087,.119,I)
    box(0,-.139,1.087,.753,.029,.03,D)
    box(0,-.214,1.057,.174,.233,.15,B)
    stud(0,-.319,1.064,.043)


def fiche():
    for s in sides:
        box(.399*s,0,.394,.117,.531,.788,I)
    box(0,0,.802,1.031,.733,.087,F)
    box(0,.262,1.184,.679,.231,.704,D)
    box(0,.076,1.441,.931,.551,.623,I)
    box(0,-.219,1.454,.811,.053,.514,W)
    box(0,0,1.773,1.002,.684,.091,S)
    box(-.121,-.147,.882,.664,.534,.082,B)
    for i in range(5):
        for j in range(3):
            box(-.341+i*.111,-.304+.131*j,.926,.091,.088,.017,S)
    box(.342,-.278,.91,.148,.136,.14,D)


def printer():
    box(0,0,.531,.923,.722,1.062,I)
    box(0,0,1.227,1.055,.781,.339,F)
    box(0,-.401,1.171,.786,.077,.147,D)
    box(0,-.482,1.133,.821,.509,.079,B)
    box(0,-.537,1.191,.643,.421,.046,W)
    for i in range(4):
        stud(i*.132-.205,-.387,1.321)
    for i in range(5):
        box(0,-.362,.359+i*.073,.653,.019,.031,O)
    box(0,0,1.436,.856,.551,.094,S)


def lenses():
    pot(0,0,0,[(0,.361),(.147,.378)],I,8)
    rod((0,0,.106),(0,0,.908),.104,B,8)
    pot(0,0,.839,[(0,.413),(.127,.459)],S,10)
    for i in range(6):
        a=i*pi/3
        x,y=.269*cos(a),.269*sin(a)
        z=1.134+i*.061
        pot(x,y,.947,[(0,.098),(z-.947,.093)],D,10)
        pot(x,y,z-.04,[(0,.104),(.067,.104)],P,10)
        pot(x,y,z+.017,[(0,.079),(.031,.063)],B,10)
    pot(0,0,.947,[(0,.063),(.682,.061)],F,8)
    pot(0,0,1.61,[(0,.099),(.09,.103)],G,8)


def gate():
    box(0,0,.517,.669,.398,1.034,F)
    box(0,0,1.091,1.463,.343,.146,I)
    for s in sides:
        x=s*.528
        box(x,.132,1.272,.134,.105,.317,S)
        spool(x,-.011,1.358,.214,B)
    box(0,0,1.288,.364,.25,.277,D)
    for x in (-.111,.111):
        rod((x,-.117,1.325),(x,-.171,1.325),.058,G,8)
    box(0,0,1.437,.745,.075,.032,H)


def mask():
    box(0,0,.067,.863,.686,.134,S)
    for s in sides:
        box(s*.316,0,.747,.096,.078,1.322,B)
    box(0,0,1.223,1.094,.166,.81,D)
    box(0,-.088,1.23,.856,.021,.607,W)
    for s in sides:
        box(.353*s,-.101,1.23,.17,.049,.601,I)
        box(0,-.111,1.23+.246*s,.914,.052,.128,F)
        stud(.425*s,-.122,1.23,.036)


def duplicate():
    box(0,0,.709,1.146,.482,1.418,S)
    box(0,0,1.396,1.235,.529,1.049,B)
    for x in sides:
        for z in sides:
            spool(.368*x,-.337,1.39+.254*z,.191,F if x>0 else I)
    for z in (1.099,1.36,1.629):
        box(0,-.303,z,.518,.086,.041,H)
    box(0,-.331,1.366,.227,.254,.72,D)
    box(0,-.461,1.399,.163,.067,.141,C)
    box(0,-.214,.713,1.193,.497,.154,F)


def hood():
    box(0,0,.066,.739,.693,.132,I)
    box(0,.071,.613,.269,.34,.998,S)
    box(0,0,1.229,.718,.66,.423,F)
    loft([[(x*w,y*d,z) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for w,d,z in [(.354,.324,1.42),(.192,.152,1.693)]],D)
    for s in sides:
        x=.102*s
        rod((x,0,1.629),(x,-.263,1.756),.086,I,10)
        rod((x,-.234,1.742),(x,-.291,1.769),.074,O,10)
        stud(x,-.303,1.206,.064)


items = {
    roll: ("Reel screen viewer","reader",(1.051,1.589,.713),(-4.5,1.967,0,0)),
    fiche: ("Sliding fiche reader","microfiche",(.974,1.712,.621),(-1.5,1.967,0,0)),
    printer: ("Reader print return","copy",(.982,1.413,.919),(1.5,1.967,0,0)),
    lenses: ("Magnifier turret","lens",(.743,1.384,.746),(4.5,1.967,0,0)),
    gate: ("Film feed gate","transport",(1.029,1.45,.405),(-4.5,-1.967,0,0)),
    mask: ("Exposure masking frame","aperture",(.888,1.527,.407),(-1.5,-1.967,0,0)),
    duplicate: ("Dual copy transport","duplicate",(1.147,1.872,.63),(1.5,-1.967,0,0)),
    hood: ("Binocular viewing hood","optics",(.674,1.538,.627),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
