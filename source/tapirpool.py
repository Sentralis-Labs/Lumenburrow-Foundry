from source.mesh import box, rod, pot, loft, palette
from source.collision import box as proxy

palette.extend("201b34 342b49 574056 855164 b77867 df9c77 f4c684 ffedbb 144957 267780 47ac91 9ccb76 ce535f f2ac53 355575 78c3c7".split())
from math import sin,cos,tau

theme = ["stylized","tapir","scenery"]
category = "animal"


title = "Stylized Forest Tapir Family"


def flank(rings,c,n=8):
    loft([[(x,y+w*cos(tau*i/n),z+h*sin(tau*i/n)) for i in range(n)]
          for x,y,z,w,h in rings],c)


def tapir(pose):
    young=pose in ('calf','dash','snooze')
    sleep=pose in ('snooze','rest')
    brown=20 if young else 18
    s=.578 if young else 1
    z=.393 if sleep else .762
    if pose=='stretch':
        z=.687
    if pose=='dash':
        z=.834
    lift={'alert':.184,'graze':-.308,'scent':.219,'stretch':-.172,
          'snooze':-.177,'rest':-.071,'calf':.054}.get(pose,0)
    yaw={'scent':-.24,'calf':-.137,'rest':-.221,'dash':.107}.get(pose,0)
    rings=[(-.862,0,z,.139,.181),(-.669,0,z+.064,.337,.375),
           (-.33,0,z+.039,.401,.432),(.143,0,z,.369,.398),
           (.494,0,z+.023,.326,.365),(.689,0,z+.077,.223,.242)]
    flank(rings,brown,10)
    rod((-.759,0,z+.079),(-.887,0,z-.121),.054,17,6)
    hz=z+.14+lift
    size=.298 if young else .253
    nose=1.054 if young else 1.154
    flank([(.429,0,z+.115,.198,.226),(.692,yaw*.461,hz+.047,size,.277),
           (.878,yaw*.757,hz+.054,size*.898,.247),
           (nose,yaw,hz-.077,.146,.132)],brown)
    end=hz+(.061 if pose=='scent' else -.283 if pose=='graze' else -.24)
    if sleep:
        end=.115
    ex=nose+(.129 if young else .191)
    flank([(nose-.053,yaw,hz-.047,.151,.142),(ex-.048,yaw*1.119,(hz+end)/2,.113,.114),
           (ex,yaw*1.217,end,.083,.079)],19)
    rod((ex-.042,yaw*1.217,end),(ex+.036,yaw*1.217,end),.081,16,8)
    for side in (-1,1):
        y=side*size*.751+yaw*.772
        a=(.657,yaw*.442+side*.129,hz+.212)
        b=(.57,yaw*.442+side*.227,hz+.406)
        rod(a,b,.091,17,8)
        rod(b,(b[0]-.016,b[1]+side*.014,b[2]+.047),.085,23,8)
        if sleep:
            rod((.861,y,hz+.069),(.971,y+side*.013,hz+.048),.026,16,6)
        else:
            rod((.918,y-.052*side,hz+.086),(.918,y+.031*side,hz+.086),.054,16,8)
            rod((.939,y+.021*side,hz+.104),(.939,y+.043*side,hz+.104),.016,23,6)
        for front in (-1,1):
            x=front*.513
            offset={'walk':.223,'dash':.346,'stretch':.271,'calf':.14}.get(pose,.046)
            step=front*offset*(1 if pose=='stretch' else side)
            foot=x+step
            fy=side*.206
            knee=x+step*.45-front*.097
            kz=z*.541
            raised=(pose=='dash' and side==1) or (pose=='walk' and side<0 and front==1)
            top=.141 if raised else 0
            if sleep:
                foot=x+.273
                fy=side*.317
                knee=x-.069
                kz=.181
            rod((x,side*.172,z+.036),(knee,fy,kz),.141,brown,7)
            rod((knee,fy,kz+.033),(foot,fy,top+.078),.091,17,7)
            pot(foot+.021,fy,top,[(0,.107),(.087,.112),(.138,.072)],16,7)
            for j in (-1,1):
                box(foot+.111,fy+j*.037,top+.036,.059,.059,.072,19)
        if young:
            for j in range(4):
                x=-.584+j*.254
                d=(.338,.38,.376,.359)[j]
                rod((x,side*d,z+.045),(x+.167,side*(d-.006),z+.089),.034,23,6)
                rod((x+.061,side*(d-.052),z+.203),(x+.146,side*(d-.048),z+.216),.031,22,6)
    if young:
        from source.mesh import faces
        for i,(points,c) in enumerate(faces):
            faces[i]=([(x*s,y*s,z*s) for x,y,z in points],c)


def alert():
    tapir('alert')


def walk():
    tapir('walk')


def graze():
    tapir('graze')


def scent():
    tapir('scent')


def stretch():
    tapir('stretch')
    for i in (-1,0,1):
        rod((1.289,-.013,.498),(1.536,i*.121,.327),.065,26,6)


def rest():
    tapir('rest')


def calf():
    tapir('calf')


def dash():
    tapir('dash')


items = {
    alert: ("Ears raised sentry","watch",(1.81,1.26,0.75),(-4.5,2.89,0,0)),
    walk: ("Trail crossing adult","stride",(1.83,1.18,0.74),(-1.5,2.89,0,0)),
    graze: ("Shoreline grazer","feed",(1.82,1.14,0.75),(1.5,2.89,0,0)),
    scent: ("Turning scent check","sniff",(1.81,1.28,0.78),(4.5,2.89,0,0)),
    stretch: ("Leaf carrying adult","forage",(1.89,1.12,0.75),(-4.5,-2.89,0,0)),
    rest: ("Folded resting adult","nap",(1.83,0.81,0.79),(-1.5,-2.89,0,0)),
    calf: ("Striped curious calf","juvenile",(1.01,0.68,0.44),(1.5,-2.89,0,0)),
    dash: ("Bounding tapir calf","run",(1.09,0.72,0.45),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
