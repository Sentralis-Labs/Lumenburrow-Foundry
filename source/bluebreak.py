"""Bluebreak. Divided park court in sea blue, white and sage."""
title="Bluebreak   /   Park tennis"
from source.mesh import box,rod,pot,palette
from source.collision import box as proxy
palette.extend("192e42 244959 35686b 3c8076 569682 286487 397fa3 5199b0 eaf1dd b0cebe cee740 e97b41".split())
category="structure"
theme=["modern","urban"]
deck=.104


def stripe(x,y,w,d):
    box(x,y,.102,w,d,.004,24)


def service():
    box(0,0,.05,11,6.4,.1,21)
    stripe(0,-.025,.05,6.35)
    stripe(0,3.175,8.18,.05)
    for s in [-1,1]:
        stripe(s*4.115,0,.05,6.4)
        stripe(s*5.46,0,.05,6.4)


def back():
    box(0,0,.05,11,5.485,.1,21)
    for s in [-1,1]:
        stripe(s*4.115,-.05,.05,5.385)
        stripe(s*5.46,-.05,.05,5.385)
    stripe(0,2.6925,10.97,.1)
    stripe(0,2.5925,.05,.1)


def net():
    for s in [-1,1]:
        pot(6.4*s,0,0,[(0,.127),(.17,.127),(.19,.065),(1.199,.065)],16,8)
        pot(6.4*s,0,1.196,[(0,.071),(.049,.054)],24,8)
        rod((0,0,1.001),(s*6.4,0,1.153),.038,24)
    for i in range(7):
        for s in [-1,1]:
            z=.184+i*.118
            rod((0,0,z),(s*6.4,0,z+.021*i),.012,16)
    for i in range(-32,33):
        x=.196*i
        box(x,0,.576+abs(x)*.012,.013,.017,.829+abs(x)*.024,16)
    box(0,0,.51,.065,.061,1.02,24)


def apron():
    box(0,0,.05,3.5,5.9425,.1,19)
    for i in range(8):
        x=1.417
        y=(i-3.5)*.741
        box(x,y,.101,.223,.708,.006,17)
        for j in range(5):
            box(x,y+(j-2)*.117,.105,.174,.039,.004,16)


def runout():
    box(0,0,.05,18,6.115,.1,19)
    for i in range(3):
        box((i-1)*5.994,2.851,.101,5.975,.057,.004,20)
    for s in [-1,1]:
        for j in range(3):
            box(s*(6.07+j*.71),-.179,.101,.381,.126,.005,25)


def screen():
    for x in [-1.444,1.444]:
        box(x,0,1.61,.112,.108,3.22,16)
    for j in range(3):
        box(0,0,.213+1.432*j,2.888,.079,.082,17)
    box(0,0,1.067,2.812,.035,1.822,18)
    for i in range(20):
        box((i-9.5)*.142,0,2.511,.021,.023,1.119,16)
    for j in range(7):
        box(0,0,2.113+.145*j,2.876,.033,.019,16)
    box(0,0,1.954,2.859,.042,.074,20)


items={
    service:("Service boxes","forecourt line",None,[(0,3.2,0,0),(0,-3.2,0,180)]),
    back:("Baseline court","rear line",None,[(0,9.1425,0,0),(0,-9.1425,0,180)]),
    apron:("Drain strip","sideline run",None,[(s*7.25,(i-1.5)*5.9425,0,90-90*s) for s in [-1,1] for i in range(4)]),
    runout:("Runback mat","safety zone",None,[(0,14.9425,0,0),(0,-14.9425,0,180)]),
    net:("Tensioned net","center strap",None,(0,0,deck,0)),
    screen:("Ball stop","wind fence",None,[(i*3-7.5,17.86,deck,0) for i in range(6)]),
}
proxies={m.__name__:[proxy(0,.052,0,w,deck,d)] for m,w,d in [(service,11,6.4),(back,11,5.485),(apron,3.5,5.9425),(runout,18,6.115)]}
proxies.update(net=[proxy(0,.555,0,12.93,1.11,.114)],screen=[proxy(0,1.61,0,2.998,3.22,.107)])
route_height=deck+.911
route=[(-7.42,-.843),(7.42,-14.28)]
