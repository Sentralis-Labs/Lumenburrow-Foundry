"""Hillside Kite Festival. Local bridle coordinates are in metres."""
from source.mesh import box, loft, palette, rod
from math import sin,cos,pi
palette.extend("30283e 6b3d39 b77546 ffbc49 fce4ae b93a45 ed6140 246077 28959b 82d4bb 5a4079 984d86".split())
theme=["festival","hillside","wind"]
title="Hillside Kite Festival"
category="furniture"


def sail(points,c,y=0,t=.018):
    # In XZ a clockwise outline has its normal toward positive Y.
    if sum(x*b-a*z for (x,z),(a,b) in zip(points,points[1:]+points[:1]))>0:
        points=points[::-1]
    loft([[(x,v,z) for x,z in points] for v in (y-t/2,y+t/2)],c)


def spar(a,b,c=17,r=.017,y=-.017):
    rod((a[0],y,a[1]),(b[0],y,b[1]),r,c,4)


def tie(z,h,y=-.021):
    apex=(0,y-.338,z)
    for k in (-1,1):
        rod((0,y,z+k*h),apex,.009,20)
    box(*apex,.047,.044,.049,19)


def diamond():
    for s in (-1,1):
        sail([(0,0),(s*.616,.91),(0,.91)],23 if s==1 else 24)
        sail([(0,.91),(s*.616,.91),(0,1.452)],19 if s==1 else 22)
    spar((0,.016),(0,1.449))
    spar((-.61,.91),(.61,.91))
    tie(.788,.317)


def ray():
    for s in (-1,1):
        sail([(0,.291),(0,1.287),(s*1.147,.093)],23)
        sail([(0,.291),(s*.551,.209),(s*.868,0)],25,.008)
        sail([(s*.266,.949),(s*.48,.738),(s*.875,.23)],20,-.011)
        spar((0,1.261),(s*1.127,.104),18)
        spar((0,.561),(s*.604,.561))
    spar((0,.291),(0,1.276))
    tie(.674,.251)


def lantern():
    for x in (-.36,.36):
        for y in (-.346,.346):
            spar((x,0),(x,1.642),17,.019,y)
    for z in (.255,1.387):
        for s in (-1,1):
            box(0,.346*s,z,.722,.022,.458,21)
            box(.36*s,0,z,.022,.69,.458,22)
            for d in (-.174,.174):
                box(0,.359*s,z+d,.724,.012,.045,19)
        spar((-.36,z),(.36,z),18,.019,-.36)
    spar((0,.248),(0,1.396),17,.019,-.36)
    tie(.821,.524,-.36)


def swallow():
    for s in (-1,1):
        sail([(0,.412),(s*.502,0),(s*.223,.79)],26,.007)
        sail([(0,.412),(0,1.075),(s*.636,1.193)],27)
        sail([(s*.258,.714),(s*.636,1.193),(s*1.046,1.358)],21,-.006)
        spar((s*.495,.012),(0,1.051),18)
        spar((0,.755),(s*1.028,1.343),18)
    sail([(-.135,.854),(0,1.326),(.135,.854)],19,-.012)
    spar((0,.426),(0,1.306))
    tie(.798,.246)


def wheel():
    for j in range(12):
        def pt(k,r):
            return (r*cos(k*pi/6),.77+r*sin(k*pi/6))
        sail([(0,.77),pt(j,.77),pt(j+1,.77)],(19,22,20)[j%3])
        if j<6:
            spar(pt(j,.751),pt(j+6,.751),18,.014)
    sail([(0,.514),(.245,.77),(0,1.026),(-.245,.77)],21,-.031,.022)
    tie(.77,.391)


def crest():
    for s in (-1,1):
        sail([(0,.057),(s*.568,.367),(s*.568,1.19),(0,1.499)],24)
        sail([(0,.426),(s*.567,.765),(0,1.113)],20,-.012)
        sail([(s*.43,.318),(s*.554,.369),(s*.549,0)],22)
    for z in (.367,1.19):
        spar((-.573,z),(.573,z))
    spar((0,.058),(0,1.49))
    tie(.783,.382)


items={
    diamond:("Split diamond","four panels",None,(-2.63,1.14,1.12,0)),
    ray:("Manta wing","delta wing",None,(0,1.15,1.395,0)),
    lantern:("Lantern box","cellular kite",None,(2.56,1.165,.978,0)),
    swallow:("Swallowtail","bird kite",None,(-2.606,-1.136,.164,0)),
    wheel:("Sun wheel","radial cloth",None,(0,-1.123,.126,0)),
    crest:("Hillside crest","hexagonal sail",None,(2.569,-1.127,.021,0)),
}
route=[(-4,0),(4,0)]
