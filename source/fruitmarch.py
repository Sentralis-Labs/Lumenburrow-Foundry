"""Cartoon Fruit Parade. Six static performers with glove hands and parade boots."""
from source.mesh import pot,rod,box,palette
from math import sin,cos,pi
palette.extend("201530 592448 9e2949 e1374a ff795e ffaf31 ffe64e fff9d7 194d47 15964e 96d835 31d9ce 333183 7450bb ed559a ffc4bf".split())
title="Cartoon Fruit Parade"
category="animal"
theme=["cartoon","fruit","parade"]


def puff(x,y,z,r,h,c,n=7):
    pot(x,y,z-h,[(0,.547*r),(.881*h,r),(1.681*h,.832*r),(2*h,.31*r)],c,n)


def boots(w,c,step=0):
    for s in (-1,1):
        rod((s*.129,0,.492),(s*w,s*step,.132),.049,16,7)
        puff(s*w,s*step-.06,.112,.173,.112,c,9)


def smile(y,z):
    puff(0,y+.043,z-.134,.136,.098,31)
    for s in (-1,1):
        x=.107*s
        puff(x,y,z,.084,.124,23)
        puff(x+.016,y-.069,z,.041,.077,16)
        puff(x+.021,y-.096,z+.034,.019,.022,23,5)
        rod((0,y-.065,z-.188),(s*.078,y-.051,z-.145),.017,16,6)


def hands(w,z,left,right):
    for s,h in [(-1,left),(1,right)]:
        rod((s*(w-.117),0,z),(s*(w+.146),-.059,h),.044,16,6)
        puff(s*(w+.146),-.059,h,.099,.111,23)


def apple():
    boots(.18,28,.057)
    puff(0,0,.66,.448,.417,19,12)
    smile(-.403,.759)
    hands(.41,.604,.891,.41)
    rod((0,0,1.012),(-.082,0,1.279),.048,17,7)
    rod((-.056,0,1.163),(.229,0,1.29),.092,25,7)


def pear():
    boots(.207,19)
    pot(0,0,.264,[(0,.228),(.269,.437),(.46,.371),(.759,.218),(.931,.178),(1.005,.09)],26,12)
    smile(-.365,.624)
    hands(.399,.554,.294,.858)
    rod((0,0,1.241),(.132,0,1.469),.044,17,7)


def pineapple():
    boots(.156,28,.119)
    pot(0,0,.27,[(0,.193),(.129,.331),(.681,.329),(.807,.243)],21,10)
    smile(-.312,.852)
    hands(.327,.663,1.048,1.048)
    for i in range(6):
        a=i*pi/3
        rod((0,0,1.016),(.371*cos(a),.273*sin(a),1.472-i%2*.183),.103,25+i%2,5)
        puff(.305*cos(a),.305*sin(a),.479,.056,.075,22,5)


def berry():
    boots(.141,22)
    pot(0,0,.241,[(0,.112),(.26,.301),(.583,.428),(.764,.36),(.844,.209)],30,11)
    smile(-.378,.839)
    hands(.357,.704,.714,.694)
    for i in range(5):
        a=i*2*pi/5
        rod((0,0,1.117),(.429*cos(a),.429*sin(a),.979),.099,25,5)
        puff(.241*cos(a),.241*sin(a),.445,.033,.054,22,5)
    rod((0,0,1.039),(0,0,1.254),.057,24,6)


def citrus():
    boots(.186,25,.101)
    puff(0,0,.679,.471,.347,22,11)
    for s in (-1,1):
        puff(.441*s,0,.697,.105,.123,21)
    smile(-.425,.731)
    hands(.495,.656,.952,.968)
    pot(0,0,.978,[(0,.279),(.056,.284),(.068,.181),(.252,.16)],28,9)
    pot(0,0,1.06,[(0,.182),(.064,.18)],20,9)


def plum():
    boots(.168,21)
    puff(0,0,.76,.361,.497,29,11)
    smile(-.32,.814)
    hands(.334,.693,.396,1.017)
    pot(0,0,1.165,[(0,.207),(.113,.309),(.184,.144)],27,10)
    puff(.024,0,1.38,.071,.074,27)


items={
    apple:("Waving apple","red coat",(.811,1.04,.861),(-2.016,1.471,0,0)),
    pear:("Pear marcher","pear sway",(.772,1.156,.779),(.062,1.517,0,0)),
    pineapple:("Pineapple cheer","leaf crown",(.651,1.09,.647),(2.117,1.487,0,0)),
    berry:("Strawberry dancer","outstretched arms",(.72,.991,.791),(-2.173,-1.422,0,0)),
    citrus:("Lemon leader","silk hat",(.948,.985,.856),(.038,-1.518,0,0)),
    plum:("Plum greeter","pom hat",(.699,1.214,.694),(2.161,-1.514,0,0)),
}
route=[(-3.518,0),(3.54,0)]
