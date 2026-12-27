"""Mine Shaft Access and Landings. Elevated route between two braced staging bays."""
from math import cos, pi, sin
from source.mesh import box, loft, palette, pot, rod
from source.collision import box as proxy

category = "structure"
palette.extend("202736 313946 49586b 748393 a0b8bf f4e1b4 af6c34 d59542 f9be4c f7dc77 8f3329 e14c2f 23474d 347071 5ba19b 875336 50302c".split())
sides = (-1,1)

title = "Mine Shaft Access and Landings"
theme = ["mining", "underground", "access"]


def trestle():
    for s in sides:
        x = s*.838
        for t in sides:
            y = t*.842
            box(x,y,.082,.307,.307,.164,17)
            box(x,y,1.232,.152,.152,2.234,28)
            box(x,y,.601,.194,.185,.863,29)
            box(x,y,1.096,.187,.198,.144,23)
            rod((x,y,1.855),(x*.538,y,2.304),.073,28,4)
        box(x,0,2.315,.227,1.92,.17,18)
    box(0,.84,2.305,1.714,.158,.173,17)
    for s in sides:
        rod((s*.839,.831,.418),(-s*.839,.831,2.212),.065,29,4)
    box(0,.812,1.319,.216,.181,.261,22)


def notch():
    # The ladder uprights meet the open edge at depth 0.03.
    box(0,.515,.1,2,.97,.2,18)
    for s in sides:
        box(s*.791,-.485,.1,.418,1.03,.2,17)
        for i in range(5):
            box(s*.611,-.904+i*.209,.198,.056,.129,.018,24)
        box(s*.857,.918,.659,.069,.068,1.056,28)
        box(s*.857,.918,.301,.134,.134,.246,23)
    box(0,.918,1.174,1.946,.094,.076,24)
    box(0,.918,.713,1.811,.057,.064,29)
    for i in range(6):
        box((i-2.5)*.297,.081,.192,.179,.057,.016,24)
    for y in (-.931,.91):
        box(-.937,y,.682,.079,.071,1.083,28)
    box(-.937,0,1.181,.081,1.931,.081,23)
    box(-.937,0,.737,.054,1.929,.055,18)


def ladder():
    for s in sides:
        x = s*.35
        box(x,-.023,1.773,.087,.106,3.546,29)
        box(x,-.023,3.175,.112,.117,.696,24)
        box(x,-.023,.073,.154,.229,.146,18)
    for i in range(9):
        box(0,-.044,.278+i*.281,.682,.109,.062,20)
    for z in (.741,1.421,2.116):
        for i in range(8):
            a,b = i*pi/8,(i+1)*pi/8
            rod((.421*cos(a),-.039-.787*sin(a),z),
                (.421*cos(b),-.039-.787*sin(b),z),.033,23,5)
        for s in sides:
            box(s*.392,-.041,z,.123,.076,.074,22)
    for i in (2,4,6):
        a = i*pi/8
        box(.421*cos(a),-.039-.787*sin(a),1.426,.052,.052,1.446,18)


def span():
    box(0,0,.064,2,1.81,.128,16)
    for i in range(10):
        box((i-4.5)*.2,0,.15,.191,1.813,.1,19 if i%2 else 18)
    for s in sides:
        y = s*.921
        box(0,y,.11,2,.143,.18,28)
        for t in sides:
            x = t*.948
            box(x,y,.727,.077,.079,1.099,29)
            box(x,y,.246,.098,.153,.212,23)
            rod((x,y,.339),(-x,y,1.163),.037,29,5)
        box(0,y,1.249,2,.104,.098,24)
        box(0,y,.766,.137,.112,.169,20)
        box(0,y,.761,.156,.125,.049,27)


def refuge():
    box(0,0,.1,2,2,.2,18)
    for s in sides:
        box(s*.82,.811,.695,.08,.088,1.054,29)
        box(s*.847,-.84,.711,.087,.083,1.081,29)
        box(0,s*.834,1.212,1.789,.112,.09,24)
        box(0,s*.845,.284,1.967,.071,.217,28)
    for y in (-.822,.822):
        box(.909,y,.734,.114,.114,1.097,28)
        box(.818,y,.495,.135,.14,.432,26)
    box(.909,0,1.225,.118,1.847,.112,24)
    for y in (-.611,.611):
        box(.699,y,.411,.391,.106,.486,28)
        rod((.875,y,.366),(.441,y,.664),.077,29,4)
    for x in (.51,.713,.916):
        box(x,0,.684,.178,1.402,.092,31)
    for z in (.925,1.096):
        box(.921,0,z,.113,1.608,.156,31)
    box(.929,0,.908,.091,1.74,.554,17)


