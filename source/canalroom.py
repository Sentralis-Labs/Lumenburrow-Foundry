"""Cozy Canal Row House Fronts. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("33202a 583730 774537 96583d c1844a e6ac64 f5e2b9 fff4dc 1e4945 517961 799671 90ba70 e28878 db705a 9b5451 86aaa1".split())
theme = ["cozy","canal","housing"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Cozy Canal Row House Fronts"


def soft(x,y,z,w,d,h,c):
    r=min(w*.22,d*.22,.106)
    a,b=w/2-r,d/2-r
    loft([[(x+i*a+r*cos(tau*j/12), y+k*b+r*sin(tau*j/12),v)
           for i,k,j0 in ((1,1,0),(-1,1,3),(-1,-1,6),(1,-1,9)) for j in range(j0,j0+4)]
          for v in (z,z+h)],c)


def roundel(x,y,z,r):
    rod((x,y,z),(x,y-.091,z),r,18,12)
    rod((x,y-.083,z),(x,y-.107,z),r*.802,31,12)
    box(x,y-.113,z,r*1.742,.042,.054,22)
    box(x,y-.118,z,.054,.046,r*1.742,22)

def walk():
    box(0,0,.038,3,3,.076,18)
    for i in range(11):
        box(0,(i-5)*.272,.117,3,.269,.086,19+i%3)


def plaster():
    box(0,0,1.5,3,.244,3,22)
    for s in sides:
        soft(1.37*s,-.106,0,.219,.227,2.99,18)
    soft(0,-.097,0,2.986,.188,.303,25)


def bay():
    plaster()
    soft(0,-.204,.613,1.853,.4,1.721,26)
    soft(0,-.199,.578,2,.424,.121,18)
    for x in (-.533,0,.533):
        soft(x,-.387,.846,.438,.099,1.211,31)
        box(x,-.451,1.389,.45,.036,.041,23)
    soft(0,-.221,2.289,2.033,.417,.176,28)


def door():
    for s in sides:
        box(s*1.144,0,1.5,.712,.244,3,22)
        soft(s*.867,-.148,0,.151,.149,2.372,18)
        soft(s*1.167,-.202,.166,.354,.174,2.051,25)
    box(0,0,2.681,1.676,.241,.638,22)
    soft(0,-.152,2.26,2.324,.229,.173,18)
    roundel(0,-.114,2.694,.272)


def shutters():
    plaster()
    roundel(0,-.113,1.491,.76)
    for s in sides:
        soft(.968*s,-.171,.827,.371,.157,1.354,28)
        for i in range(8):
            box(.968*s,-.249,.944+i*.153,.311,.044,.082,29)
    soft(0,-.18,.642,2.231,.214,.138,19)


def flowers():
    soft(0,0,0,1.283,.474,.393,19)
    for i in range(5):
        x=(i-2)*.233
        pot(x,0,.368,[(0,.061),(.191,.141),(.276,.057)],26,7)
        pot(x,0,.572,[(0,.091),(.121,.124),(.177,.034)],28 if i%2 else 23,6)


def mat():
    soft(0,0,0,1.511,.577,.045,18)
    for i in range(11):
        soft((i-5)*.126,0,.036,.11,.511,.029,20 if i%2 else 21)


def rail():
    for s in sides:
        pot(s*.89,0,0,[(0,.131),(.631,.111),(.768,.151),(.866,.069)],18,8)
    rod((-.918,0,.587),(.918,0,.587),.081,20,8)
    for i in range(8):
        rod((-.611+i*.023,0,.587),(-.588+i*.023,0,.587),.107,22,8)


def coping():
    box(0,0,.056,3,.409,.112,18)
    for i in range(8):
        rod(((i-3.5)*.371,.166,.171),((i-3.5)*.371,-.383,.091),.196,28 if i%2 else 29,10)

items = {
    walk: ("Alder waterside floor","boardwalk",(3,.16,3),[(x,0,0,0) for x in (-3,0,3)]),
    bay: ("Curved projecting bay","window",(3,3,.571),(-3,1.21,0.16,0)),
    door: ("Open landing door","entry",None,(0,1.21,0.16,0)),
    shutters: ("Round shutter window","front",(3,3,.411),(3,1.21,0.16,0)),
    flowers: ("Rounded window box","flowers",(1.283,.749,.474),(-3,-1.133,0.16,0)),
    mat: ("Reeded boot wipe","doormat",(1.511,.065,.577),(0,-1.133,0.16,0)),
    rail: ("Wrapped mooring rail","dock tie",(1.938,.835,.29),(3,-1.133,0.16,0)),
    coping: ("Waved clay cornice","awning",(3,.339,.511),[(x,1.21,3.16,0) for x in (-3,0,3)]),
}
route = [(-4.128,0),(4.128,0)]
route_height = 1.070
proxies = {"door":[proxy(s*1.144,1.5,0,.712,3,.36) for s in sides]+[proxy(0,2.63,0,1.582,.738,.36)]}