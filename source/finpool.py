from source.mesh import pot,rod,box,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("191e2b 34404a 62717d 9daab0 c9d2cb f6f1d6 1d4751 52939a 245544 49864c 94bb4d 942e30 d84f37 e99430 f8c859 fff3ae".split())
theme=["classic","aquarium","marine"]
palette.extend("0f3351 136992 17a6c1 69e6df e54d55 fb8a24 ffb330 fff3c9 462067 9645ad".split())

title="Tropical Aquarium Fish"
category="animal"


from source.mesh import faces


def body(l,w,h,z,tones,tail,tailh):
    section=[(-.5,.28),(-.37,.83),(-.18,1),(.071,.90),(.262,.58),(.362,.238)]
    start=len(faces)
    loft([[(w*r*cos(i*pi/5),l*y,z-h*r*sin(i*pi/5)) for i in range(10)] for y,r in section],tones[0])
    for i in range(50):
        k=start+2+i
        faces[k]=(faces[k][0],tones[i//10])
    loft([[(s*.009,l*y,z-t*ht) for s,t in [(-1,-1),(1,-1),(1,1),(-1,1)]] for y,ht in [(.347,h*.193),(.578,tailh)]],tail)
    for s in (-1,1):
        rod((s*w*.61,-l*.327,z+.208*h),(s*w*.937,-l*.327,z+.208*h),.018,39,8)
        rod((s*w*.911,-l*.327,z+.208*h),(s*w*.99,-l*.327,z+.208*h),.011,16,8)
        rod((s*w*.671,-l*.157,z-.14*h),(s*min(.155,w*1.69),l*.026,z-.43*h),.011,tail,6)


def fin(y,z,length,height,c):
    loft([[(x,y+t*length+d,z+t*height) for x,d in [(-.006,-r),(.006,-r),(.006,r),(-.006,r)]] [::1 if height>0 else -1] for t,r in [(0,.047),(1,.005)]],c)


def clown():
    body(.294,.047,.069,.078,[37,39,37,39,37],37,.057)
    fin(-.031,.123,.064,.046,37)
    fin(.021,.047,.029,-.047,16)


def angel():
    body(.314,.036,.103,.196,[39,16,39,16,39],38,.081)
    fin(-.026,.259,.139,.158,39)
    fin(-.018,.121,.134,-.121,39)


def tang():
    body(.403,.052,.113,.124,[33,33,32,33,32],38,.079)
    fin(-.041,.206,.121,.055,33)
    fin(-.027,.068,.111,-.068,33)
    for s in (-1,1):box(s*.046,-.004,.166,.012,.138,.032,32)


def puffer():
    body(.327,.116,.119,.132,[38,38,39,38,39],34,.058)
    for s in (-1,1):
        for j in range(4):
            t=j*pi/2
            rod((s*.072,-.042+.053*cos(t),.132+.057*sin(t)),(s*.132,-.042+.079*cos(t),.132+.076*sin(t)),.012,20,5)
    fin(-.031,.052,.046,-.052,38)


def wrasse():
    body(.514,.042,.063,.064,[35,34,25,34,35],25,.064)
    fin(-.084,.101,.151,.053,25)
    for j in range(3):
        for s in (-1,1):
            rod((s*.035,-.123+j*.061,.084),(s*.039,-.093+j*.061,.049),.009,38,6)


def lion():
    body(.387,.066,.081,.124,[36,39,36,39,36],36,.108)
    for j in range(5):
        rod((0,-.123+j*.046,.147),(0,-.154+j*.069,.263-.017*j),.011,39 if j%2 else 36,6)
    for s in (-1,1):
        for j in range(4):
            rod((s*.051,-.044,.117),(s*.148,-.05+j*.05,.057+j*.014),.011,36 if j%2 else 39,5)
    fin(-.006,.089,.078,-.089,36)


items={
    clown:("Anemone clownfish","orange reef",(.103,.132,.266),(-1.438,1.451,0,0)),
    angel:("Banner angelfish","striped",(.083,.342,.272),(0,1.451,0,0)),
    tang:("Blue tang","surgeonfish",(.113,.215,.367),(1.438,1.451,0,0)),
    puffer:("Gold puffer","spiny",(.235,.212,.293),(-1.438,-1.451,0,0)),
    wrasse:("Ribbon wrasse","green",(.081,.133,.471),(0,-1.451,0,0)),
    lion:("Scarlet lionfish","fan fins",(.168,.203,.331),(1.438,-1.451,0,0)),
}
route=[(-2.662,0),(2.642,0)]
