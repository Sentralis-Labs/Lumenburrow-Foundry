"""Lockwater. Canal walks, lock and overshot wheel."""
from source.mesh import box, pot, loft, rod
from source.collision import box as proxy
from math import cos,sin,tau

category = "structure"
title = "Lockwater   /   Towpath crossing"
sides = (-1,1)


def quay():
    for j in range(4):
        for k in range(3):
            box((k-1)*.666,0,.12+j*.24,.665,.98,.24,6 if (j+k)%3 else 7)
    for i in sides:
        box(i*.5,0,1,.997,1,.08,7)
    box(0,-.51,.66,2,.08,.12,1)


def steps():
    for i in range(6):
        h = (i+1)*1.04/6
        box(0,(i-2.5)*.31,(h-.05)/2,1.34,.31,h-.05,6)
        box(0,(i-2.5)*.31,h-.029,1.4,.329,.058,7)
    for i in sides:
        for j in sides:
            h = .93 if j==-1 else 1.80
            box(i*.64,j*.78,h/2,.09,.09,h,1)
        rod((i*.64,-.81,.92),(i*.64,.81,1.82),.07,2)


def bridge():
    for i in sides:
        for j in sides:
            box(i*1.82,j*.68,1,.16,.16,2,1)
            box(i*1.82,j*.68,1.90,.19,.19,.08,6)
            pot(i*1.82,j*.68,2,[(0,.11),(.12,.027)],3,5)
            rod((i*1.82,j*.68,.22),(i*1.22,j*.68,.91),.092,1)
        box(0,i*.68,.91,4,.14,.18,1)
        box(0,i*.68,1.84,3.72,.11,.13,2)
        box(0,i*.68,1.40,3.72,.07,.075,2)
        for x in (-.61,.61):
            box(x,i*.68,1.43,.087,.087,.89,1)
    for x in range(16):
        box((x-7.5)*.25,0,.999,.247,1.47,.082,2+x%2)


def gate():
    for i in sides:
        box(i*1.37,0,1.16,.26,.39,2.32,1)
        box(i*1.37,0,2.27,.31,.43,.15,6)
        for j in range(6):
            box(i*(.107+.205*j),0,.80,.202,.17,1.60,2 if j%2 else 1)
        for j in (.19,1.37):
            box(i*.67,-.105,j,1.23,.11,.125,5)
        rod((i*1.18,-.13,.25),(i*.12,-.13,1.36),.078,3)
        box(i*1.29,0,1.72,2.45,.22,.24,1)
        box(i*2.4,0,1.72,.26,.25,.285,8)


def bitt():
    box(0,0,.07,.61,.57,.14,6)
    pot(0,0,.14,[(0,.178),(.41,.15),(.47,.25),(.57,.25)],5,10)
    for j in range(3):
        pot(0,0,.19+j*.076,[(0,.21),(.071,.21)],3,10)
    rod((-.23,0,.46),(.23,0,.46),.042,7,6)


def wheel():
    for i in sides:
        box(0,i*.55,.69,.22,.21,1.38,1)
        box(0,i*.55,.14,.43,.39,.28,6)
        for j in range(12):
            a,b = tau*j/12,tau*(j+1)/12
            loft([[(r*cos(t),y,1.23+r*sin(t)) for r,t in [( .88,a),(1.04,a),(1.04,b),(.88,b)]]
                  for y in (i*.30+.05,i*.30-.05)],1)
            if j%2==0:
                rod((0,i*.3,1.23),(.96*cos(a),i*.3,1.23+.96*sin(a)),.067,2)
            if i==1:
                loft([[(r*cos(t),y,1.23+r*sin(t)) for r,t in
                       [(.98,a),(1.18,a),(1.18,a+.054),(.98,a+.054)]] for y in (.37,-.37)],3)
    rod((0,-.77,1.23),(0,.77,1.23),.156,6,10)


items = {
    quay: ("Towpath coping","quay wall canal",(2,1.04,1),[(-2.5,1.68,0,0),(-.5,1.68,0,0)]),
    steps: ("Canal stair","stairs access",None,(-2.67,.25,0,0)),
    bridge: ("Lock footbridge","deck bridge",None,(.36,-1.88,0,0)),
    gate: ("Paired lock gate","canal gate",(3,1.83,.4),(.12,3.07,0,0)),
    bitt: ("Mooring bitt","dock rope",(.51,.71,.51),(-1.57,1.65,1.04,0)),
    wheel: ("Overshot wheel","water mill",(2.32,2.31,.86),(2.60,1.07,0,0)),
}
proxies = {
    "bridge":[proxy(0,.96,0,4,.16,1.46)]+[proxy(0,1.50,i*.68,3.78,.93,.14) for i in sides],
    "steps":[proxy(0,(i+1)*1.04/12,(2.5-i)*.31,1.36,(i+1)*1.04/6,.31) for i in range(6)]
}
route_height = 1.95
route = [(-1.58,1.88),(2.31,1.88)]
