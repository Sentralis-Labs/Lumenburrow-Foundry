"""Crownwhirl. Six-place carousel pavilion."""
title="Crownwhirl   /   Fairground"
from source.mesh import box,pot,rod,palette,loft
from math import pi,sin,cos
palette.extend("281f38 593040 863746 b33b46 dc6042 e99945 f8ca69 f5e2aa 163c51 1c636f 48a39a 8dc8a4 854732 b8613b c78851 734463".split())
category="structure"
theme=["fantasy","festival"]

from source.collision import box as proxy


def deck():
    pot(0,0,0,[(0,4.18),(.078,4.33),(.29,4.33)],24,24)
    pot(0,0,.29,[(0,4.4),(.058,4.4)],22,24)
    pot(0,0,.348,[(0,4.36),(.052,4.36)],29,24)
    for i in range(24):
        a,b=i*pi/12,(i+1)*pi/12
        def wedge(z):
            return [(r*cos(t),r*sin(t),z) for r,t in [(.4,a),(4.32,a),(4.32,b),(.4,b)]]
        loft([wedge(.4),wedge(.41)],30 if i%2 else 29)
        t=(a+b)/2
        rod((4.25*cos(t),4.25*sin(t),.184),(4.34*cos(t),4.34*sin(t),.184),.096,23,6)


def drum():
    pot(0,0,0,[(0,1),(.18,1),(.36,.82),(2.29,.82),(2.47,1),(2.65,1)],18,16)
    for i in range(16):
        t=i*pi/8
        x,y=.82*cos(t),.82*sin(t)
        pot(x,y,.325,[(0,.099),(.16,.067),(1.84,.067),(2,.099)],22,6)
        a=t+pi/16
        rod((.794*cos(a),.794*sin(a),1.325),(.844*cos(a),.844*sin(a),1.325),.137,27,4)
    for z in [.16,2.414]:
        pot(0,0,z,[(0,1.015),(.076,1.015)],23,16)


def canopy():
    pot(0,0,0,[(0,4.55),(.28,4.55)],25,24)
    for i in range(24):
        a,b=i*pi/12,(i+1)*pi/12
        def panel(z,r):
            return [(d*cos(t),d*sin(t),z) for d,t in [(r*.8,a),(r,a),(r,b),(r*.8,b)]]
        loft([panel(.28,4.62),panel(1.56,.41)],19 if i%2 else 23)
        t=(a+b)/2
        rod((4.46*cos(t),4.46*sin(t),.151),(4.558*cos(t),4.558*sin(t),.151),.126,22,8)
    pot(0,0,1.48,[(0,.58),(.15,.58),(.26,.095),(.91,.056)],22)
    box(.381,0,2.121,.742,.053,.416,19)
    box(.801,0,2.042,.136,.053,.258,20)

def step():
    for i in range(2):
        h=.137*(i+1)
        y=(i-.5)*.416
        box(0,y,h/2,1.94,.416,h,24)
        box(0,y-.194,h-.033,1.95,.067,.053,22)
    for x in [-.91,.91]:
        for y,h in [(-.32,1.04),(.32,1.256)]:
            pot(x,y,0,[(0,.066),(h,.066)],22,8)
        rod((x,-.37,1.023),(x,.37,1.273),.067,19,8)


def booth():
    box(0,0,.521,1.64,1.28,1.042,25)
    for i in range(7):
        box((i-3)*.221,-.647,.526,.168,.026,.841,24)
    box(0,-.137,1.094,1.811,1.62,.104,29)
    for x in [-.739,.739]:
        for y in [-.574,.574]:
            box(x,y,1.786,.118,.118,1.28,22)
    box(0,.607,1.786,1.452,.069,1.28,24)
    for i in range(9):
        box((i-4)*.237,0,2.479,.237,1.782,.178,19 if i%2 else 23)
    box(0,-.807,2.262,1.54,.107,.322,18)
    for x in [-.4,0,.4]:
        rod((x,-.85,2.26),(x,-.884,2.26),.128,22,4)
    box(.49,-.63,1.226,.288,.307,.16,19)
    box(.49,-.63,1.345,.219,.256,.078,23)


def rail():
    for x in [-.98,.98]:
        pot(x,0,0,[(0,.211),(.091,.211),(.216,.066),(.94,.066)],24)
        pot(x,0,.94,[(0,.073),(.13,.131),(.24,.041)],22,8)
    for j in range(8):
        def point(i):
            return (.98*(i-4)/4,0,.654+.019*(i-4)**2)
        rod(point(j),point(j+1),.058,19,8)


items={
    deck:("Turntable","planked round",(8.6,.41,4.6),(0,0,0,0)),
    drum:("Mirror drum","fluted hub",(1.6,2.65,1.6),(0,0,.41,0)),
    canopy:("Striped canopy","flag roof",None,(0,0,3.06,0)),
    step:("Boarding step","brass handrails",(1.94,.274,.83),(0,-4.816,0,0)),
    booth:("Token office","ride tickets",(1.78,2.53,1.62),(-4.86,-4.62,0,0)),
    rail:("Queue rope","velvet cord",(2.09,1.04,.21),(3.5,-5.157,0,0)),
}
proxies={"deck":[proxy(0,.205,0,8.6,.41,1.66)]+[
    proxy(0,.205,s*y,w,.41,d)
    for s in [-1,1] for y,w,d in [(1.58,7.54,1.5),(2.93,5.92,1.2),(3.945,3.2,.83)]]}
route=[(-2.3,2.1),(2.3,2.1)]
route_height=1.33
