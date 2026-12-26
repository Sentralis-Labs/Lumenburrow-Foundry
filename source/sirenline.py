"""City Emergency Transport. Fictional fleet without service insignia."""
from source.mesh import box,pot,rod,loft,palette
from source.collision import box as proxy
from math import pi,sin,cos
palette.extend("20202a 2d3340 46505d 687480 96a1ad bbc9c9 e3e4e1 fff4dd 19475a 276380 6296a1 317063 87b74a d13729 f47728 ffc148".split())
theme=["classic","emergency","city"]
title="City Emergency Transport"
category="vehicle"


def base(w,l,r,c):
    front=-l/2
    box(0,0,r+.214,w-.183,l,.482,17)
    for y in (front+.849,-front-.887):
        for s in (-1,1):
            for a,b,k,t in [(-.277,.061,1,16),(.048,.086,.585,20)]:
                rod((s*(w/2+a),y,r),(s*(w/2+b),y,r),r*k/cos(pi/8),t,8)
    box(0,0,r+.549,w,l,.602,c)
    box(0,front-.036,r+.188,w+.031,.164,.167,18)
    box(0,front-.054,r+.485,.859,.137,.289,16)
    for i in range(3):
        box(0,front-.111,r+.409+i*.077,.79,.048,.022,20)
    for s in (-1,1):
        box(s*(w/2-.221),front-.063,r+.58,.337,.14,.174,23)
        box(s*(w/2-.221),-front+.038,r+.59,.292,.091,.186,29)
        box(s*w/2,0,r+.669,.038,l-.055,.138,30 if c==22 else 31)
    return r+.842


def glass(w,y,d,z,h,c):
    loft([[(-a,y+b,z+k),(a,y+b,z+k),(a,y+d,z+k),(-a,y+d,z+k)]
          for a,b,k in [(w/2,0,0),(w/2-.104,.426,h)]],24)
    box(0,y+(d+.369)/2,z+h,w-.065,d-.284,.137,25 if c==22 else c)
    for s in (-1,1):
        rod((s*(w/2-.021),y+.022,z),(s*(w/2-.116),y+.436,z+h),.078,c,6)
        box(s*(w/2-.068),y+d-.058,z+h/2,.146,.144,h,c)
        box(s*(w/2+.041),y+.43,z+.178,.226,.151,.184,18)


def beacon(y,z):
    box(0,y,z,1.286,.364,.124,17)
    for s in (-1,1):
        box(s*.433,y,z+.109,.421,.331,.162,29 if s==1 else 25)
    box(0,y,z+.093,.423,.331,.124,23)


def ambulance():
    z=base(2.173,5.841,.386,22)
    glass(2.112,-2.444,1.621,z,.869,22)
    box(0,1.033,1.839,2.328,3.767,1.584,22)
    for s in (-1,1):
        box(s*1.162,1.027,1.535,.058,3.745,.227,30)
        box(s*1.156,1.354,2.103,.064,1.023,.428,24)
        box(s*.493,2.929,1.767,.924,.081,1.544,21)
        box(s*.493,2.979,2.129,.688,.049,.43,24)
        box(s*.998,.104,2.531,.208,1.974,.121,25)
    box(0,1.033,2.637,2.349,3.781,.067,25)
    beacon(-1.526,2.176)


def response():
    z=base(1.817,4.413,.318,25)
    glass(1.786,-1.473,2.767,z,.671,22)
    for s in (-1,1):
        box(s*.842,.059,1.498,.131,.145,.682,17)
    beacon(-.236,1.923)
    box(0,1.912,1.201,1.81,.235,.097,19)


def command():
    z=base(2.074,5.293,.352,22)
    glass(2.061,-2.419,4.985,z,.962,22)
    for s in (-1,1):
        box(s*.946,1.171,1.688,.204,2.789,.974,22)
        for i in range(4):
            box(s*1.049,.269+i*.583,1.677,.064,.396,.269,25)
    beacon(-1.483,2.254)
    pot(0,1.228,2.191,[(0,.254),(.226,.189),(.453,.617)],20,10)
    rod((0,1.228,2.615),(0,1.228,2.983),.075,17,6)


def tender():
    z=base(2.286,6.312,.44,29)
    glass(2.286,-3.091,2.024,z,.961,29)
    box(0,1.014,1.831,2.23,4.167,1.353,29)
    for s in (-1,1):
        for i in range(3):
            box(s*1.127,-.365+1.377*i,1.837,.086,1.251,1.082,20)
            box(s*1.172,-.365+1.377*i,1.473,.035,.439,.093,17)
        box(s*.366,1.012,2.634,.093,4.124,.264,19)
    for i in range(11):
        box(0,-.856+i*.371,2.616,.716,.091,.111,21)
    beacon(-1.964,2.351)


def ranger():
    z=base(1.974,4.923,.419,27)
    glass(1.92,-1.738,1.86,z,.755,27)
    for s in (-1,1):
        box(s*.895,1.284,1.502,.156,2.319,.544,27)
        box(s*.793,1.765,1.79,.154,1.149,.421,31)
    box(0,2.387,1.472,1.754,.158,.443,27)
    box(0,.998,1.485,1.464,1.422,.469,18)
    beacon(-.497,2.108)


def shuttle():
    z=base(2.091,6.727,.364,22)
    glass(2.08,-3.217,6.51,z,1.177,22)
    for s in (-1,1):
        for i in range(5):
            box(s*.991,-1.606+i*1.151,1.784,.129,.136,1.204,22)
        box(s*1.019,0,1.298,.082,6.356,.201,25)
    box(0,1.715,2.549,1.397,1.228,.271,19)
    for i in range(5):
        box(0,1.273+i*.211,2.694,1.15,.123,.043,17)
    beacon(-2.136,2.476)


items={
    ambulance:("Box ambulance","rear doors",(2.316,2.59,5.892),(-4.612,4.627,0,0)),
    response:("First response car","sedan",(1.812,1.87,4.434),(0,4.627,0,0)),
    command:("Mobile command van","antenna",(2.077,2.233,5.301),(4.612,4.627,0,0)),
    tender:("Ladder tender","rescue ladder",(2.304,2.538,6.393),(-4.612,-4.627,0,0)),
    ranger:("Park rescue pickup","utility bed",(1.981,1.834,4.95),(0,-4.627,0,0)),
    shuttle:("Patient shuttle","transport bus",(2.102,2.391,6.769),(4.612,-4.627,0,0)),
}
route=[(-7.422,0),(7.43,0)]
