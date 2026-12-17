"""Underspill. Flooded vault controls."""
from source.mesh import pot,rod,box,loft,palette
from source.collision import box as proxy
from math import sin,cos,tau
palette.extend("252036 393047 52455d 665872 897386 91604b b9824b e2ae55 255561 397779 5ab4a1 bbcd87".split())
category="structure"
theme=["dungeon","fantasy"]
title="Underspill   /   Flood controls"
sides=(-1,1)


def sluice():
    for s in sides:
        x=s*1.557
        box(x,0,2.221,.496,.739,4.442,17)
        for j in range(9):
            box(x,0,.228+j*.466,.547,.79,.442,18+j%2)
        box(x,0,4.38,.694,.866,.384,20)
        rod((x,-.537,4.365),(x,.513,4.365),.303,21,10)
        rod((x,-.624,4.365),(x,-.467,4.365),.111,23,8)
        for t in sides:
            box(x+.26*t,-.437,3.178,.047,.047,2.497,22)
        box(x+.264*s,-.46,1.951,.381,.349,1.119,16)
        for j in range(3):
            box(x+.264*s,-.46,1.528+.39*j,.409,.384,.113,21)
    box(0,0,4.394,2.819,.419,.257,17)
    box(0,-.406,2.996,2.74,.218,1.539,24)
    for j in range(6):
        box(0,-.551,2.344+j*.258,2.823,.089,.091,25)
    for s in sides:
        rod((1.236*s,-.607,2.348),(0,-.607,3.647),.078,22)
    box(0,-.499,2.244,2.868,.332,.139,21)


def valve():
    box(0,0,.143,.802,.716,.286,18)
    box(0,0,.733,.272,.315,1.219,24)
    rod((0,0,1.104),(0,-.539,1.104),.131,22,9)
    def p(i):
        return (.581*cos(i*tau/14),-.437,1.104+.581*sin(i*tau/14))
    for i in range(14):
        rod(p(i),p(i+1),.066,23,6)
        if i%2==0:
            rod((0,-.437,1.104),p(i),.038,21)
    rod(p(0),(.581,-.791,1.104),.059,16,7)


def spill():
    for s in sides:
        for j in range(4):
            box(s*.591,j*.584-.876,.159+j*.089,.29,.571,.318+j*.178,18+j%2)
    for j in range(4):
        box(0,j*.584-.876,.081+j*.089,.921,.584,.162+j*.178,24+j%2)
        box(0,j*.584-1.148,.157+j*.178,.893,.041,.037,26)


def basin():
    pot(0,0,0,[(0,.827),(.291,.922),(.556,.941),(.556,.807),(.234,.666)],18,8)
    pot(0,0,.276,[(0,.698),(.14,.779)],24,8)
    for i in range(8):
        a=i*tau/8
        rod((.783*cos(a),.783*sin(a),.126),(.907*cos(a),.907*sin(a),.611),.079,21,6)
    for j in range(4):
        box((j-1.5)*.228,0,.429,.114,.891,.041,17)


def dial():
    pot(0,0,0,[(0,.314),(.164,.281),(.287,.127),(.993,.109)],17,9)
    rod((0,.116,1.221),(0,-.137,1.221),.478,22,12)
    rod((0,-.109,1.221),(0,-.158,1.221),.407,16,12)
    for j in range(11):
        a=j*tau/20
        rod((.301*cos(a),-.171,1.221+.301*sin(a)),(.369*cos(a),-.171,1.221+.369*sin(a)),.021,23)
    rod((0,-.201,1.221),(.196,-.201,1.462),.028,27)
    rod((0,-.151,1.221),(0,-.218,1.221),.072,22,7)


def lock():
    box(0,0,.177,1.017,.719,.354,17)
    box(0,0,.559,.551,.389,.542,21)
    box(0,-.213,.574,.171,.082,.277,16)
    for j in range(5):
        y=-.269+.127*j
        for s in sides:
            x=.084*s if j%2 else .022*s
            box(x,y,.841,.041 if j%2 else .136,.192,.059,23)
    for s in sides:
        box(.322*s,0,.743,.118,.424,.661,18)


items={
    sluice:("Raised floodgate","weights door",None,(0,1.683,0,0)),
    valve:("Sluice wheel","flow control",(.731,1.473,.418),(-1.896,-.242,0,18)),
    spill:("Tiered spillway","water steps",(1.357,.61,2.282),(1.856,-.486,0,0)),
    basin:("Catch basin","grating pool",(1.613,.549,1.624),(1.858,-2.594,0,0)),
    dial:("Depth dial","brass gauge",(.566,1.531,.306),(-.929,-1.646,0,18)),
    lock:("Chain lock","latch links",(.915,.973,.616),(-2.085,-2.526,0,0)),
}
proxies={"sluice":[proxy(s*1.578,2.214,0,.612,4.428,1.124) for s in sides]+
         [proxy(0,2.976,.471,2.737,1.601,.294)]}
route=[(0,2.977),(0,-2.56)]
