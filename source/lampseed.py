from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("231629 362039 572e50 74395a 442436 74402e a3672d d59842 f2bc58 ffe4a0 164b46 207665 40ac80 8ad294 8cbfc0 d6efe6".split())
category="structure"
theme=["fantasy","garden","light"]


title="Sun and Moon Lamp Stands"


def jewel(x,y,z,r,c):
    pot(x,y,z-r,[(0,.12*r),(.78*r,r),(1.26*r,.93*r),(2*r,.09*r)],c,6)


def ring(x,y,z,r,c):
    def p(i):
        a=tau*i/10
        return (x+r*cos(a),y,z+r*sin(a))
    for i in range(10):
        rod(p(i),p(i+1),.057,c,6)


def stand(h):
    pot(0,0,0,[(0,.522),(.158,.536),(.273,.231),(.446,.106),(h,.113)],17,8)
    for z in (.182,h-.118):
        pot(0,0,z,[(0,.22),(.11,.207)],23,8)


def sun():
    stand(1.239)
    jewel(0,0,1.566,.463,24)
    for i in range(12):
        a=tau*i/12
        rod((0,0,1.566),(.823*cos(a),0,1.566+.823*sin(a)),.082,23,5)


def twin():
    stand(1.669)
    for s in (-1,1):
        x=s*.558
        rod((0,0,1.594),(x,0,2.223),.081,22)
        ring(x,0,1.816,.413,23)
        rod((x,0,2.186),(x,0,1.813),.048,18)
        jewel(x,0,1.741,.286,30 if s<0 else 24)


def moon():
    stand(1.032)
    for i in range(8):
        def p(j):
            a=(j+1.25)*tau/11
            return (.736*cos(a),0,1.637+.722*sin(a))
        rod(p(i),p(i+1),.091+.038*min(i,7-i),30,7)
    rod((0,0,2.342),(0,0,1.709),.047,23)
    jewel(0,0,1.567,.293,31)


def flower():
    stand(1.123)
    for i in range(7):
        a=tau*i/7
        p=(.52*cos(a),.519*sin(a),1.529)
        rod((0,0,1.088),p,.111,27,5)
        jewel(*p,.229,24)
    jewel(0,0,1.378,.326,25)


def orbit():
    stand(1.193)
    ring(0,0,1.913,.783,22)
    ring(0,0,1.913,.533,23)
    for i in range(6):
        a=tau*i/6
        jewel(.653*cos(a),0,1.913+.653*sin(a),.192,30+i%2)


def spill():
    stand(2.541)
    for i in range(5):
        a=tau*i/5
        x,y=.676*cos(a),.674*sin(a)
        rod((0,0,2.472),(x,y,2.168),.073,22)
        rod((x,y,2.17),(x,y,1.216+.137*i),.047,23)
        jewel(x,y,1.183+i*.137,.192,24+i%2)


def dial():
    stand(.864)
    pot(0,0,.803,[(0,.314),(.269,.849),(.371,.861)],22,12)
    for i in range(10):
        a=tau*i/10
        jewel(.709*cos(a),.709*sin(a),1.225,.127,30)
    rod((0,0,1.107),(.343,0,2.122),.133,18,5)
    jewel(.339,0,2.132,.238,24)


def prism():
    stand(.733)
    pot(0,0,.699,[(0,.379),(.42,.463),(1.38,.417),(1.784,.073)],31,6)
    for i in range(6):
        a=tau*i/6
        rod((.33*cos(a),.33*sin(a),.759),(.43*cos(a),.43*sin(a),2.132),.066,23)
        rod((0,0,2.489),(.43*cos(a),.43*sin(a),2.132),.052,22)
    jewel(0,0,2.477,.142,27)


items={
    orbit:("Orbital moon beads","rings",(1.05,2.375,.879),(-4.5,1.8,0,0)),
    prism:("Moonstone prism","lantern",(.89,2.499,.891),(-1.5,1.8,0,0)),
    moon:("Crescent pendant","moon",(.992,2.17,.801),(1.5,1.8,0,0)),
    twin:("Twilight paired lamp","orbs",(1.462,2.061,.764),(4.5,1.8,0,0)),
    flower:("Sun bloom lamp","petals",(1.155,1.57,1.104),(-4.5,-1.8,0,0)),
    dial:("Celestial dial lamp","gnomon",(1.419,1.192,1.434),(-1.5,-1.8,0,0)),
    spill:("Sun shower lamp","drops",(1.331,2.205,1.242),(1.5,-1.8,0,0)),
    sun:("Solar ray lamp","star",(1.139,2.04,.789),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
