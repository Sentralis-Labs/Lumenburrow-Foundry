from source.mesh import box,pot,rod,loft,palette,faces
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("14142f 292750 434578 7670a3 889ed6 9dfff6 12b0bd 236494 7b2447 bc345c ff5c58 ff994e ffde79 fff5c4 b84284 ff91c9".split())
theme=["stylized","abyss","vent"]


title="Stylized Abyssal Jellyfish"
category="animal"


def drape(z,r,h,n,c,m,twist):
    pot(0,0,z,[(0,r*.72),(.077,r),(.151,r*.94)],m,12)
    pot(0,0,z+.118,[(0,r*.975),(h*.52,r*.846),(h*.9,r*.493),(h,r*.207)],c,12)
    for j in range(n):
        t=j*2*pi/n
        u=r*.543
        last=(u*cos(t),u*sin(t),z+.05)
        for k in range(1,5):
            a=t+twist*k
            d=u*(1+.402*sin(j+k*1.59))
            p=(d*cos(a),d*sin(a),(.062 if k==4 else 0)+z*(1-k*(1-.108*(j%3))/4))
            rod(last,p,r*(.099-.011*k),m if k==4 else c,5)
            last=p
        pot(last[0],last[1],last[2]-.062,[(0,r*.04),(.068,r*.102),(.121,r*.055)],m,5)


def moon():
    drape(.814,.746,.342,6,23,21,.29)
    pot(0,0,1.219,[(0,.284),(.078,.211)],21,8)


def lantern():
    drape(1.317,.487,.741,5,26,28,-.16)
    for j in range(6):
        t=pi*j/3
        path=[(r*cos(t),r*sin(t),z) for r,z in ((.46,1.448),(.414,1.823),(.233,2.097),(.095,2.169))]
        for lo,hi in zip(path,path[1:]):
            rod(lo,hi,.038,27,5)


def veil():
    drape(1.639,.611,.474,8,30,31,.553)
    pot(0,0,2.17,[(0,.211),(.184,.088)],31,7)


def pearl():
    drape(.691,.482,.59,4,22,21,.615)
    for j in range(7):
        t=2*pi*j/7
        pot(.416*cos(t),.416*sin(t),.71,[(0,.079),(.119,.116),(.209,.055)],21,6)


def crest():
    drape(1.117,.583,.372,7,19,31,-.331)
    for j in (-1,0,1):
        pot(.207*j,0,1.432,[(0,.126),(.189,.114),(.534-.18*abs(j),.027)],30,6)


def saucer():
    drape(.922,.821,.264,5,25,27,.04)
    for j in range(8):
        t=j*pi/4
        rod((.646*cos(t),.646*sin(t),1.028),(.884*cos(t),.884*sin(t),.804),.078,28,5)


items={
    moon:("Blue moon jelly","moon",None,(-2.448,1.873,0,0)),
    lantern:("Ribbed lantern","lantern",None,(0,1.873,0,0)),
    veil:("Spiral veil","veil",None,(2.448,1.873,0,0)),
    pearl:("Pearl fringe jelly","fringe",None,(-2.448,-1.873,0,0)),
    crest:("Amethyst crown","crest",None,(0,-1.873,0,0)),
    saucer:("Sunburst medusa","sunburst",None,(2.448,-1.873,0,0)),
}
proxies={fn.__name__:[proxy(0,z+h/2,0,w,h,w)] for fn,z,w,h in (
    (moon,.814,1.187,.451),(lantern,1.317,.78,.822),(veil,1.639,.979,.573),
    (pearl,.691,.774,.651),(crest,1.117,.913,.465),(saucer,.922,1.356,.357))}
route=[(-3.846,0),(3.846,0)]
