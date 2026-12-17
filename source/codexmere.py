"""Codexmere. Modular library gallery with a right turn."""
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
category="structure"
theme=["medieval","fantasy"]
title="Codexmere   /   Library gallery"
palette.extend("342435 552e32 79423c a96045 d79950 efc577 f7e0a2 24525b 338580 8d354a 634871 475174".split())
sides=(-1,1)


def support(w,d):
    for s in sides:
        for t in sides:
            x=s*(w/2-.146)
            y=t*(d/2-.146)
            box(x,y,.683,.192,.192,1.366,17)
            box(x,y,.164,.253,.252,.328,18)
            box(x,y,1.301,.263,.263,.178,20)
        box(0,s*(d/2-.146),1.28,w,.163,.216,18)
    box(0,0,1.426,w,d,.148,18)


def gallery():
    support(3,1.8)
    for j in range(12):
        box(.25*j-1.375,-.895,1.429,.231,.018,.081,19)
    for s in sides:
        rod((s*1.327,-.756,.501),(s*.61,-.756,1.262),.101,17)
    box(0,-.882,1.265,2.991,.034,.067,20)


def turn():
    support(1.8,1.8)
    for s in sides:
        box(-.774,s*.769,1.922,.147,.147,.878,17)
        pot(-.774,s*.769,2.341,[(0,.117),(.131,.087),(.172,.014)],21,6)
    box(-.774,0,2.267,.106,1.624,.135,18)
    for j in range(5):
        box(-.774,(j-2)*.246,1.88,.076,.076,.771,20)


def stair():
    for j in range(10):
        h=(j+1)*.15
        y=(j-4.5)*.295
        box(0,y,(h-.082)/2,1.8,.295,h-.082,17)
        box(0,y,h-.056,1.8,.295,.052,19)
        for s in sides:
            box(.73*s,y,h-.015,.34,.295,.03,19)
        box(0,y,h-.015,1.12,.295,.030,25)
        for s in sides:
            box(.534*s,y-.148,h-.048,.036,.01,.045,21)
    for s in sides:
        for j in [0,3,6,9]:
            box(.817*s,(j-4.5)*.295,.591+j*.15,.092,.092,.918,17)
        rod((.817*s,-1.414,.996),(.817*s,1.414,2.434),.096,20)


def shelf():
    for s in sides:
        box(s*.981,0,.973,.101,.417,1.946,17)
    for j in range(5):
        z=.163+j*.428
        box(0,0,z,2.124,.462,.091,18)
        if j<4:
            for i in range(11):
                h=.249+(i*7+j*4)%8*.011
                x=.165*(i-5)
                box(x,0,z+.042+h/2,.149,.36,h,23+(i+j*2)%5)
                box(x,-.182,z+.137,.111,.012,.026,21)


def rail():
    for s in sides:
        box(s*1.398,0,.441,.128,.15,.882,17)
    for j in range(11):
        pot((j-5)*.244,0,.00,[(0,.066),(.371,.041),(.427,.086),(.522,.041),(.846,.069)],19,5)
    box(0,0,.881,3,.171,.134,20)


def lectern():
    pot(0,0,0,[(0,.411),(.116,.387),(.234,.148),(.848,.124),(.988,.311)],17,8)
    box(0,0,1.019,.877,.624,.112,18)
    for s in sides:
        box(s*.166,0,1.117,.331,.457,.086,22)
        for j in range(4):
            box(s*.156,.061*j-.112,.1+1.063,.196,.017,.009,18)
    box(.062,-.164,1.172,.046,.267,.019,25)


items={
    turn:("Corner landing","left balusters",None,(0,0,0,0)),
    gallery:("Gallery bay","straight platform",(3,1.5,1.8),(2.4,0,0,0)),
    stair:("Carpet stair","ten treads",None,(0,-2.375,0,0)),
    shelf:("Folio bay","library books",(2.086,1.932,.419),(2.225,.643,1.5,0)),
    rail:("Turned railing","gallery balusters",(3,.922,.145),(2.4,-.796,1.5,0)),
    lectern:("Open folio","reading stand",(.781,1.154,.561),(3.493,-2.581,0,-17)),
}
proxies={"turn":[proxy(0,.75,0,1.8,1.5,1.8),proxy(-.774,1.956,0,.151,.912,1.743)],
         "stair":[proxy(0,(j+1)*.075,(4.5-j)*.295,1.8,(j+1)*.15,.295) for j in range(10)]}
route_height=2.41
route=[(0,.087),(3.53,.087)]
