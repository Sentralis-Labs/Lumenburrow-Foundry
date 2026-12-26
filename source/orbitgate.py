"""Retro Orbital Terminal. Three metre gate bays."""
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
theme=["retro","orbital","terminal"]
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
title="Retro Orbital Terminal"
category="structure"


def portal():
    for s in (-1,1):
        box(1.212*s,0,1.44,.576,.636,2.88,18)
        box(1.297*s,0,.322,.406,.767,.644,17)
        box(1.106*s,-.334,1.514,.116,.061,1.647,24)
        for i in range(4):
            box(s*1.35,-.329,.931+.167*i,.174,.054,.076,20)
    box(0,0,2.637,1.874,.649,.486,18)
    box(0,-.327,2.661,1.702,.093,.16,24)


def pressure():
    box(0,0,1.438,3,.387,2.876,16)
    for s in (-1,1):
        box(.719*s,-.21,1.344,1.353,.142,2.688,31)
        for z in (.377,2.33):
            box(.735*s,-.288,z,1.217,.049,.206,17)
        box(.709*s,-.293,1.609,.821,.043,.244,22)
        box(.126*s,-.291,1.325,.104,.051,2.652,28)
    box(0,-.193,2.769,1.095,.097,.106,29)


def collar():
    for s in (-1,1):
        box(1.225*s,0,1.142,.55,1.313,2.284,17)
        for i in range(4):
            box(1.216*s,.45-i*.315,1.178,.525,.142,2.356,19)
        box(1.212*s,-.694,1.118,.348,.082,1.942,23)
    box(0,0,2.592,3,1.314,.616,18)
    for i in range(7):
        box((i-3)*.372,-.686,2.59,.251,.079,.133,27 if i%2 else 29)


def window():
    box(0,0,1.436,3,.372,2.872,18)
    box(0,-.18,1.736,2.789,.184,1.538,16)
    for i in range(3):
        x=(i-1)*.892
        box(x,-.273,1.741,.809,.039,1.32,22)
        for j in range(2):
            rod((x-.246,-.302,1.56+j*.318),(x+.014,-.302,1.87+j*.318),.028,24,6)
    for i in range(3):
        box(0,-.196,.494+i*.073,3,.042,.063,27+i)


def sign():
    for s in (-1,1):
        box(s*.984,0,.091,.481,.627,.182,17)
        box(s*.984,0,1.218,.149,.211,2.436,31)
    box(0,0,2.339,2.451,.284,1.095,18)
    box(0,-.144,2.339,2.311,.061,.969,16)
    for i in range(4):
        x=-.872+i*.476
        for s in (-1,1):
            rod((x,-.187,2.339+s*.261),(x+.234,-.187,2.339),.071,24 if i<3 else 29,6)


def console():
    box(0,0,.163,1.476,.881,.326,17)
    box(0,0,.774,1.109,.731,.901,18)
    box(0,0,1.244,1.582,1.122,.217,19)
    box(0,.316,1.691,1.32,.256,.744,17)
    box(0,.179,1.711,1.199,.036,.61,22)
    for i in range(5):
        box(-.103,.152,1.512+.1*i,.879-i*.091,.023,.048,24)
        box(-.49+.211*i,-.27,1.379,.136,.143,.057,27+i%3)
    box(.568,-.264,1.391,.236,.336,.109,23)


items={
    portal:("Passenger portal","cyan trim",None,(-3,2.241,0,0)),
    pressure:("Pressure doors","sealed leaves",(3,2.871,.493),(0,2.241,0,0)),
    window:("Observation bay","triple pane",(3,2.872,.421),(3,2.241,0,0)),
    collar:("Docking collar","ribbed walls",None,(-3,-2.239,0,0)),
    sign:("Boarding arrows","departure sign",(2.241,2.694,.319),(0,-2.239,0,0)),
    console:("Flight desk","manifest screen",(1.473,1.817,.867),(3,-2.239,0,0)),
}
proxies={"portal":[proxy(s*1.212,1.44,0,.576,2.88,.636) for s in (-1,1)]+[proxy(0,2.637,0,1.848,.486,.649)],
         "collar":[proxy(s*1.225,1.142,0,.55,2.284,1.313) for s in (-1,1)]+[proxy(0,2.592,0,3,.616,1.314)]}
route=[(-5.812,0),(5.847,0)]
