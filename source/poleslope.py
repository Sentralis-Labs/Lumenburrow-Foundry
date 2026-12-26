from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","winter","ski"]
palette.extend("202238 414259 63617c 91abc4 c9e6f6 f6fbff 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Ski Park"
category="structure"


def poles(c):
    for x in (-16,12):
        cell(x,-3,0,4,6,6,c)
        cell(x+1,-1,6,2,2,19,18)
        for j in range(3):
            cell(x,-2,7+6*j,4,4,3,c)
            cell(x,-2,10+6*j,4,4,3,21)


def start():
    poles(28)
    cell(-16,-2,25,32,4,3,27)
    cell(-7,-3,24,14,6,6,16)
    for i in range(3):cell(-5+i*4,-4,26,2,1,2,[24,26,30][i])


def finish():
    poles(23)
    cell(-16,-2,25,32,4,6,23)
    for i in range(10):
        for j in range(2):cell(-15+i*3,-3,25+j*3,3,1,3,16 if (i+j)%2 else 21)
    for x in (-16,14):cell(x,-1,31,2,2,4,25)


def grind():
    for y in (-10,0,10):
        cell(-3,y-1,0,6,2,1,18)
        cell(-1,y-1,1,2,2,5,23)
    cell(-1,-12,6,2,24,1,19)
    cell(-1,-12,7,2,24,1,20)


def timer():
    cell(-6,-3,0,12,6,2,17)
    cell(-1,-1,2,2,2,9,19)
    cell(-8,-2,11,16,4,9,16)
    for i in (-6,-1,4):
        for z in (12,18):cell(i,-3,z,3,1,1,26)
        for x in (i,i+2):cell(x,-3,13,1,1,5,26)
    cell(-9,-3,20,18,6,1,24)


def flag():
    cell(-6,-2,0,12,4,1,17)
    for x in (-5,4):
        cell(x,-1,1,1,2,16,19)
        cell(x,-1,17,1,2,2,26)
    cell(-4,-1,9,8,1,7,24)
    for i in range(3):cell(-3+i,-2,10+i,6-i*2,1,1,21)


def rack():
    cell(-8,-4,0,16,8,2,17)
    for x in (-8,6):cell(x,2,2,2,2,9,18)
    cell(-8,2,11,16,2,2,19)
    for j in range(6):
        x=-7+2*j+j//2
        h=12+2*(j//2)
        cell(x,0,2,1,2,h,[29,24,26][j//2])
        cell(x,-1,1+h,1,1,2,21)
        cell(x,-1,6,1,1,3,16)


items={
    start:("Start lights","green signal",None,(-5.35,2.587,0,0)),
    finish:("Chequered finish","banner",None,(0,2.587,0,0)),
    grind:("Grind rail","snowboard",(.25,1,3),(5.35,2.587,0,0)),
    timer:("Race clock","timing board",(2.056,2.625,.696),(-5.35,-2.587,0,0)),
    flag:("Slalom marker","red flag",(1.312,2.375,.41),(0,-2.587,0,0)),
    rack:("Ski rack","equipment",(2,2.25,.842),(5.35,-2.587,0,0)),
}
proxies={key:[proxy(1.75*s,1.5,0,.5,3,.625) for s in (-1,1)]+[proxy(0,3.5,0,4,1,.625)] for key in ("start","finish")}
route=[(-7.977,0),(7.982,0)]
