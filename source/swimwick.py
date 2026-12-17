"""Swimwick. Municipal pool changing court."""
from source.mesh import pot,box,rod,palette
from source.collision import box as proxy
from math import cos,sin,tau
category="structure"
theme=["urban","modern"]
title="Swimwick   /   Pool court"
palette.extend("203955 2b5270 4e8ca4 84cbd4 c2eddf f5edda e3ad5d f37649 d04034 326768 419d8e a2c582".split())
sides=(-1,1)


def shower():
    for s in sides:
        x=1.304*s
        box(x,0,1.262,.226,.341,2.524,17)
        box(x,0,.124,.368,.493,.248,16)
        box(x,-.183,1.39,.187,.061,.317,19)
        rod((x,-.176,1.418),(x,-.26,1.418),.071,23,10)
    box(0,0,2.51,2.957,.466,.192,26)
    box(0,0,2.627,3.012,.493,.066,21)
    for j in range(3):
        x=(j-1)*.774
        pot(x,0,2.287,[(0,.182),(.067,.146),(.144,.081)],18,10)


def booth():
    for s in sides:
        box(s*.733,0,1.161,.111,1.507,2.322,25)
        box(s*.733,-.754,1.151,.151,.154,2.302,16)
    box(0,.719,1.161,1.438,.118,2.322,26)
    box(0,-.75,2.278,1.657,.163,.131,18)
    for j in range(10):
        x=(j-4.5)*.132
        box(x,-.734+.033*(j%2),1.284,.135,.057,1.803,19+j%2)
        box(x,-.769+.033*(j%2),.548,.135,.019,.077,17)
        box(x,-.749,2.198,.055,.062,.124,21)
    box(0,.474,.459,1.398,.381,.119,22)


def towels():
    for s in sides:
        pot(s*.718,0,0,[(0,.234),(.083,.226),(.133,.061),(1.611,.047)],17,8)
    rod((-.764,0,1.517),(.764,0,1.517),.063,18,8)
    for j in range(3):
        x=(j-1)*.441
        z=.442+j*.127
        box(x,0,1.556,.4,.179,.091,21+j)
        for s in sides:
            box(x,.083*s,(z+1.552)/2,.4,.041,1.552-z,21+j)
            for t in range(2):
                box(x,.108*s,z+.071+t*.073,.4,.018,.038,16)


def bath():
    box(0,0,.069,1.572,1.129,.138,18)
    box(0,0,.151,1.381,.926,.068,19)
    for s in sides:
        box(.733*s,0,.184,.107,1.121,.092,21)
        box(0,.521*s,.184,1.37,.087,.092,21)
        for j in range(5):
            box(.311*s,(j-2)*.158,.183,.433,.041,.026,20)


def steps():
    for j in range(4):
        h=.156*(j+1)
        box(0,(j-1.5)*.321,h/2,1.511,.321,h,18)
        box(0,(j-1.5)*.321-.117,h-.009,1.53,.058,.027,21)
    for s in sides:
        x=s*.669
        rod((x,-.496,.144),(x,-.496,.924),.042,17,8)
        rod((x,-.496,.924),(x,.491,1.427),.042,17,8)
        rod((x,.491,1.427),(x,.491,.607),.042,17,8)


def ring():
    box(0,0,.081,.853,.773,.162,17)
    box(0,0,.87,.164,.149,1.696,16)
    box(0,0,1.78,.791,.193,.239,23)
    box(0,-.104,1.78,.596,.047,.082,21)
    def p(j):
        return (.439*cos(tau*j/16),-.19,1.076+.439*sin(tau*j/16))
    for j in range(16):
        rod(p(j),p(j+1),.133,21 if j%4==1 else 24,8)


items={
    shower:("Shower arch","rinse jets",None,(0,.037,0,0)),
    bath:("Foot bath","tiled basin",(1.567,.212,1.111),(-1.918,-1.742,0,4)),
    booth:("Changing cubicle","curtained booth",(1.573,2.318,1.531),(-2.548,1.876,0,0)),
    towels:("Towel stand","linen bar",(1.516,1.597,.247),(2.605,1.593,0,-13)),
    steps:("Pool steps","swim ladder",None,(2.568,-1.513,0,0)),
    ring:("Rescue ring","safety post",(.811,1.886,.481),(3.725,.013,0,12)),
}
proxies={"shower":[proxy(s*1.304,1.196,0,.267,2.392,.414) for s in sides]+[proxy(0,2.464,0,2.966,.377,.47)],
         "steps":[proxy(0,.078*(j+1),.321*(1.5-j),1.506,.156*(j+1),.321) for j in range(4)]}
route=[(0,2.874),(0,-2.888)]