def gate():
    for s in sides:
        y = s*.76
        box(0,y,.069,.391,.146,.138,16)
        box(0,y,1.239,.137,.111,2.349,28)
        box(0,y,.622,.184,.14,.774,27)
        for z in (.39,.827,2.129):
            box(0,y,z,.212,.146,.09,21)
        rod((0,y,2.217),(0,s*.433,2.395),.066,23,4)
    box(0,0,2.424,.257,1.66,.177,17)
    box(0,0,2.298,.189,1.44,.083,24)
    for i in range(5):
        box(0,(i-2)*.282,2.289,.199,.124,.089,26)
    pot(0,0,2.487,[(0,.157),(.111,.157)],18,10)
    pot(0,0,2.581,[(0,.124),(.183,.104),(.219,.045)],27,10)


def strop():
    box(0,0,.078,.258,.673,.156,18)
    box(0,0,.862,.119,.123,1.513,28)
    box(0,0,1.589,.173,.19,.228,23)
    rod((0,0,1.664),(.509,0,1.851),.064,29,4)
    rod((0,0,1.263),(.402,0,1.808),.048,28,4)
    rod((.47,-.095,1.829),(.47,.095,1.829),.142,17,10)
    rod((.47,-.118,1.829),(.47,.118,1.829),.076,24,10)
    for y in (-.106,.106):
        rod((.503,y,1.843),(.536,y,.842),.018,20,6)
        rod((.536,y,.852),(.454,0,.672),.036,23,6)
    box(.453,0,.649,.122,.207,.097,27)


def stretcher():
    box(0,0,.077,1.429,.344,.154,16)
    for s in sides:
        x = s*.438
        box(x,0,1.061,.069,.143,1.944,29)
        box(x,-.073,.984,.096,.114,1.648,24)
        for z in (.312,1.604):
            box(x,-.065,z,.144,.19,.129,17)
    box(0,-.061,.983,.851,.141,1.591,23)
    for z in (.622,1.396):
        box(0,-.148,z,.926,.066,.104,28)
        box(0,-.19,z,.186,.059,.111,20)
    box(0,-.142,1.643,.518,.133,.18,21)
    for s in sides:
        box(s*.292,-.009,1.831,.067,.057,.401,18)
    box(0,-.009,2.013,.654,.062,.069,18)


items = {
    trestle: ("Cross braced landing trestle","trestle access support",None,[(x,0,0,0) for x in (-2,2)]),
    notch: ("Notched ladder landing","recess landing",None,(-2,0,2.4,0)),
    ladder: ("Hooped ascent ladder","ladder rungs",None,(-2,0,0,0)),
    span: ("Truss walkway span","bridge rail",None,(0,0,2.4,0)),
    refuge: ("Seated recovery landing","bench landing",None,(2,0,2.4,0)),
    gate: ("Head clearance warning arch","alarm arch",None,(0,0,2.6,0)),
    strop: ("Retractable lifeline davit","lifeline strop",None,(-2.763,-.459,2.6,0)),
    stretcher: ("Vertical rescue board station","rescue stretcher",None,(2,.504,0,0)),
}
proxies = {
    "trestle": [proxy(x*.838,1.193,-y*.842,.226,2.386,.211) for x in sides for y in sides]+
                [proxy(x*.838,2.3,0,.218,.166,1.408) for x in sides]+[proxy(0,1.352,-.838,1.465,1.812,.103)],
    "notch": [proxy(0,.1,-.515,2,.2,.97),proxy(0,.69,-.914,1.91,.96,.083),proxy(-.938,.702,0,.077,.999,1.766)]+
             [proxy(s*.791,.1,.485,.418,.2,1.03) for s in sides],
    "ladder": [proxy(0,1.281,.022,.792,2.562,.106)]+[proxy(s*.35,3.065,0,.093,.97,.103) for s in sides],
    "span": [proxy(0,.1,0,2,.2,1.81)]+[proxy(0,.728,s*.92,1.987,1.05,.103) for s in sides],
    "refuge": [proxy(0,.1,0,2,.2,2),proxy(.736,.691,0,.45,.955,1.451)]+
              [proxy(0,.704,s*.842,1.824,.986,.083) for s in sides],
    "gate": [proxy(0,1.194,s*.752,.137,2.363,.119) for s in sides]+[proxy(0,2.398,0,.235,.181,1.389)],
    "strop": [proxy(0,.818,0,.126,1.636,.134)],
    "stretcher": [proxy(0,1,.051,.901,2,.203)],
}
route = [(-2.024,-.344),(2.018,-.344)]
route_height = 3.51
