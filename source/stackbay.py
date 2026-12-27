"""Climate Controlled Stacks and Archival Enclosures. Modular game scenery."""
from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

from source.collision import box as proxy

category = "structure"
palette.extend("242a2e 30383c 465159 606970 888f92 b2b6b4 d7d1ba fff2d3 173934 295447 527763 8ea68a 6e4329 9d6c34 ca9246 edbf72".split())
theme = ["archive","records","storage"]


sides = (-1,1)


def rings(profile,c,n=6):
    loft([[(x+w*cos(i*tau/n+.18),y+d*sin(i*tau/n+.18),z) for i in range(n)]
          for x,y,z,w,d in profile],c)

title = "Climate Controlled Stacks and Archival Enclosures"


def cabinet():
    box(0,0,.088,1.6,.738,.176,18)
    for s in sides:
        box(s*.736,0,1.214,.102,.714,2.146,25)
    box(0,.322,1.207,1.442,.068,2.133,24)
    box(0,0,2.293,1.6,.741,.106,26)


def volumes():
    cabinet()
    for i in range(4):
        z = .212+i*.513
        box(0,0,z,1.417,.691,.081,19)
        for j in range(10):
            x = (j-4.5)*.131
            h = .391+.021*((j+i)%3)
            box(x,0,z+h/2+.039,.119,.566,h,28+(i+j)%4)
            box(x,-.282,z+.284,.088,.022,.102,23)


def seal():
    cabinet()
    for s in sides:
        box(s*.342,-.291,1.206,.673,.112,2.044,26)
        box(s*.342,-.355,1.206,.565,.027,1.886,25)
        box(s*.104,-.381,1.12,.043,.064,.371,20)
        box(s*.342,-.382,1.857,.31,.031,.154,22)


def climate():
    cabinet()
    box(0,0,1.173,1.419,.67,2.122,20)
    for i in range(12):
        box(0,-.342,.281+i*.102,1.184,.088,.061,18)
    box(0,-.348,1.845,1.212,.082,.467,17)
    for s in sides:
        rod((s*.382,-.373,1.843),(s*.382,-.413,1.843),.138,23,10)
        rod((s*.382,-.415,1.843),(s*.451,-.415,1.907),.012,16)


def folios():
    cabinet()
    for i in range(6):
        z = .198+i*.341
        box(0,0,z,1.397,.684,.056,26)
        for j in range(3):
            box(0,-.032,z+.062+j*.071,1.184,.563,.071,30 if j==0 else 22)
        rod((-.632,-.333,z+.084),(.632,-.333,z+.084),.036,18)


def logger():
    box(0,0,.036,.423,.304,.072,17)
    box(0,0,.398,.084,.129,.709,20)
    rod((0,-.102,.718),(0,.107,.718),.236,25,12)
    rod((0,-.121,.718),(0,-.096,.718),.193,23,12)
    rod((0,-.126,.718),(.082,-.126,.841),.018,28)


def dryer():
    box(0,0,.341,.726,.49,.682,21)
    box(0,-.251,.188,.645,.046,.257,26)
    for i in range(6):
        box(0,-.248,.384+i*.042,.562,.041,.024,18)
    box(0,0,.703,.716,.479,.057,25)
    pot(.201,0,.714,[(0,.054),(.063,.054)],30,8)


def cassette():
    box(0,0,.056,1.127,.542,.112,18)
    for i in range(11):
        box((i-5)*.094,0,.261,.036,.419,.39,20)
    for s in sides:
        box(s*.531,0,.261,.056,.535,.482,25)


def saddle():
    box(0,0,.046,1.238,.519,.092,25)
    for s in sides:
        for t in sides:
            rod((s*.071,.177*t,.063),(s*.483,.177*t,.371),.055,19)
        box(s*.466,0,.348,.179,.547,.084,30)
    box(0,0,.114,.257,.561,.074,22)

items = {
    volumes: ("Ventilated binding case","ledgers",(1.6,2.346,.741),(-2.4,1.26,0,0)),
    seal: ("Gasket door archive","sealed cases",(1.6,2.346,.741),(-0.8,1.26,0,0)),
    climate: ("Climate tower","air return",(1.6,2.346,.741),(0.8,1.26,0,0)),
    folios: ("Folio retention stack","paper shelves",(1.6,2.346,.741),(2.4,1.26,0,0)),
    logger: ("Humidity dial","meter",(.46,.954,.304),(-2.4,-1.26,0,0)),
    dryer: ("Condensate cabinet","dryer",(.726,.772,.49),(-0.8,-1.26,0,0)),
    cassette: ("Air baffle cassette","filters",(1.127,.502,.542),(0.8,-1.26,0,0)),
    saddle: ("Padded binding cradle","book stand",(1.238,.396,.56),(2.4,-1.26,0,0)),
}
route = [(-2.816,0),(2.816,0)]
