"""Painted Falconry Birds. Raptors in static perch poses."""
from source.mesh import loft,pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


title="Painted Falconry Birds"
category="animal"
theme=["painted","falconry","raptor"]


def raptor(r,h,lean,lift,span,dark,mid,light,crest=False):
    for s in (-1,1):
        x=s*.37*r
        box(x,-.018,.016,.057,.133,.032,27)
        rod((x,0,.023),(x,0,.157),.022,27,6)
        for i in (-1,1):
            rod((x,-.046,.023),(x+i*.031,-.113,.014),.013,20,5)
    paint(0,0,.108,[(0,.532*r),(.39*h,r),(.758*h,.898*r),(h,.516*r)],[(mid,light),(light,mid,light),(dark,mid)],10)
    y,z=-lean,.108+h
    rod((0,0,z-h*.333),(0,y,z+.029),.648*r,mid,8)
    paint(0,y,z-.305*r,[(0,.528*r),(.448*r,.782*r),(.891*r,.707*r),(1.169*r,.378*r)],[(light,),(mid,dark),(dark,)],10)
    for s in (-1,1):
        a=(s*.326*r,y-.479*r,z+.211*r)
        b=(s*.493*r,y-.589*r,z+.211*r)
        rod(a,b,.169*r,27,7)
        rod(b,(s*.522*r,y-.628*r,z+.211*r),.097*r,16,6)
        rod((s*.188*r,y-.683*r,z+.366*r),(s*.641*r,y-.404*r,z+.503*r),.099*r,dark,5)
        if crest:
            rod((s*.346*r,y,z+.636*r),(s*.71*r,y+.046,z+1.229*r),r*.153,dark,6)
        shoulder=(s*.644*r,.009,z-.244*h)
        elbow=(s*span,.047,z+lift*h)
        rod(shoulder,elbow,.362*r,dark,7)
        def vane(x,y,z,width,depth):
            return [(s*x,y+j*width,z+s*k*depth) for j,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        loft([vane(.628*r,.054,shoulder[2]-.106*h,.695*r,.189*h),
              vane(span,.104,elbow[2]-.083*h,.862*r,.126*h)],mid)
        for i in range(5):
            start=(elbow[0]+s*(.024-i*.012),.018+i*.019,elbow[2]-.073*r)
            end=(s*(span+.047-i*.012+max(0,lift+.207)*.323),.127+i*.044,elbow[2]-(.601 if lift<0 else .374)*h+i*.018)
            rod(start,end,.175*r,mid if i%2 else dark,6)
            rod(end,(end[0]+s*.009,end[1]+.047,end[2]-.021),.159*r,light,6)
        rod((s*.044,.04,.215),(s*.066,.235+h*.327,.104),.248*r,dark,6)
    rod((0,y-.421*r,z+.146*r),(0,y-1.025*r,z+.081*r),.213*r,27,6)
    rod((0,y-.994*r,z+.081*r),(0,y-1.054*r,z-.244*r),.137*r,16,5)


def peregrine():
    raptor(.149,.321,.13,-.213,.182,16,18,23)


def eagle():
    raptor(.214,.483,.143,.328,.572,20,21,22)


def owl():
    raptor(.205,.329,.065,-.241,.229,20,22,31,True)


def kite():
    raptor(.169,.379,.121,.684,.351,28,29,23)


def hawk():
    raptor(.18,.408,.177,.077,.319,17,18,31)

    for j in range(3):
        rod((-.062,-.154,.223+.042*j),(.062,-.154,.223+.042*j),.021,17,4)


def kestrel():
    raptor(.119,.253,.104,.211,.279,21,22,23)


items={
    peregrine:("Slate peregrine","folded wings",(.368,.536,.383),(-2.109,1.381,0,0)),
    eagle:("Golden eagle","open wings",(.566,.749,.494),(0,1.381,0,0)),
    owl:("Horned owl","ear tufts",(.511,.64,.418),(2.109,1.381,0,0)),
    kite:("Red kite","high wings",(.447,.621,.461),(-2.109,-1.381,0,0)),
    hawk:("Pale goshawk","lean forward",(.478,.654,.453),(0,-1.381,0,0)),
    kestrel:("Copper kestrel","short wings",(.297,.449,.33),(2.109,-1.381,0,0)),
}
route=[(-3.495,0),(3.532,0)]
