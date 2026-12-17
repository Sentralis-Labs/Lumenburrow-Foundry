"""Saffron Square. A merchant's day stall and six trade props."""
from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy
from math import sin, cos, tau

palette.extend("812e43 c64345 f0b642 fde1a3 325e61 548b7d 779653".split())
title = "Saffron Square   /   Market"
category = "structure"
sides = (-1,1)


def booth():
    for i in sides:
        for j in sides:
            box(1.34*i,.782*j,1.116,.094,.093,2.232,1)
            box(1.34*i,.782*j,.095,.137,.127,.19,2)
        box(0,.782*i,2.182,2.862,.126,.101,2)
        box(1.34*i,0,2.174,.119,1.832,.099,2)
    for j in range(10):
        x=(j-4.5)*.302
        c=17 if j%2 else 19
        for i in sides:
            loft([[(x+dx,y,h+offset) for dx,y,h in [(-.15,min(0,i*1.04),2.56 if i>0 else 2.171),
                    (.15,min(0,i*1.04),2.56 if i>0 else 2.171),(.15,max(0,i*1.04),2.171 if i>0 else 2.56),
                    (-.15,max(0,i*1.04),2.171 if i>0 else 2.56)]] for offset in (0,.055)],c)
        box(x,-1.022,2.11,.299,.052,.183,c)
    box(0,-.503,.406,2.532,.599,.812,1)
    box(0,-.513,.853,2.644,.726,.09,3)
    for j in range(12):
        box((j-5.5)*.204,-.818,.422,.189,.079,.759,2)
    box(0,-.865,.716,2.42,.028,.072,18)


def spices():
    box(0,0,.034,.89,.519,.068,1)
    for i in sides:
        box(0,i*.241,.109,.893,.051,.218,3)
    for j in range(4):
        box((j-1.5)*.282,0,.124,.042,.431,.242,2)
    for j,c in enumerate((17,18,22)):
        x=(j-1)*.281
        box(x,0,.117,.238,.421,.161,c)
        loft([[(x+i*w,k*d,h) for i,k in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for h,w,d in [(.196,.12,.204),(.289,.03,.065)]],c)
    rod((-.261,.039,.262),(-.114,.249,.399),.023,19)


def scales():
    pot(0,0,0,[(0,.222),(.113,.211),(.164,.084)],1,8)
    pot(0,0,.164,[(0,.048),(.877,.048)],18,8)
    rod((-.394,0,.822),(.394,0,.925),.039,1)
    for i in sides:
        z=.474+i*.052
        pot(i*.369,0,z,[(0,.081),(.074,.18)],18,10)
        for j in sides:
            rod((i*.369,j*.168,z+.062),(i*.369,0,z+.393),.012,6)
    pot(0,0,1.041,[(0,.087),(.126,.013)],18,6)


def pottery():
    for i in sides:
        for j in sides:
            box(i*.551,j*.211,.429,.083,.076,.858,1)
    for j in range(2):
        z=.177+j*.646
        box(0,0,z,1.215,.556,.082,2)
        for i in (-1,0,1):
            x=.36*i
            if j:
                pot(x,0,z+.041,[(0,.084),(.18,.169),(.292,.106),(.35,.067),(.39,.089)],21,6)
                pot(x,0,z+.431,[(0,.063),(.004,.063)],16,6)
            else:
                pot(x,0,z+.041,[(0,.073),(.117,.159),(.18,.164)],17,7)
                pot(x,0,z+.221,[(0,.128),(.005,.128)],1,6)


def oranges():
    box(0,0,.069,.692,.596,.138,1)
    for i in sides:
        box(0,i*.28,.161,.699,.052,.118,3)
    for j in range(3):
        for i in range(3-j):
            for k in range(3-j):
                x,y=(i-1+j*.5)*.194,(k-1+j*.5)*.176
                pot(x,y,.138+.144*j,[(0,.038),(.086,.107),(.174,.056)],18 if (i+k)%3 else 22,5)
    box(.042,0,.611,.098,.046,.037,22)


def cashbox():
    box(0,0,.109,.512,.369,.218,20)
    box(0,0,.237,.528,.382,.068,21)
    for i in sides:
        box(i*.205,0,.141,.031,.393,.282,18)
    box(0,-.201,.189,.112,.038,.128,18)
    box(0,-.223,.183,.021,.012,.046,0)
    for i in sides:
        box(i*.076,0,.297,.024,.035,.061,1)
    box(0,0,.328,.186,.046,.029,1)


def textiles():
    box(0,0,.068,.971,.495,.136,2)
    for i,c in enumerate((16,18,20,17)):
        x=(i-1.5)*.218
        h=(1.23,1.11,1.34,1.08)[i]
        pot(x,0,.136,[(0,.107),(h,.107)],c,8)
        pot(x,0,h+.136,[(0,.041),(.057,.041)],3,6)
        pot(x,0,.494,[(0,.112),(.073,.112)],19,8)
    for i in sides:
        box(i*.457,0,.346,.054,.33,.63,1)
        box(0,i*.163,.315,.964,.048,.086,3)


items = {
    booth: ("Canvas stall","awning counter",None,(0,1,0,0)),
    spices: ("Spice bins","scoop merchant",None,(-.772,.445,.898,0)),
    scales: ("Hanging scales","balance pans",(.526,.893,.352),(-2.131,-1.586,0,0)),
    pottery: ("Pottery stand","glaze ceramics",(1.17,.969,.516),(-2.261,.39,0,0)),
    oranges: ("Fruit pyramid","citrus crate",None,(.064,.478,.898,0)),
    cashbox: ("Merchant coffer","coin lockbox",None,(.876,.481,.898,0)),
    textiles: ("Cloth rolls","fabric vendor",(.962,1.31,.442),(2.11,.27,0,0)),
}
proxies={"booth":[proxy(i*1.34,1.14,j*.782,.1,2.28,.1) for i in sides for j in sides]+
         [proxy(0,.449,.513,2.574,.898,.72),proxy(0,2.31,0,3,.416,2.04)]}
route=[(-2.76,.639),(2.711,.639)]
