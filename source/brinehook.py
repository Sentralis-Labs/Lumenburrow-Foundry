"""Brinehook. A fishing berth and catch counter in tarred cedar."""
from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy
from math import tau, sin, cos

palette.extend("2c525b 448383 92b8b6 cba66e c85039 f2dcc2 573f37".split())
title = "Brinehook   /   Fishing wharf"
category = "structure"
sides = (-1,1)


def pier():
    for i in sides:
        for j in sides:
            pot(.855*i,.83*j,0,[(0,.107),(1.24,.107)],22,8)
            for z in (1.034,1.113):
                pot(.855*i,.83*j,z,[(0,.116),(.046,.116)],19,8)
            pot(.855*i,.83*j,1.24,[(0,.093),(.011,.093)],3,8)
        box(i*.65,0,.737,.165,2,.166,1)
        rod((i*.86,-.803,.22),(i*.65,-.22,.72),.085,22)
    for j in range(10):
        box(0,-.9+.2*j,.858,2,.193,.084,2 if j%3 else 3)
    box(0,0,.814,1.61,2,.014,1)


def coil():
    for j in range(32):
        a,b=tau*j/10,tau*(j+1)/10
        def p(t):
            r=.12+.0127*t
            return r*cos(t),r*sin(t),.042
        rod(p(a),p(b),.04,19,5)
    pot(0,0,0,[(0,.069),(.058,.075)],1,8)
    rod((.072,0,.043),(.137,0,.043),.035,20)
    rod((.12,.357,.045),(.51,.29,.047),.04,19,5)


def nets():
    for i in sides:
        box(i*.753,0,.884,.091,.115,1.768,1)
        box(i*.753,0,.049,.127,.487,.098,2)
    box(0,0,1.693,1.768,.126,.104,3)
    for i in range(10):
        x=(i-4.5)*.153
        low=.235+.65*x*x
        rod((x,-.074,1.69),(x,-.131,low),.016,16)
        pot(x,-.13,low-.039,[(0,.032),(.078,.032)],6,5)
        if i%2==0:
            pot(x,-.082,1.481,[(0,.056),(.114,.056)],20,6)
    for j in range(8):
        h=.451+j*.15
        for i in sides:
            rod((i*.706,-.132+.007*j,h+.11),(0,-.135+.007*j,h-.049),.017,17)


def catch():
    for i in sides:
        for j in sides:
            box(i*.551,j*.276,.381,.09,.09,.762,1)
    box(0,0,.769,1.31,.738,.097,2)
    box(0,0,.846,1.166,.613,.06,18)
    for i in sides:
        box(i*.615,0,.871,.067,.713,.15,3)
        box(0,i*.326,.871,1.162,.064,.15,3)
    for j in range(5):
        x=(j-2)*.217
        rod((x,-.212,.944),(x,.097,.944),.089,17 if j%2 else 21,6)
        rod((x,.088,.944),(x,.19,.944),.028,6)
        for i in sides:
            rod((x,.177,.94),(x+.074*i,.242,.94),.036,18)
            pot(x+i*.045,-.164,1.006,[(0,.02),(.019,.02)],5,5)


line = ((-.516,.331,.567),(-.945,.17,.937))


def boat():
    rim=[(-.38,-1.21),(.38,-1.21),(.563,-.432),(.526,.526),(.297,1.03),(0,1.349),(-.297,1.03),(-.526,.526),(-.563,-.432)]
    loft([[(x*f,y*f,z) for x,y in rim] for z,f in [(0,.68),(.136,.781)]],16)
    for j,(x,y) in enumerate(rim):
        u,v=rim[j-1]
        loft([[(a*w,b*w,z) for a,b,w in [(u,v,f),(x,y,f),(x,y,f-.091),(u,v,f-.091)]]
              for f,z in [(.775,.122),(1,.574)]],17)
        rod((u,v,.566),(x,y,.566),.043,21,6)
    for y,w in [(-.781,.903),(.07,1.039),(.756,.713)]:
        box(0,y,.445,w,.227,.078,3)
    for i in sides:
        rod((i*.41,-.884,.662),(i*.42,.76,.528),.036,1,6)
        box(i*.41,-.887,.649,.139,.422,.054,2)
    rod(*line,.029,19,6)


def trap():
    box(0,0,.048,1.012,.696,.096,22)
    for j in range(9):
        a=j*tau/16
        y,z=.335*cos(a),.116+.331*sin(a)
        rod((-.489,y,z),(.489,y,z),.039,3,5)
    for x in (-.471,0,.47):
        for j in range(8):
            a,b=j*tau/16,(j+1)*tau/16
            rod((x,.36*cos(a),.099+.364*sin(a)),(x,.36*cos(b),.099+.364*sin(b)),.024,16)
    for i in sides:
        for j in (-2,-1,0,1,2):
            y=j*.107
            box(i*.47,y,.211,.034,.047,.337-.039*abs(j),1)
    pot(0,0,.425,[(0,.109),(.141,.084)],20,8)


items = {
    pier: ("Pier section","timber landing",None,[(0,-1,0,0),(0,1,0,0),(-2,1,0,0),(-2,-1,0,0)]),
    nets: ("Net drying rack","float line", (1.52,1.68,.23),(-2,1.475,.9,0)),
    coil: ("Rope coil","mooring line",None,(-1.94,.467,.9,0)),
    catch: ("Catch counter","market fish ice",(1.26,.917,.691),(-2,-.954,.9,0)),
    trap: ("Lobster pot","creel basket",(1,.42,.708),(-.148,1.469,.9,0)),
    boat: ("Moored dinghy","rowboat oars",None,(1.8,0,.178,0)),
}
proxies={
    "pier":[proxy(0,.861,0,2,.078,2)]+[proxy(.855*i,.625,.83*j,.19,1.25,.19) for i in sides for j in sides],
    "boat":[proxy(.131,.289,-.068,1.057,.578,2.414)],
}
route_height=1.815
route=[(0,1.95),(0,-.511)]
