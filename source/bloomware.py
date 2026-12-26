"""Painted Wildflower Ceramics. Petals and glaze bands in vertex color."""
from source.mesh import faces,loft,pot,rod,palette
from math import cos,sin,pi
palette.extend("382d42 764452 ac6756 d48862 eab579 f5d39d fce7c1 fff5d6 22425b 256375 419895 84bda5 a42b45 dd4951 ff9553 fbc948".split())
title="Painted Wildflower Ceramics"
theme=["painted","flowers","ceramics"]
category="furniture"


def glaze(profile,base,petal,phase=0):
    # Wrap two eight-column floral repeats around the shoulder.
    stamp=["..vv.v..","...vv...","...p....","..p*p...","...p...."]
    n=16
    start=len(faces)
    pot(0,0,0,profile,base,n)
    for band in range(len(profile)-1):
        for i in range(n):
            col=(i+5)%8
            tone=base+(i+band//2)%2
            if 1<=band<=5:
                mark=stamp[band-1][col]
                tone={"v":26,"p":petal+(i+band+phase)%2,"*":31,".":tone}[mark]
            elif band==0:
                tone=18
            else:
                tone=[30,24,26,21][(band-6)%4]
            k=start+2+band*n+i
            faces[k]=(faces[k][0],tone)
    z,r=profile[-1]
    pot(0,0,z-.002,[(0,r*.84),(.004,r*.84)],16,n)


def vase():
    glaze([(0,.181),(.082,.233),(.192,.342),(.313,.37),(.444,.361),(.563,.328),(.686,.26),(.791,.161),(.93,.144),(.978,.184)],22,28)


def ewer():
    glaze([(0,.15),(.052,.219),(.157,.296),(.239,.32),(.346,.326),(.466,.294),(.551,.254),(.618,.199),(.69,.218)],24,21,1)
    for a,b in zip([(.211,.543),(.434,.547),(.481,.303)],[(.434,.547),(.481,.303),(.261,.197)]):
        rod((a[0],0,a[1]),(b[0],0,b[1]),.04,26,7)
    rod((-.167,0,.571),(-.383,0,.696),.099,21,8)


def basin():
    glaze([(0,.288),(.053,.341),(.11,.389),(.164,.426),(.219,.456),(.268,.476),(.321,.49),(.36,.514)],20,28,2)
    pot(0,0,.36,[(0,.409),(.006,.404)],25,16)
    pot(0,0,.366,[(0,.28),(.005,.28)],26,16)


def urn():
    glaze([(0,.231),(.119,.305),(.241,.321),(.339,.322),(.458,.322),(.556,.318),(.659,.305),(.712,.211),(.741,.22)],22,24,7)
    pot(0,0,.741,[(0,.25),(.064,.252),(.123,.089),(.171,.083),(.214,.105)],28,11)


def flask():
    glaze([(0,.153),(.056,.194),(.17,.272),(.276,.297),(.397,.267),(.49,.208),(.565,.132),(.611,.095),(.879,.078),(.93,.112)],24,28,2)
    pot(0,0,.93,[(0,.073),(.112,.084)],18,8)


def planter():
    glaze([(0,.253),(.073,.308),(.152,.331),(.242,.352),(.336,.374),(.422,.394),(.511,.415),(.529,.441),(.604,.436)],20,24)
    for s in (-1,1):
        rod((s*.354,0,.496),(s*.558,0,.503),.059,18,7)
        rod((s*.532,0,.502),(s*.523,0,.363),.055,19,7)
        rod((s*.523,0,.364),(s*.331,0,.368),.058,18,7)


items={
    vase:("Poppy vase","coral petals",(.682,.917,.682),(-2.014,1.361,0,0)),
    ewer:("Primrose ewer","curved handle",(.667,.639,.62),(.027,1.468,0,0)),
    basin:("Marigold basin","turquoise glaze",(.951,.344,.951),(2.189,1.483,0,0)),
    urn:("Cornflower urn","lidded crock",(.633,.856,.633),(-2.121,-1.492,0,0)),
    flask:("Rose flask","long neck",(.547,.848,.547),(.082,-1.41,0,0)),
    planter:("Iris planter","lug handles",(.854,.572,.854),(2.071,-1.467,0,0)),
}
route=[(-3.718,0),(3.73,0)]
