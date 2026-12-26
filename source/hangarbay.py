"""Retro Walker Hangar. Six metre docking grid with a 16 cm deck."""
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("171d2c 2f3245 455469 78879b 95b0bc 376577 208f99 6dddc8 9c334b e34b3b fb8348 e6a441 ffe994 c4c4af fce8bd fffff3".split())
theme=["retro","industrial","walker"]

title="Retro Walker Hangar"
category="structure"


def pad():
    box(0,0,.051,6,6,.102,17)
    for j in range(6):
        for k in range(6):
            x,y=j-2.5,k-2.5
            box(x,y,.131,.996,.996,.058,18 if j in (0,5) else 19)
            if j in (0,5):
                box(x,y,.161,.094,.738,.005,27)
    for s in (-1,1):
        for t in (-1,1):
            box(1.95*s,2.262*t,.162,.73,.107,.004,30)
            box(2.25*s,2.02*t,.162,.099,.441,.004,30)


def tower(x,y,h,c):
    box(x,y,.16+h/2,.728,1.082,h,17)
    box(x,y,.646,.874,1.25,.972,c)
    box(x,y-.511,h*.567,.437,.213,h*.491,21)
    for i in range(4):
        box(x,y-.631,1.574+i*.272,.287,.057,.092,23)
    box(x,y,h+.083,.913,1.221,.203,c)


def portal():
    pad()
    for s in (-1,1):
        tower(s*2.534,0,4.568,26)
    box(0,0,4.727,6,1.391,.613,18)
    for i in range(7):
        box((i-3)*.618,-.737,4.757,.417,.104,.229,27 if i%2 else 16)


def lift():
    pad()
    for s in (-1,1):
        x=s*2.515
        tower(x,.549,3.871,22)
        rod((x,.119,2.856),(x,-1.851,2.856),.168,19,8)
        box(x,-1.723,2.716,.457,.516,.512,21)
        rod((x,-1.723,2.591),(x,-1.723,1.07),.078,16,8)
        box(x,-1.723,1.015,.266,.372,.184,27)


def charge():
    pad()
    for s in (-1,1):
        x=2.518*s
        pot(x,1.703,.16,[(0,.445),(.314,.445),(.442,.348),(2.603,.348)],17,8)
        for j in range(4):
            pot(x,1.703,.851+j*.409,[(0,.381),(.243,.381)],22 if j!=3 else 23,8)
        rod((x,1.703,2.671),(x,.571,2.67),.137,27,8)
        rod((x,.612,2.724),(x,.612,1.85),.093,18,8)
        box(x,.608,1.777,.382,.351,.411,30)


def wash():
    pad()
    for s in (-1,1):
        for t in (-1,1):
            x,y=s*2.521,t*1.953
            box(x,y,1.69,.582,.618,3.06,21)
            for i in range(5):
                rod((x,y,.611+.504*i),(s*2.014,y,.754+.504*i),.118,23,6)
            box(x,y,3.28,.662,.744,.166,20)
        box(2.536*s,0,3.456,.517,4.816,.211,18)


def gate():
    pad()
    for s in (-1,1):
        box(2.511*s,0,.493,.707,5.99,.666,16)
        for j in range(6):
            box(2.511*s,j-2.5,.861,.554,.933,.129,25 if j%2 else 30)
        box(2.511*s,1.942,1.803,.389,.419,1.813,18)
        box(2.511*s,1.942,2.923,.55,.58,.788,17)
        for i in range(2):
            rod((2.511*s,1.721,2.738+.354*i),(2.511*s,1.578,2.738+.354*i),.143,23 if i==0 else 24,8)


items={
    portal:("Hangar portal","entry clearance",None,(-6,4.244,0,0)),
    pad:("Landing pad","flat deck",None,(0,4.244,0,0)),
    charge:("Twin power banks","charge bay",None,(6,4.244,0,0)),
    lift:("Service hoists","cable winch",None,(-6,-4.244,0,0)),
    wash:("Wash nozzles","cleaning bay",None,(0,-4.244,0,0)),
    gate:("Departure signals","dispatch lights",None,(6,-4.244,0,0)),
}
base=proxy(0,.08,0,6,.16,6)
proxies={
    "pad":[base],
    "portal":[base,proxy(0,4.729,0,4.14,.617,1.39)]+[proxy(s*2.534,2.47,0,.914,4.62,1.21) for s in (-1,1)],
    "lift":[base]+[proxy(s*2.515,2.116,-.549,.913,3.912,1.225) for s in (-1,1)]+[proxy(s*2.515,1.97,1.13,.457,2.011,1.741) for s in (-1,1)],
    "charge":[base]+[proxy(s*2.518,1.523,-1.32,.893,2.726,1.63) for s in (-1,1)],
    "wash":[base]+[proxy(s*2.4,1.842,t*1.953,.916,3.364,.744) for s in (-1,1) for t in (-1,1)]+[proxy(s*2.536,3.456,0,.517,.211,3.16) for s in (-1,1)],
    "gate":[base]+[proxy(s*2.511,.543,0,.707,.766,6) for s in (-1,1)]+[proxy(s*2.511,2.123,-1.942,.55,2.394,.662) for s in (-1,1)],
}
route=[(-9.757,0),(9.757,0)]
