"""Cherryplate. Diner interior."""
title="Cherryplate   /   Diner"
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("2c2439 593142 a12b44 dc4143 ff8963 fff1c9 2b556a 438899 60ccbd a5ffe0 97aaba d8e2e5".split())
category="structure"
theme=["modern","urban"]


def booth():
    for i in range(10):
        def strip(z,r,R):
            a,b=i*pi/10,(i+1)*pi/10
            return [(q*cos(t),q*sin(t),z) for q,t in [(R,a),(R,b),(r,b),(r,a)]]
        loft([strip(0,.871,1.537),strip(.352,.843,1.551)],16)
        loft([strip(.352,.817,1.551),strip(.529,.806,1.551)],19)
        loft([strip(.529,1.376,1.622),strip(1.217,1.422,1.622)],18 if i%2 else 19)
        loft([strip(1.217,1.387,1.644),strip(1.284,1.391,1.644)],21)


def table():
    pot(0,0,0,[(0,.429),(.059,.434),(.142,.11),(.721,.081)],26,12)
    pot(0,0,.704,[(0,.696),(.086,.699)],24,16)
    pot(0,0,.771,[(0,.703),(.027,.705)],27,16)
    for s in [-1,1]:
        x=.367*s
        pot(x,.177,.792,[(0,.153),(.037,.202),(.041,.162)],21,12)
        for i in range(3):
            pot(x,.181,.826+i*.034,[(0,.131),(.033,.133)],20,9)
        box(x,.177,.941,.074,.063,.031,4)
        pot(x,-.173,.791,[(0,.074),(.161,.088)],23,8)
        pot(x,-.173,.944,[(0,.072),(.017,.073)],17,8)


def stool():
    pot(0,0,0,[(0,.312),(.054,.312),(.114,.141),(.604,.079),(.664,.231)],26,12)
    pot(0,0,.628,[(0,.317),(.067,.336)],27,12)
    pot(0,0,.682,[(0,.337),(.109,.349),(.153,.311)],19,14)
    for i in range(12):
        def spoke(j):
            return (.256*cos(j*pi/6),.256*sin(j*pi/6),.293)
        rod(spoke(i),spoke(i+1),.023,26,6)
        if i%3==0:
            rod((0,0,.293),spoke(i),.019,26,6)


def sauces():
    pot(0,0,0,[(0,.244),(.061,.25)],26,12)
    pot(0,0,.051,[(0,.024),(.452,.027),(.499,.062)],27,8)
    for i in range(4):
        a=i*pi/2
        x,y=.139*cos(a),.139*sin(a)
        pot(x,y,.056,[(0,.082),(.251,.077),(.302,.049),(.327,.046)],(19,20,21,17)[i],8)
        pot(x,y,.381,[(0,.053),(.032,.055),(.112,.017)],21,8)

def pies():
    box(0,0,.381,1.371,.724,.762,24)
    for j in range(3):
        h=.769+j*.361
        box(0,0,h,1.469,.812,.069,26)
        for s in [-1,1]:
            x=.346*s
            pot(x,0,h+.026,[(0,.239),(.059,.311)],21,10)
            pot(x,0,h+.081,[(0,.247),(.119,.272),(.162,.182)],(18,20,17)[j],10)
            for t in [-1,0,1]:
                box(x+.109*t,0,h+.243,.047,.347,.034,21)
    for s in [-1,1]:
        for t in [-1,1]:
            box(.693*s,.363*t,1.313,.071,.067,1.115,27)
    box(0,0,1.882,1.474,.829,.129,23)


def music():
    box(0,0,.661,1.181,.659,1.322,17)
    rod((0,.327,1.294),(0,-.33,1.294),.598,16,20)
    for s in [-1,1]:
        box(.514*s,-.337,.68,.129,.116,1.292,20)
        box(.37*s,-.36,.478,.061,.112,.901,25)
    for j in range(16):
        def arch(i):
            return (.521*cos(i*pi/16),-.358,1.301+.513*sin(i*pi/16))
        rod(arch(j),arch(j+1),.082,20 if j%2 else 21,7)
    for j in range(9):
        box(0,-.351,.149+j*.091,.619,.071,.039,26)
    rod((0,-.304,1.443),(0,-.386,1.443),.243,23,12)
    rod((0,-.378,1.443),(0,-.414,1.443),.083,19,8)
    box(0,-.376,1.094,.956,.224,.173,24)
    for i in range(12):
        box((i-5.5)*.071,-.496,1.104,.052,.057,.091,21 if i%3 else 19)


items={
    booth:("Half moon booth","banquette",None,(-2.183,.294,0,0)),
    table:("Pancake breakfast","round table",(1.163,.793,1.163),(-2.183,.294,0,0)),
    stool:("Swivel seat","counter stool",(.614,.814,.614),[(1.046+i*.987,-.672,0,0) for i in range(3)]),
    sauces:("Sauce wheel","condiments",None,(-2.183,.146,.798,0)),
    pies:("Pie shelves","dessert display",(1.425,1.893,.807),(1.567,1.056,0,0)),
    music:("Song selector","jukebox",(1.17,1.692,.685),(3.319,1.067,0,0)),
}
proxies={"booth":[proxy(1.246*cos((i+.5)*pi/6),.494,-1.246*sin((i+.5)*pi/6),.696,.988,.678) for i in range(6)]}
route=[(0,2.001),(0,-1.968)]
