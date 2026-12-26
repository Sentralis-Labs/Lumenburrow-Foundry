from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


from source.collision import box as proxy
theme=["painted","manuscript","royal"]
title="Painted Royal Scriptorium"
category="structure"


def gallery():
    box(0,0,.1,3,3,.2,19)
    box(0,1.386,1.676,3,.228,3.071,23)
    box(0,1.25,.384,3,.114,.397,21)
    for s in (-1,1):
        x=s*1.311
        box(x,-1.278,.379,.378,.397,.358,18)
        paint(x,-1.278,.51,[(0,.179),(.212,.137),(2.051,.141),(2.21,.177)],[[27],[19,23],[27]])
        box(x,-1.278,2.809,.377,.416,.207,18)
        box(x,1.189,1.687,.353,.246,2.985,20)
        rod((x,-1.278,2.351),(.621*s,-1.278,3.067),.127,21,7)
    box(0,-1.279,3.042,3,.388,.331,20)
    box(0,0,3.245,3,3,.171,21)
    for i in range(-3,4):box(i*.401,-1.478,3.039,.157,.044,.168,27)
    box(0,1.23,2.793,2.307,.18,.175,21)


def windows():
    gallery()
    for i in range(-1,2):
        x=.679*i
        box(x,1.199,1.675,.61,.186,1.864,17)
        for s in (-1,1):
            for j in range(3):
                box(x+s*.13,1.091,1.111+.529*j,.219,.053,.476,[25,27,29][(j+i)%3])
        box(x,1.012,.739,.662,.354,.103,18)


def shelves():
    gallery()
    for j in range(4):
        z=.592+.513*j
        box(0,.992,z,2.362,.514,.103,20)
        for i in range(10):
            x=-.991+i*.221
            h=.281+.037*((i*3+j)%5)
            box(x,.985,z+.044+h/2,.202,.387,h,(24,17,29,21)[(i+j)%4])
            box(x,.787,z+.143,.205,.023,.026,27)


def desk():
    gallery()
    for x in (-.804,.804):
        box(x,.898,.621,.187,.609,.844,20)
    box(0,.875,1.024,2.211,.839,.115,21)
    box(-.201,.855,1.094,.81,.592,.038,31)
    for j in range(5):box(-.211,.689+j*.069,1.117,.536,.023,.012,18)
    pot(.651,.712,1.067,[(0,.134),(.127,.15),(.191,.075)],17,8)
    rod((.657,.728,1.182),(.87,.879,1.593),.044,23,6)


def banner():
    gallery()
    box(0,1.142,1.969,1.448,.081,1.863,28)
    for x in (-.618,.618):box(x,1.085,1.969,.065,.067,1.817,27)
    for s in (-1,1):
        rod((0,1.052,1.581),(.437*s,1.052,2.304),.055,27,6)
        rod((0,1.052,1.581),(.311*s,1.052,1.928),.069,23,6)
    box(0,.908,.507,2.085,.646,.631,18)
    box(0,.897,.847,2.151,.713,.074,19)


def scrolls():
    gallery()
    for i in (-1,0,1):
        x=i*.721
        paint(x,.867,.2,[(0,.263),(.376,.294),(.677,.327)],[[24],[25,24]])
        for j in (-1,0,1):
            rod((x+j*.147,.846,.736),(x+j*.213,.782,1.399+j*.179+i*.057),.093,23,8)
            pot(x+j*.187,.801,1.031,[(0,.105),(.087,.105)],29,7)


def press():
    gallery()
    box(0,.894,.574,1.619,.756,.752,20)
    for x in (-.674,.674):box(x,.879,1.422,.145,.414,1.627,21)
    box(0,.877,2.092,1.699,.489,.212,20)
    pot(0,.876,1.249,[(0,.124),(1.229,.124)],18,9)
    box(0,.866,1.26,1.153,.697,.167,21)
    box(0,.861,1.058,.847,.572,.247,31)
    rod((-.511,.884,2.364),(.511,.884,2.364),.061,27,8)


items={
    windows:("Stained lancets","glass",None,(-3,2.558,0,0)),
    shelves:("Manuscript stacks","books",None,(0,2.558,0,0)),
    desk:("Copy desk","quill",None,(3,2.558,0,0)),
    banner:("Guild tapestry","crest",None,(-3,-2.558,0,0)),
    scrolls:("Vellum bins","scrolls",None,(0,-2.558,0,0)),
    press:("Binding press","screw",None,(3,-2.558,0,0)),
}
proxies={fn.__name__:[proxy(0,.1,0,3,.2,3),proxy(0,1.701,-1.337,3,3,.326),proxy(0,3.236,0,3,.186,3)]+[proxy(1.311*s,1.639,1.278,.378,2.878,.402) for s in (-1,1)] for fn in items}
for fn,w,h,d in [(windows,2.123,2.379,.331),(shelves,2.366,2.483,.532),(desk,2.209,.909,.814),(banner,2.14,.681,.675),(scrolls,2.102,1.259,.624),(press,1.706,2.117,.766)]:
    proxies[fn.__name__].append(proxy(0,.2+h/2,d/2-1.225,w,h,d))
route=[(-6.268,0),(6.283,0)]
