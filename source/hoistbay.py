"""Receiving gallery with floor wells placed ahead of the lower lintels."""
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("302630 48302c 6c3d2b a46138 c48a48 e8b961 f7e0a4 123740 17565a 248180 60ada0 744442 b35337 de9e41 4b535c 868c89".split())
sides = (-1,1)
theme = ["medieval","river","warehouse"]

title = "Warehouse Lifting Galleries and Floor Hatches"


def well():
    box(0,.625,.069,3,1.75,.138,17)
    for i in range(10):
        box(0,-.1625+i*.175,.165,3,.168,.07,19+i%2)
    for s in sides:
        box(s*1.108,-.875,.099,.784,1.25,.198,18)
        box(s*.781,-.811,.183,.117,1.12,.034,16)
        for i in range(4):
            box(s*1.16,-.425-.286*i,.18,.482,.213,.04,19+i%2)
    box(0,-1.423,.1,1.465,.154,.2,17)


def raised():
    well()
    for i in range(4):
        box(.179+i*.358-.716,-.307,.733,.351,.102,1.075,24+i%2)
    for x in (-.519,.519):
        box(x,-.373,.729,.083,.058,1.091,16)
        rod((x-.107,-.357,.238),(x+.107,-.357,.238),.066,29,8)
    for z in (.349,1.132):
        box(0,-.41,z,1.39,.072,.088,17)


def rollers():
    for s in sides:
        box(s*1.104,0,.1,.792,3,.2,19)
        box(s*.731,0,.094,.103,3,.184,16)
    for i in range(12):
        y = (i-5.5)*.247
        rod((-.751,y,.099),(.751,y,.099),.101,30 if i%3 else 31,10)
        for s in sides:
            box(s*.882,y,.176,.133,.088,.048,21)


def flush():
    well()
    for i in range(8):
        box((i-3.5)*.178,-.798,.102,.176,1.094,.194,19+i%2)
    for s in sides:
        box(s*.394,-.798,.189,.112,1.151,.022,16)
        for y in (-.334,-1.259):
            box(s*.394,y,.191,.177,.104,.018,29)
        box(s*.123,-.775,.183,.138,.299,.034,24)
        box(s*.123,-.775,.198,.068,.229,.004,29)


def windlass():
    for s in sides:
        x = s*.975
        box(x,0,.099,.28,.741,.198,17)
        box(x,0,1.199,.181,.207,2.349,18)
        box(x,0,2.263,.282,.29,.127,16)
        rod((x,0,1.744),(x*.565,0,2.312),.092,17)
    box(0,0,2.382,2.314,.245,.192,18)
    rod((-1.304,0,1.975),(1.146,0,1.975),.096,30,8)
    rod((-.405,0,1.975),(.405,0,1.975),.225,19,12)
    for s in sides:
        rod((s*.434,0,1.975),(s*.374,0,1.975),.291,16,12)
    for i in range(8):
        rod((-.36+i*.091,0,1.975),(-.284+i*.091,0,1.975),.244,20+i%2,12)
    rod((-1.264,0,1.975),(-1.264,0,1.526),.057,29,6)
    rod((-1.231,0,1.526),(-1.456,0,1.526),.062,17,8)
    for x in (-.225,.225):
        rod((x,-.197,1.897),(x,-.197,.773),.035,20,7)
    box(0,-.197,.774,.669,.121,.097,16)
    rod((0,-.275,.774),(0,-.114,.774),.104,29,8)


def rail():
    for x in (-1.299,0,1.299):
        box(x,0,.546,.103,.117,1.092,17)
        box(x,0,.124,.166,.17,.248,16)
        box(x,0,1.022,.156,.154,.055,29)
    for s in sides:
        rod((s*.085,0,.225),(s*1.25,0,.919),.063,18)
        for z in (.212,.922):
            box(s*.668,0,z,1.295,.101,.099,18)
    box(0,0,1.123,2.765,.154,.102,19)


def stop():
    for x in (-.824,.824):
        box(x,0,.118,.161,.576,.236,16)
        rod((x,.234,.128),(x,-.118,.54),.092,30)
    box(0,-.115,.519,1.96,.134,.229,17)
    for i in range(9):
        box((i-4)*.214,-.177,.519,.179,.073,.174,21 if i%2 else 24)


def banner():
    for s in sides:
        box(s*.826,0,.123,.343,.35,.246,30)
        box(s*.826,0,1.184,.169,.191,2.27,17)
        pot(s*.826,0,2.289,[(0,.132),(.16,.086),(.27,.018)],29,6)
    box(0,0,2.159,1.874,.176,.156,18)
    for i in range(7):
        x = (i-3)*.194
        h = 1.608-.129*abs(i-3)
        box(x,-.089,2.191-h/2,.191,.101,h,24+i%2)
        box(x,-.132,2.19-h,.189,.069,.076,29)
    rod((0,-.113,1.457),(0,-.174,1.457),.483,23,8)
    for s in sides:
        rod((s*.296,-.184,1.568),(0,-.184,1.216),.069,21)
    box(0,-.183,1.697,.455,.074,.088,21)


def loading():
    for s in sides:
        x = s*1.378
        box(x,0,1.275,.234,.276,2.55,17)
        box(x,0,.174,.243,.354,.348,16)
        for i in range(5):
            box(s*1.173,0,.251+.479*i,.309,.13,.476,19+i%2)
        for z in (.313,2.22):
            box(s*1.208,-.091,z,.455,.099,.088,16)
        rod((s*1.36,0,2.063),(s*.872,0,2.615),.102,18)
    box(0,0,2.538,3,.311,.176,18)
    for i in range(14):
        box((i-6.5)*.207,-.132,2.487,.204,.108,.155,24+i%2)
    box(0,-.181,2.414,2.925,.047,.058,21)


items = {
    raised: ("Open cargo well","hatch raised deck",None,(-3,0,0,0)),
    rollers: ("Freight roller floor","deck rollers",(3,.2,3),(0,0,0,0)),
    flush: ("Flush twin hatch","hatch floor",(3,.2,3),(3,0,0,0)),
    windlass: ("Hand wound lifting frame","winch drum",None,(-3,-.901,.2,0)),
    rail: ("Cross stay edge rail","gallery guard",(2.713,1.153,.152),(3,-1.362,.2,0)),
    stop: ("Roller end arrestor","freight bumper",None,(0,-1.145,.2,0)),
    banner: ("Guild landing standard","banner marker",(1.842,2.319,.265),(-3,1.292,.2,0)),
    loading: ("Freight gallery portal","lintel striped",None,(0,1.292,.2,0)),
}
proxies = {
    "raised": [proxy(0,.1,-.625,3,.2,1.75),proxy(0,.1,1.423,1.432,.2,.154),
               proxy(0,.73,.336,1.432,1.06,.157)]+
              [proxy(s*1.108,.1,.875,.784,.2,1.25) for s in sides],
    "windlass": [proxy(s*.975,1.135,0,.228,2.27,.285) for s in sides]+
                [proxy(0,2.064,0,1.677,.765,.492),proxy(0,.796,.197,.67,.172,.14)],
    "stop": [proxy(0,.31,0,1.936,.62,.412)],
    "loading": [proxy(s*1.249,1.21,0,.479,2.42,.258) for s in sides]+[proxy(0,2.517,0,3,.202,.293)],
}
route = [(-3.886,-.521),(3.876,-.521)]
route_height = 1.11
