from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("29313e 364759 4c6173 708698 9cb5c2 dce6e7 543333 995e39 e6a540 39708c 72b8d5 ab4028".split())
theme = ["mountain","alpine","winter"]
category = "structure"


title = "Glacial Runoff Crossings"


def sill():
    box(0,0,.061,3,3,.122,17)
    box(0,0,.145,1.762,3,.069,25)
    for s in (-1,1):
        x=1.188*s
        box(x,0,.527,.624,2.039,.902,18)
        box(x,0,.984,.624,1.974,.168,19)
    box(0,0,1.104,3,1.828,.192,19)
    for x in (-1.227,1.227):
        box(x,.97,1.074,.344,.259,.551,24)


def twin():
    sill()
    for i in range(3):
        box(0,0,.264+i*.317,.281,2.32,.319,18+i%2)
    for s in (-1,1):
        x=.493*s
        box(x,-.031,.886,.881,2.173,.261,22)
        box(x,-1.089,.868,.789,.077,.137,23)


def crib():
    sill()
    for i in range(4):
        for s in (-1,1):
            x=s*(.781-.101*i)
            box(x,0,.286+.21*i,.369,2.224,.217,18+i%2)
            box(x,-1.111,.286+.21*i,.332,.056,.177,20)


def flume():
    sill()
    for x in (-.646,.646):
        box(x,0,.412,.136,3,.612,22)
        box(x,0,.739,.153,3,.068,23)
    box(0,0,.302,1.292,3,.093,26)
    for j in range(5):
        box(0,-1.391+j*.131,.356,.504+j*.081,.054,.029,21)


def rack():
    sill()
    for i in range(9):
        x=(i-4)*.201
        rod((x,-1.393,.147),(x,-.836,1.048),.051,17,6)
    for y,z in ((-1.291,.303),(-.972,.827)):
        box(0,y,z,1.879,.071,.099,24)


def splitter():
    sill()
    for s in (-1,1):
        rod((0,-.449,.364),(.844*s,-1.383,.364),.244,18)
        rod((0,-.449,.571),(.844*s,-1.383,.571),.112,21)
    for i in range(3):
        box(0,i*.346-.284,.418,.232,.366,.562,19)


def vault():
    sill()
    from math import cos,sin,pi
    for i in range(9):
        a=(i+.5)*pi/9
        x=.834*cos(a)
        z=.164+.791*sin(a)
        box(x,0,z,.312,2.228,.318,19+i%2)
    box(0,-1.129,.98,.317,.124,.363,24)


def freeze():
    sill()
    for i in range(9):
        x=(i-4)*.204
        h=.327+.154*(i*i%5)
        pot(x,-.895,1.061-h,[(0,.018),(h*.74,.081),(h,.134)],20+i%2,6)
    for x in (-.511,.381):
        pot(x,-1.139,.154,[(0,.31),(.104,.269),(.183,.136)],26,7)


def outfall():
    sill()
    for i in range(4):
        y=-1.292+i*.398
        h=.277+i*.136
        box(0,y,h/2,1.842,.411,h,18)
        box(0,y,h,1.651,.416,.059,26)
        box(0,y-.183,h-.067,1.641,.051,.171,21)
    box(0,.821,.34,1.862,1.358,.68,18)
    box(0,.822,.684,1.62,1.356,.067,25)


proxies={k:[proxy(0,.6,0,3,1.2,1.83),proxy(0,.072,1.203,3,.144,.576),proxy(0,.072,-1.203,3,.144,.576)]
         for k in "twin crib flume rack splitter vault freeze outfall".split()}



items = {
    twin: ("Twin barrel crossing","divided",None,(-4.5,2.89,0,0)),
    crib: ("Corbel stone throat","masonry",None,(-1.5,2.89,0,0)),
    flume: ("Lined meltwater flume","aqueduct",None,(1.5,2.89,0,0)),
    rack: ("Glacial log screen","screen",None,(4.5,2.89,0,0)),
    splitter: ("Split torrent apron","divide",None,(-4.5,-2.89,0,0)),
    vault: ("Voussoir snow bridge","arch",None,(-1.5,-2.89,0,0)),
    freeze: ("Icicle curtain span","ice",None,(1.5,-2.89,0,0)),
    outfall: ("Stepped cascade outlet","cascade",None,(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
