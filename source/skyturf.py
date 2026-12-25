"""Hillside Gliding Field. Six metre apron grid and day markers."""
from source.mesh import box,rod,pot,loft,palette
from source.collision import box as proxy
from math import cos,sin,pi
palette.extend("18293c 2b4055 475d70 78909d abbfc8 e1e6de fdf7da 1b5983 2686ab 73ccdb a63c26 da4c28 ff923e ffcd3d 34807b".split())
theme=["modern","aviation","sport"]
deck=.084
title="Hillside Gliding Field"
category="structure"


def shelter():
    for s in (-1,1):
        for y in (-2.711,0,2.711):
            box(s*5.831,y,1.72,.213,.205,3.44,17)
            box(s*5.831,y,.254,.319,.347,.508,19)
        box(s*5.811,0,1.37,.126,5.481,2.619,20)
        box(s*5.811,0,2.13,.164,5.489,.349,24)
        loft([[(x,y,z) for x,z in [(0,4.258),(s*6,3.254),(s*6,3.483),(0,4.487)]] for y in (s*3,-s*3)],23)
        for y in (-2.77,2.77):
            rod((s*5.786,y,2.374),(s*4.361,y,3.437),.11,18)
    for y in (-2.774,0,2.774):
        box(0,y,3.357,11.826,.154,.211,17)
        box(0,y,3.851,.138,.131,1.02,19)
    box(0,2.804,1.673,11.62,.116,3.341,20)
    box(0,2.729,2.13,11.598,.052,.349,24)
    box(0,0,4.448,.232,6,.119,21)


def runway():
    box(0,0,.036,12,6,.072,18)
    for x in (-4.5,-1.5,1.5,4.5):
        for y in (-1.5,1.5):
            box(x,y,.074,2.985,2.985,.02,19)
    for s in (-1,1):
        box(5.616*s,0,.084,.144,5.986,.008,22)
        for y in (-2,0,2):
            box(0,y,.084,.133,1.084,.009,29)


def threshold():
    box(0,0,.04,11.991,2.158,.08,18)
    for s in (-1,1):
        for j in range(6):
            box(s*(.97+.854*j),0,.081,.417,1.793,.006,22)
        loft([[(x,y,z) for x,y in [(-.056,.783),(s*.587-.056,-.641),(s*.587+.056,-.641),(.056,.783)]] for z in (.079,.084)],29)


def indicator():
    pot(0,0,0,[(0,.343),(.147,.317),(.31,.132)],18,8)
    rod((0,0,.249),(0,0,3.941),.052,21,8)
    rod((0,0,3.801),(.54,0,3.801),.045,16)
    rod((0,0,3.021),(.54,0,3.021),.045,16)
    for j in range(6):
        loft([[ (.476+.438*i,r*cos(t*pi/5),3.411-.019*i*i+r*sin(t*pi/5)) for t in range(10)]
              for i in (j,j+1) for r in [.418-.04*i]],27 if j%2==0 else 22)
    pot(0,0,3.914,[(0,.089),(.126,.073)],28,8)


def signal():
    for s in (-1,1):
        box(.681*s,0,.675,.078,.084,1.35,18)
        box(.681*s,0,.058,.195,.719,.116,17)
    box(0,-.08,1.229,1.874,.131,.955,16)
    for s in (-1,1):
        box(0,-.154,1.229+s*.39,1.752,.021,.051,21)
        rod((.19,-.165,1.23+s*.242),(.614,-.165,1.23),.083,29)
    box(-.173,-.159,1.23,1.061,.048,.132,29)


def rail():
    for x in (-1.431,0,1.431):
        box(x,0,.514,.116,.134,1.028,23)
        box(x,0,.055,.138,.449,.11,17)
        box(x,0,1.01,.123,.138,.076,29)
    for z in (.297,.916):
        box(0,0,z,3,.093,.091,21)
    for i in range(10):
        box((i-4.5)*.271,0,.611,.037,.045,.634,19)


items={
    shelter:("Glider shelter","blue roof",None,(0,6,deck,0)),
    runway:("Tow apron","concrete seam",(12,deck,6),[(0,y,0,0) for y in (-6,0,6)]),
    threshold:("Launch threshold","piano keys",(12,deck,2.158),(0,-10.079,0,180)),
    indicator:("Striped windsock","crosswind",None,(-7.024,-5.355,0,180)),
    signal:("Launch board","direction arrow",(1.874,1.707,.72),(7.519,-7.313,0,0)),
    rail:("Viewing rail","steel bars",(3,1.048,.449),[(7.03,y,0,90) for y in (-3,0,3)]),
}
proxies={"shelter":[proxy(5.82*s,1.682,0,.33,3.364,5.747) for s in (-1,1)]+[proxy(0,1.677,-2.8,11.64,3.354,.151),proxy(0,3.53,0,12,.54,6)],
         "indicator":[proxy(0,2,0,.428,4,.428)]}
route_height=deck+.94
route=[(0,10.074),(0,-7.126)]
