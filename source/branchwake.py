"""Branchwake. A cedar observation platform and field shelters."""
from math import sin,cos,tau
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
category="structure"
theme=["forest","fantasy"]
title="Branchwake   /   Canopy lookout"
palette.extend("38262a 634033 845036 aa7146 d69754 e6bd78 fde2a9 234943 3e7461 78a165 bf5535 f8a94d".split())
sides=(-1,1)


def platform():
    pot(0,0,0,[(0,.73),(.365,.539),(1.217,.444),(1.391,.601)],17,10)
    for s in sides:
        for t in sides:
            rod((s*.197,t*.18,.298),(s*1.713,t*1.158,1.343),.127,18,6)
        box(0,1.115*s,1.299,4.117,.218,.202,17)
        box(0,.348*s,1.286,4.153,.148,.228,18)
    for j in range(14):
        x=(j-6.5)*.3
        box(x,0,1.46,.296,3.2,.12,19 if j%3 else 18)
        for s in sides:
            pot(x,s*1.115,1.519,[(0,.032),(.006,.032)],16,6)


def ladder():
    for s in sides:
        pot(.352*s,0,0,[(0,.076),(2.21,.068)],18,7)
        for z in (.258,1.413,2.106):
            pot(.352*s,0,z,[(0,.086),(.071,.086)],21,8)
    for j in range(5):
        z=.26+.296*j
        rod((-.399,0,z),(.399,0,z),.057,20,8)


def rail():
    for s in sides:
        pot(.916*s,0,0,[(0,.089),(1.051,.068)],17,7)
        pot(.916*s,0,.934,[(0,.083),(.072,.082)],26,8)
    for z in (.469,.894):
        for i in range(8):
            def at(j):
                a=(j-4)/4
                return (.916*a,0,z-.127*(1-a*a))
            rod(at(i),at(i+1),.032,21,6)


def lift():
    box(.236,0,1.033,.132,.165,2.066,17)
    box(-.042,0,1.971,.875,.184,.128,18)
    rod((.237,0,1.532),(-.203,0,1.951),.068,19)
    rod((-.342,-.129,1.895),(-.342,.129,1.895),.119,20,12)
    rod((-.421,0,1.91),(-.421,0,.978),.024,21,6)
    for s in sides:
        rod((-.421,0,.982),(-.421,s*.29,.511),.022,21,6)
    pot(-.421,0,.117,[(0,.212),(.403,.322)],19,12)
    for z,r in ((.169,.245),(.398,.302),(.501,.331)):
        pot(-.421,0,z,[(0,r),(.039,r+.009)],21)
    pot(-.421,0,.537,[(0,.281),(.008,.281)],16)


def drum():
    pot(0,0,0,[(0,.316),(.116,.281),(.31,.346),(.62,.362)],18)
    for j in range(12):
        a=tau*j/12
        b=a+tau/12
        rod((.323*cos(a),.323*sin(a),.128),(.367*cos(b),.367*sin(b),.591),.019,21,5)
    pot(0,0,.566,[(0,.385),(.077,.385)],26)
    pot(0,0,.636,[(0,.368),(.036,.365)],22)
    rod((-.258,-.156,.701),(.139,.126,.701),.025,17,6)
    pot(.137,.127,.672,[(0,.061),(.075,.061)],24,8)


def tarp():
    for t in sides:
        pot(0,t*.694,0,[(0,.05),(1.912,.047)],18,7)
        for s in sides:
            rod((0,t*.694,1.821),(.611*s,.694*t,1.423),.039,20)
    for s in sides:
        def seam(x):
            z=1.859-.656*abs(x)
            return [(x,-.806,z-.04),(x,.806,z-.04),(x,.806,z),(x,-.806,z)]
        loft([seam(x) for x in sorted((0,.69*s))],24 if s<0 else 23)
        box(.672*s,0,1.361,.039,1.609,.105,25)


items={
    platform:("Tree platform","cedar supports",None,(0,0,0,0)),
    ladder:("Trunk ladder","bound poles",(.799,2.19,.143),(0,-1.693,0,0)),
    rail:("Rope rail","sagging lines",(2.,1.037,.156),[(x,1.495,1.52,0) for x in (-1.05,1.05)]),
    lift:("Basket lift","pulley basket",None,(-1.326,-.866,1.52,0)),
    drum:("Lookout drum","signal mallet",(.704,.661,.704),(-1.309,.681,1.52,0)),
    tarp:("Rain tarp","ridge shelter",None,(1.213,.054,1.52,0)),
}
proxies={
    "platform":[proxy(0,1.46,0,4.2,.12,3.2),proxy(0,.693,0,1.144,1.386,1.144)],
    "tarp":[proxy(0,.941,s*.694,.102,1.882,.101) for s in sides]+[proxy(0,1.596,0,1.369,.501,1.603)],
    "lift":[proxy(.236,1.026,0,.159,2.052,.18),proxy(-.421,.331,0,.629,.451,.625)],
}
route_height=2.451
route=[(0,1.088),(0,-1.048)]
