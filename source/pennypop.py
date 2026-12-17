"""Pennypop. Painted fair games, tiny theater and gate."""
from math import sin, cos, tau
from source.mesh import box, rod, loft, pot, palette
from source.collision import box as proxy

palette.extend("852e43 c94151 f45e53 f9be51 ffe8b5 245974 347c95 5c384a".split())
title="Pennypop   /   Midsummer games"
category="structure"
sides=(-1,1)


def circle(x,y,z,r,c,d=.05):
    rod((x,y,z),(x,y-d,z),r,c,12)


def pennant(x,y,z,w,c):
    loft([[(x+a,y+t,z+b) for a,b in [(-w,0),(0,-1.5*w),(w,0)]]
          for t in (.018,-.018)],c)


def counter(w,h):
    box(0,0,h/2,w,.626,h,21)
    for i in sides:
        box(i*(w/2-.059),-.322,h/2,.112,.079,h,22)
    box(0,0,.057,w+.049,.661,.114,23)
    box(0,0,h,w+.112,.731,.092,3)
    for j in range(7):
        pennant((j-3)*w/7,-.346,h-.053,w/14,20 if j%2 else 17)


def rings():
    counter(1.481,.705)
    for j in range(5):
        x=(j-2)*.263
        y=.128 if j%2 else -.128
        pot(x,y,.751,[(0,.092),(.149,.081),(.193,.041),(.291,.037)],12 if j%2 else 17,8)
        pot(x,y,1.042,[(0,.049),(.038,.049)],19,8)
        if j%2==0:
            for k in range(12):
                a=tau*k/12
                b=tau*(k+1)/12
                rod((x+.121*cos(a),y+.121*sin(a),.778),(x+.121*cos(b),y+.121*sin(b),.778),.025,20)
    circle(0,-.316,.312,.161,19)
    circle(0,-.363,.312,.105,16)


def gallery():
    counter(2.21,.756)
    box(0,.269,1.299,2.201,.12,1.162,23)
    for i in sides:
        box(i*1.019,.119,1.318,.122,.346,1.104,17)
    for j in range(5):
        x=(j-2)*.37
        z=1.101+.381*(j%2)
        box(x,.071,(z+.768)/2,.063,.051,z-.766,3)
        for k,c in enumerate((20,17,20,17)):
            circle(x,.027-.024*k,z,.174-.041*k,c,.026)
    box(0,.056,1.841,2.372,.572,.13,21)
    for j in range(9):
        box((j-4)*.25,-.19,1.779,.25,.141,.159,19 if j%2 else 17)


def stage():
    counter(1.831,.983)
    box(0,.247,1.524,1.829,.083,1.108,21)
    for i in sides:
        for j in range(3):
            x=i*(.836-.113*j)
            pot(x,-.195,.982,[(0,.093),(.277,.062),(.992,.119)],17 if j%2 else 16,8)
        x=i*.307
        box(x,-.024,1.159,.262,.132,.325,19 if i==1 else 18)
        circle(x,.065,1.398,.142,20,.191)
        box(x,-.036,1.552,.316,.237,.071,23)
        for k in sides:
            box(x+k*.057,-.137,1.42,.026,.028,.042,5)
            rod((x+k*.101,0,1.243),(x+k*.244,0,1.331),.049,3)
    box(0,0,1.994,1.955,.651,.181,16)
    for j in range(9):
        pennant((j-4)*.204,-.339,1.941,.1,19 if j%2 else 18)
    circle(0,-.349,2.086,.193,19)
    circle(0,-.394,2.086,.129,17)


def tickets():
    for i in sides:
        for j in sides:
            box(i*.466,j*.259,.429,.091,.097,.858,1)
        box(i*.302,0,.978,.037,.132,.223,23)
    box(0,0,.844,1.167,.689,.102,2)
    rod((-.359,0,1.077),(.359,0,1.077),.038,5)
    for j in range(3):
        x=(j-1)*.181
        rod((x-.073,0,1.077),(x+.073,0,1.077),.169,17+j,12)
        box(x,-.212,.973,.138,.025,.326,17+j)
        for k in range(3):
            box(x,-.23,.879+k*.091,.117,.014,.013,20)
    box(.456,.023,.979,.215,.272,.166,23)
    box(.456,.023,1.073,.229,.28,.033,19)
    box(.456,.023,1.093,.129,.027,.012,5)


def streamers():
    for i in sides:
        box(i*1.166,0,1.419,.133,.144,2.838,21)
        box(i*1.166,0,.189,.34,.456,.378,23)
        for j in range(6):
            box(i*1.166,0,.458+j*.377,.144,.157,.11,19)
        pot(i*1.166,0,2.817,[(0,.105),(.116,.148),(.291,.023)],17,8)
        rod((0,0,2.514),(i*1.166,0,2.772),.033,1)
        for j in range(4):
            x=i*(.149+j*.283)
            pennant(x,0,2.517+.222*abs(x),.141,[17,19,22,18][j])
    box(0,0,2.755,2.391,.083,.085,21)


def wheel():
    box(0,0,.081,1.094,.659,.162,23)
    box(0,.117,1.058,.119,.15,2.073,21)
    for i in sides:
        rod((.438*i,.117,.128),(0,.117,.579),.081,21)
    circle(0,.067,1.235,.767,23,.129)
    for j in range(12):
        a,b=tau*j/12,tau*(j+1)/12
        loft([[(0,y,1.235),(.713*cos(a),y,1.235+.713*sin(a)),(.713*cos(b),y,1.235+.713*sin(b))]
              for y in (-.059,-.092)],[17,19,22,20][j%4])
        circle(.65*cos(a),-.083,1.235+.65*sin(a),.028,23,.062)
    circle(0,-.089,1.235,.18,23)
    circle(0,-.13,1.235,.126,19)
    box(0,0,2.069,.156,.388,.083,23)
    pennant(0,-.184,2.086,.137,17)


items={
    streamers:("Pennant arch","flag gate",None,(0,-1.498,0,0)),
    gallery:("Target gallery","bullseye game",(2.239,1.866,.709),(-2.271,1.479,0,17)),
    stage:("Puppet stage","theater show",(1.863,2.024,.679),(1.798,1.553,0,-13)),
    tickets:("Ticket rolls","cash counter",(1.159,1.036,.675),(-2.331,-1.348,0,29)),
    wheel:("Prize wheel","spinner",None,(3.16,-.236,0,-21)),
    rings:("Ring toss","bottles game",(1.541,.989,.733),(-2.644,.076,0,31)),
}
proxies={"streamers":[proxy(i*1.166,1.391,0,.189,2.782,.192) for i in sides]+
                    [proxy(0,2.591,0,2.239,.53,.143)],
         "wheel":[proxy(0,.182,0,1.093,.364,.65),proxy(0,1.219,0,1.49,1.575,.319)]}
route=[(0,2.521),(0,-2.225)]
