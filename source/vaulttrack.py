"""Archive Carriage Tracks and Shelf Drives. Modular game scenery."""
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

title = "Archive Carriage Tracks and Shelf Drives"


def track():
    box(0,0,.047,1.6,.897,.094,19)
    for s in sides:
        box(0,s*.302,.114,1.6,.071,.047,21)


def rack():
    track()
    box(0,0,.101,1.6,.126,.025,17)
    for i in range(18):
        box((i-8.5)*.089,0,.118,.056,.123,.031,20)


def wheel(x,y,z,r):
    rod((x,y-.041,z),(x,y+.132,z),.073,18,8)
    def at(t):
        return x+r*cos(t),y,z+r*sin(t)
    for i in range(12):
        rod(at(tau*i/12),at(tau*(i+1)/12),.035,17,6)
        if i%4==0:
            rod((x,y,z),at(tau*i/12),.033,21)
    rod(at(0),(x+r,y-.122,z),.036,30,6)


def crank():
    track()
    box(0,0,.207,.817,.763,.164,18)
    box(0,0,1.246,.741,.671,1.945,25)
    box(0,-.344,1.94,.521,.036,.218,22)
    wheel(0,-.421,1.086,.294)


def detector():
    track()
    box(.412,0,.626,.351,.742,1.036,24)
    for s in sides:
        box(.194,s*.295,.273,.166,.127,.182,17)
        rod((.086,s*.295,.273),(.134,s*.295,.273),.047,31,8)
    box(.412,0,1.184,.393,.79,.102,26)
    pot(.412,0,1.219,[(0,.116),(.164,.102),(.213,.073)],30,8)


def parked():
    track()
    box(0,0,.186,1.278,.773,.141,17)
    for s in sides:
        box(s*.569,0,1.113,.083,.652,1.742,25)
    for i in range(5):
        z = .316+i*.411
        box(0,0,z,1.145,.636,.065,26)
        if i<4:
            for j in range(6):
                box((j-2.5)*.165,0,z+.174,.149,.534,.313,29+(i+j)%3)


def reducer():
    box(0,0,.072,.736,.515,.144,18)
    rod((0,-.157,.403),(0,.166,.403),.317,25,10)
    rod((0,-.209,.403),(0,-.126,.403),.17,20,8)
    rod((0,-.298,.403),(0,-.182,.403),.086,17,6)
    for i in range(8):
        x,z = .241*cos(tau*i/8),.403+.241*sin(tau*i/8)
        rod((x,-.184,z),(x,-.137,z),.028,21,6)


def brake():
    box(0,0,.041,.671,.324,.082,19)
    box(-.166,0,.187,.251,.189,.234,24)
    rod((-.171,0,.217),(.215,0,.557),.048,18)
    rod((.143,0,.494),(.348,0,.676),.076,30,8)


def axle():
    box(0,0,.041,1.171,.384,.082,18)
    rod((-.681,0,.212),(.681,0,.212),.066,21,8)
    for s in sides:
        rod((.379*s,0,.212),(.496*s,0,.212),.209,17,10)
        rod((.357*s,0,.212),(.398*s,0,.212),.218,19,10)


def buffer():
    box(0,0,.084,.791,.334,.168,19)
    for s in sides:
        box(.251*s,0,.223,.133,.213,.308,20)
        rod((.251*s,0,.313),(.251*s,-.218,.313),.11,16,8)

items = {
    detector: ("End of travel sensors","rail stop",(1.6,1.432,.897),(-2.4,1.26,0,0)),
    rack: ("Toothed track bed","rack rail",(1.6,.137,.897),(-0.8,1.26,0,0)),
    parked: ("Parked folder carriage","mobile shelf",(1.6,1.984,.897),(0.8,1.26,0,0)),
    crank: ("Three spoke drive cabinet","handwheel",(1.6,2.219,.897),(2.4,1.26,0,0)),
    reducer: ("Shelf drive reducer","gear unit",(.736,.721,.515),(-2.4,-1.26,0,0)),
    brake: ("Parking lever","carriage lock",(.671,.69,.324),(-0.8,-1.26,0,0)),
    axle: ("Flanged shelf axle","rollers",(1.171,.43,.384),(0.8,-1.26,0,0)),
    buffer: ("Rubber impact pair","bumper",(.791,.423,.334),(2.4,-1.26,0,0)),
}
route = [(-2.816,0),(2.816,0)]
