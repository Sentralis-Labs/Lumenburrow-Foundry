from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("222336 403745 744837 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 2f7253 60a056 90ba50 cbd964 e58781 f68737 9b899c".split())
theme=["cozy","vineyard","harvest"]

def bun(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.49*r),(.816*h,r),(1.677*h,.745*r),(2*h,.301*r)],c,n)


palette.extend("552451 913267 b9517b 693131".split())


def fruit(x,y,z):
    pot(x,y,z-.325,[(0,.036),(.166,.121),(.275,.142),(.343,.094)],32,7)
    for u,h in ((-.069,.175),(.061,.179),(0,.077)):
        pot(x+u,y-.091,z-h-.074,[(0,.039),(.075,.077),(.131,.048)],33 if u<=0 else 34,6)


def crown(x,y,z,r):
    bun(x,y,z,r,.184,25)
    bun(x-.104,y-.097,z+.074,r*.692,.165,26)
    bun(x+.12,y-.114,z+.094,r*.556,.117,27)


title="Cozy Hillside Grape Trellises"
category="structure"


def post(x,y,h):
    box(x,y,h/2,.143,.153,h,19)
    box(x,y,.135,.231,.233,.27,18)
    box(x,y,h-.099,.174,.185,.088,21)


def arbor():
    for x in (-1.01,1.01):
        for y in (-.534,.534):post(x,y,2.52)
        box(x,0,2.414,.152,1.47,.161,18)
        for z in (.61,1.12,1.63):box(x,0,z,.088,1.11,.086,20)
        crown(x,-.524,2.459,.36)
        fruit(x,-.717,2.396)
    for i in range(-2,3):box(0,i*.329,2.551,2.4,.135,.143,20)
    for x in (-.58,0,.58):crown(x,0,2.655,.385)


def cordon():
    for x in (-1.075,1.075):post(x,0,1.771)
    for z in (.59,1.08,1.523):box(0,0,z,2.325,.061,.063,18)
    bun(-.227,0,.082,.143,.082,18)
    rod((-.227,0,.043),(.123,0,1.555),.082,18,7)
    for x in (-.793,-.253,.273,.816):
        crown(x,0,1.536,.318)
        fruit(x,-.146,1.469)


def fan():
    post(0,0,.78)
    for k in range(-2,3):
        u=k*.464
        h=1.944-.127*k*k
        rod((0,0,.492),(u,0,h),.055,19,6)
        crown(u,0,h,.262)
        if k%2:fruit(u,-.141,h-.088)


def pergola():
    for x in (-1.024,1.024):
        post(x,0,1.926)
        box(x,0,1.797,.117,1.311,.121,18)
        for s in (-1,1):rod((x,0,1.06),(x,.565*s,1.787),.049,20,6)
    for s in (-1,1):
        box(0,s*.506,1.867,2.39,.118,.129,19)
        for x in (-.743,0,.743):crown(x,s*.506,1.987,.404)
        fruit(.423*s,s*.506,1.836)


def sapling():
    post(.105,0,1.224)
    bun(-.118,0,.045,.091,.045,18)
    rod((-.118,0,.031),(.101,0,.923),.048,18,7)
    for k in range(3):bun(.092-.184*k,0,.886+.124*k,.164,.115,25+k)
    box(.095,0,.783,.178,.179,.079,22)


def pruned():
    for x in (-1.067,1.067):post(x,0,1.289)
    box(0,0,1.043,2.34,.069,.086,20)
    for x in (-.492,.564):
        bun(x-.18,0,.063,.124,.063,18)
        rod((x-.18,0,.04),(x,-.062,.983),.078,18,6)
        for s in (-1,1):
            rod((x,-.062,.944),(x+.404*s,-.074,1.194),.048,18,6)
            rod((x+s*.221,-.069,1.075),(x+s*.257,-.06,1.32),.034,19,6)


items={
    arbor:("Walk through arbor","arbor",None,(-3,2.3,0,0)),
    cordon:("Double cordon","cordon",(2.32,1.76,.411),(0,2.3,0,0)),
    fan:("Fan trained vine","fan",(2.116,1.677,.348),(3,2.3,0,0)),
    pergola:("Overhead trellis","pergola",(2.32,2.075,1.281),(-3,-2.3,0,0)),
    sapling:("Staked vine","sapling",(.414,1.235,.251),(0,-2.3,0,0)),
    pruned:("Winter pruned row","pruned",(2.322,1.282,.212),(3,-2.3,0,0)),
}
proxies={"arbor":[proxy(s*1.01,1.123,0,.257,2.246,1.316) for s in (-1,1)]+[proxy(0,2.494,0,2.4,.496,1.366)]}
route=[(-5.312,0),(5.312,0)]
