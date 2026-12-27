from math import sin, cos, tau
from source.mesh import box, loft, pot, rod, palette
from source.collision import box as proxy

palette.extend("121c35 233551 2c5573 46869a 65bbc1 a7d7d3 e0eee0 fff6d7 a04a29 e39030 fec350 f68c5e 385244 60935b b4d159 83604b".split())
category="animal"
theme=["stylized","heron","wetland"]


title="Stylized Pond Heron Family"


def oval(x,y,z,w,d,h,c):
    loft([[(x+w*r*cos(i*tau/8),y+d*r*sin(i*tau/8),z+h*t) for i in range(8)]
          for t,r in ((-1,.23),(-.18,1),(.52,.866),(1,.23))],c)


def leg(x,y,z,u,h=0):
    ankle=(u,y,.028+h)
    knee=(u-.076,y,h+.43*(z-h))
    rod(ankle,knee,.024,25,5)
    rod(knee,(x,y,z),.036,24,5)
    for v in (-.071,0,.071):
        rod(ankle,(u+.159,v+y,.028+h),.017,25)
    box(u+.021,y,.016+h,.102,.063,.032,25)


def head(x,z,dx,dz):
    oval(x,0,z,.159,.121,.128,23)
    oval(x-.041,0,z+.079,.161,.117,.067,16)
    rod((x-.112,0,z+.111),(x-.293,0,z+.038),.028,17,5)
    for s in (-1,1):
        rod((x+.044,s*.091,z+.023),(x+.044,s*.132,z+.023),.036,26,7)
        rod((x+.046,s*.123,z+.024),(x+.046,s*.143,z+.024),.019,16,7)
    L=(dx*dx+dz*dz)**.5
    loft([[(x+.083+t*dx-r*dz/L*sin(i*tau/6),r*cos(i*tau/6),z+t*dz+r*dx/L*sin(i*tau/6))
           for i in range(6)] for t,r in ((0,.064),(.639,.039),(1,.004))],25)


def body(z,points,tip,spread=False):
    oval(-.082,0,z,.383,.209,.226,21)
    rod((-.147,0,z+.032),(-.622,0,z-.109),.101,17,5)
    if not spread:
        for s in (-1,1):
            oval(-.183,s*.124,z+.038,.345,.113,.171,18)
            rod((.059,s*.202,z+.099),(-.438,s*.21,z-.032),.045,20,5)
    p=(.162,0,z)
    for x,h in points:
        rod(p,(x,0,h),.086,22,7)
        pot(x,0,h-.076,[(0,.065),(.077,.091),(.153,.065)],22,7)
        p=(x,0,h)
    head(x,h,*tip)


def fly(z,h):
    for s in (-1,1):
        rod((0,0,z),(.119,s*.449,z+h),.117,19,7)
        for i in range(5):
            rod((.13,s*(.254+i*.043),z+h*(.566+i*.1)),
                (.069-.123*i,s*(.872-.039*i),z+1.71*h-.081*i),.089,17+i%3,5)


def sentry():
    for s in (-1,1):
        leg(-.081,s*.081,.819,s*.047-.141)
    body(.884,[(.29,1.123),(.173,1.392),(.321,1.707)],(.467,-.066))


def strike():
    leg(-.139,.081,.641,-.293)
    leg(-.062,-.083,.631,.067)
    body(.658,[(.442,.764),(.667,.582)],(.184,-.502))


def stalk():
    leg(-.114,.098,.791,-.218)
    leg(-.058,-.098,.792,.148,.158)
    body(.798,[(.392,.946),(.311,1.099),(.548,1.203)],(.481,-.193))


def rest():
    leg(-.05,0,.703,-.083)
    rod((-.095,-.07,.722),(.113,-.073,.573),.031,25,6)
    for i in (-1,0,1):
        rod((.113,-.073,.573),(.237,-.081+i*.041,.619),.019,25)
    body(.77,[(.251,.978),(.169,1.127)],(.226,-.237))


def display():
    for s in (-1,1):
        leg(-.087,s*.096,.703,-.107)
    body(.763,[(.264,1.019),(.152,1.187),(.232,1.439)],(.121,.396),True)
    fly(.77,.407)


def flare():
    leg(-.119,.071,.733,.074,.094)
    leg(-.051,-.093,.758,.151)
    body(.822,[(.381,1.012),(.569,.924)],(.406,-.034),True)
    fly(.811,.179)


def juvenile():
    for s in (-1,1):
        leg(-.08,s*.088,.459,-.073+s*.05)
    body(.526,[(.277,.693),(.18,.929)],(.298,.071))
    for s in (-1,1):
        for i in range(4):
            x=-.341+i*.096
            rod((x,s*.198,.638),(x-.057,s*.233,.532),.037,23,5)


def chick():
    for s in (-1,1):
        leg(-.066,s*.086,.196,-.143)
        oval(-.066,s*.156,.247,.147,.077,.113,19)
    oval(-.041,0,.243,.241,.217,.194,22)
    rod((.091,0,.316),(.174,0,.569),.106,23,6)
    head(.171,.567,.207,.221)
    for i in range(3):
        rod((.129,0,.667),(.042+i*.087,0,.782),.022,21,5)


items={
    sentry:("Watchful pond heron","upright",(.693,1.43,.389),(-4.5,1.8,0,0)),
    stalk:("Wading heron","raised foot",(.729,1.082,.412),(-1.5,1.8,0,0)),
    display:("Courting heron","raised wings",(.683,1.338,.774),(1.5,1.8,0,0)),
    flare:("Landing heron","spread wings",(.741,1.018,.833),(4.5,1.8,0,0)),
    strike:("Fishing heron","strike",(.781,.753,.387),(-4.5,-1.8,0,0)),
    rest:("Resting heron","one leg",(.64,1.024,.346),(-1.5,-1.8,0,0)),
    juvenile:("Speckled juvenile","wing stripes",(.628,.886,.373),(1.5,-1.8,0,0)),
    chick:("Calling nestling","tuft",(.433,.556,.394),(4.5,-1.8,0,0)),
}
route=[(-5.91,0),(5.91,0)]
