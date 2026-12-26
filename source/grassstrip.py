"""Rural Airfield Modules. Flush runway markings, six metre square grid."""
from source.mesh import pot,rod,box,loft,palette
from source.collision import box as proxy
from math import pi,cos,sin
palette.extend("252331 454353 677480 9ba8ad d1ccc1 fcebc9 993735 df543c e88a36 ffc651 1b454c 387784 78bacc 516444 93a94d 895238".split())
theme=["classic","rural","aviation"]

title="Rural Airfield Modules"
category="structure"


def hangar():
    box(0,3.721,1.91,12,.232,3.82,18)
    for s in (-1,1):
        box(s*5.87,0,1.893,.26,7.43,3.786,19)
        for j in range(7):
            box(5.721*s,1.183*j-3.548,1.891,.181,.144,3.782,17)
            box(6.01*s,1.183*j-3.548,1.89,.073,.137,3.78,18)
        box(5.817*s,-3.745,1.901,.361,.22,3.802,22)
    box(0,0,3.799,12.452,7.993,.299,22)
    box(0,-3.879,3.846,11.776,.277,.332,23)
    for j in range(13):
        box((j-6)*.972,0,3.948,.097,7.936,.104,23)
    for j in range(6):
        box((j-2.5)*1.796,3.61,2.623,1.611,.045,.859,27)
        box((j-2.5)*1.796,3.576,2.623,.081,.037,.859,20)


def panel():
    box(0,0,.036,6,6,.072,17)


def patch(x,y,w,d,c):
    box(x,y,.086,w,d,.028,c)


def line():
    panel()
    for s in (-1,1):
        patch(s*1.584,0,2.832,6,18)
        patch(0,s*2.485,.336,1.03,18)
    patch(0,0,.336,3.94,21)


def threshold():
    panel()
    for s in (-1,1):
        patch(0,2.684*s,6,.632,18)
    for j in range(12):
        patch(-2.75+j*.5,0,.5,4.736,21 if j%2 else 18)


def turn():
    panel()
    for j in range(12):
        def cuts(k):
            u=k/12
            x=2.11*u*u*(3-2*u)
            return (-3,x-.125,x+.125,3)
        for i,c in enumerate((18,25,18)):
            y=-3+j*.5
            a,b=cuts(j),cuts(j+1)
            loft([[(a[i],y,z),(a[i+1],y,z),(b[i+1],y+.5,z),(b[i],y+.5,z)] for z in (.072,.1)],c)


def sock():
    pot(0,0,0,[(0,.411),(.25,.411),(.384,.187)],18,10)
    rod((0,0,.312),(0,0,3.864),.064,20,8)
    rod((0,0,3.74),(.224,0,3.518),.045,17,6)
    for i in range(6):
        rings=[]
        for j in (i,i+1):
            r=.346-j*.033
            rings.append([(.197+j*.341,r*cos(t*pi/6),3.531-.021*j*j+r*sin(t*pi/6)) for t in range(12)])
        loft(rings,23 if i%2==0 else 21)


def beacon():
    box(0,0,.126,1.561,1.561,.252,17)
    for x in (-.62,.62):
        for y in (-.62,.62):
            rod((x,y,.221),(x*.512,y*.512,3.769),.087,22,6)
        for i in range(3):
            a=(.62-i*.094)*(-1)**i
            rod((x*(1-.153*i),a,.247+1.148*i),(x*(.847-.153*i),-a*.83,1.395+1.148*i),.054,20,6)
    for j in range(3):
        box(0,0,1.395+j*1.148,1.321-j*.096,1.321-j*.096,.149,20)
    pot(0,0,3.761,[(0,.456),(.203,.456)],16,10)
    rod((-.643,0,4.183),(.641,0,4.183),.358,18,10)
    rod((-.713,0,4.183),(-.637,0,4.183),.281,25,10)
    rod((.631,0,4.183),(.715,0,4.183),.281,30,10)


items={
    hangar:("Open field hangar","shelter bay",None,(-4.28,5.091,0,0)),
    sock:("Wind indicator","striped sock",(.413,3.643,.408),(3.819,4.93,0,0)),
    beacon:("Airstrip beacon","tower signal",(1.235,4.14,1.24),(8.13,4.77,0,0)),
    threshold:("Runway threshold","landing stripes",(6,.1,6),(-6,-4.334,0,0)),
    line:("Runway centerline","white dash",(6,.1,6),(0,-4.334,0,0)),
    turn:("Taxiway bend","yellow turn",(6,.1,6),(6,-4.334,0,0)),
}
proxies={"hangar":[proxy(5.816*s,1.91,0,.39,3.82,7.65) for s in (-1,1)]+[proxy(0,1.91,-3.721,12,3.82,.232),proxy(0,3.799,0,12.452,.299,7.993)]}
route=[(-11.97,0),(11.98,0)]
