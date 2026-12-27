from math import cos, sin, tau
from source.mesh import box, loft, palette, pot, rod

palette.extend("241925 412336 643849 8f5348 a46b35 cb9747 f5cf79 33234e 543573 8750a3 c689e0 f3ead0 35605e 558d7d 84404a".split())
category = "structure"
theme = ["library", "magic", "vault", "medieval"]


def stud(x,y,z,r,color=21):
    rod((x,y+.031,z),(x,y-.044,z),r,color,8)
    rod((x,y-.028,z),(x,y-.072,z),r*.55,26,4)


def oak(x,y,h):
    box(x,y,h/2,.122,.127,h,17)
    for z in (.089,h-.121):
        box(x,y,z,.155,.16,.093,20)
    pot(x,y,h-.067,[(0,.089),(.093,.089),(.166,.028)],21,6)

title = "Chained Communal Reading Bays"


def chain(x,y,z,count,step=.109):
    # Alternating diamond links. One end hangs from the point given.
    for i in range(count):
        a=tau*(.061+i*.25)
        h=z-i*step
        p=[(x,y,h+.016),(x+.405*step*cos(a),y+.405*step*sin(a),h-.5*step),
           (x,y,h-step-.016),(x-.405*step*cos(a),y-.405*step*sin(a),h-.5*step)]
        for j in range(4):
            rod(p[j-1],p[j],.016,21 if i%2 else 22)


def duet():
    # Two readers share a tether rail and face each other over one volume.
    box(0,0,.071,1.631,1.441,.142,17)
    for side in (-1,1):
        oak(side*.672,0,1.463)
        pot(0,side*.56,.097,[(0,.141),(.337,.09),(.391,.284)],18,8)
        pot(0,side*.56,.468,[(0,.275),(.067,.265)],24,8)
    box(0,0,.812,1.461,.612,.103,19)
    box(0,0,.862,1.141,.517,.033,23)
    rod((-.697,0,1.352),(.697,0,1.352),.036,20,8)
    for side in (-1,1):
        chain(side*.461,0,1.352,4,.12)
        box(side*.461,0,.892,.127,.117,.056,21)


def circle():
    pot(0,0,0,[(0,.451),(.182,.451),(.252,.239),(.859,.196)],17,8)
    pot(0,0,.781,[(0,.874),(.098,.874)],19,8)
    pot(0,0,.862,[(0,.71),(.026,.71)],24,8)
    pot(0,0,.799,[(0,.121),(.678,.091)],20,8)
    for i in range(4):
        a=i*tau/4
        x,y=.582*cos(a),.582*sin(a)
        rod((0,0,1.46),(x,y,1.314),.04,21,6)
        chain(x,y,1.314,4,.11)
        pot(x,y,.877,[(0,.079),(.047,.079)],20,6)
    pot(0,0,1.433,[(0,.111),(.15,.152),(.323,.018)],26,6)


def chorus():
    # A stepped choir bay with one continuous sliding chain bar.
    for i in range(3):
        y=(i-1)*.473
        h=.338+i*.293
        box(0,y,h/2,1.733,.512,h,17)
        box(0,y,h,1.79,.49,.065,19)
        for side in (-1,1):
            box(side*.376,y,h+.045,.628,.339,.069,24)
    for x in (-.791,.791):
        oak(x,-.633,1.026)
        rod((x,-.633,.763),(x,.57,1.534),.051,20,6)
        box(x,.574,1.171,.109,.114,.802,18)
    rod((-.814,-.621,.924),(.814,-.621,.924),.036,21,8)
    for x in (-.433,.433):
        chain(x,-.627,.923,5)
        box(x,-.636,.406,.145,.082,.105,20)


def fan():
    # A pivoting hush screen separates readers on adjacent benches.
    pot(0,0,0,[(0,.345),(.086,.345),(.162,.156),(.624,.139)],17,8)
    for i in range(7):
        a=(i-3)*.327
        def edge(theta):
            return [(r*sin(theta),y,.582+r*cos(theta))
                    for r,y in ((.093,.048),(.093,-.048),(1.075,-.048),(1.075,.048))]
        loft([edge(a+.156),edge(a-.156)],23+i%3)
        rod((0,0,.611),(1.069*sin(a),0,.582+1.069*cos(a)),.036,20)
        stud(.936*sin(a),-.049,.582+.936*cos(a),.048)
    stud(0,-.127,.58,.141)


def rail():
    for x in (-.831,.831):
        box(x,0,.064,.272,.607,.128,17)
        oak(x,0,1.828)
    for z in (.594,1.71):
        rod((-.837,0,z),(.837,0,z),.053,20,8)
    for i in range(4):
        x=(i-1.5)*.395
        rod((x-.08,0,1.71),(x+.08,0,1.71),.092,24,8)
        chain(x,0,1.677,5,.156)
        box(x,0,.806,.197,.137,.225,18)
        stud(x,-.086,.803,.064)


def takeup():
    box(0,0,.068,1.167,.765,.136,17)
    for x in (-.442,.442):
        oak(x,.114,1.742)
        rod((x,-.298,.095),(x,.114,.771),.046,19)
    rod((-.56,.114,1.548),(.56,.114,1.548),.078,20,8)
    rod((-.274,.114,1.548),(.274,.114,1.548),.179,23,10)
    for side in (-1,1):
        rod((side*.235,.114,1.548),(side*.308,.114,1.548),.236,21,10)
    chain(0,-.057,1.542,8,.124)
    pot(0,-.057,.264,[(0,.089),(.116,.173),(.249,.173),(.332,.067)],24,8)
    pot(0,-.057,.447,[(0,.191),(.047,.191)],21,8)


def index():
    # Lending tabs select a tether rather than a loose book.
    for x in (-.601,.601):
        box(x,0,.062,.207,.557,.124,17)
        oak(x,0,1.835)
    box(0,0,1.102,1.167,.177,1.283,18)
    for j in range(3):
        box(0,-.097,.747+j*.37,1.119,.092,.303,23)
        for i in range(4):
            x=(i-1.5)*.253
            z=.753+j*.37
            box(x,-.157,z,.194,.069,.219,24 if i==j else 20)
            stud(x,-.203,z+.039,.047,22)
            box(x,-.201,z-.051,.099,.036,.037,27)
    rod((-.621,-.016,.377),(.621,-.016,.377),.042,21,6)


def anchor():
    # A shared floor chain manifold for radial seats.
    pot(0,0,0,[(0,.337),(.161,.337),(.213,.254),(.582,.156)],17,8)
    pot(0,0,.54,[(0,.236),(.114,.236)],20,8)
    for i in range(4):
        a=i*tau/4
        x,y=cos(a),sin(a)
        rod((.158*x,.158*y,.609),(.462*x,.462*y,.421),.051,21,6)
        rod((.461*x,.461*y,.436),(.581*x,.581*y,.548),.051,21,6)
        pot(.572*x,.572*y,.483,[(0,.076),(.11,.076),(.171,.018)],26,6)
    chain(0,-.219,.631,4)
    box(0,-.277,.188,.171,.111,.125,20)


items = {
    chorus: ("Stepped choir reading bay", "choral seating tether", (1.73,1.102,1.391),(-3,2,0,0)),
    rail: ("Sliding clasp exchange", "chain swap selection", (1.771,1.739,.263),(-1,2,0,0)),
    index: ("Tether assignment board", "token reader slot", (1.29,1.721,.303),(1,2,0,0)),
    takeup: ("Chain slack counterweight", "tension spool", (1.039,1.731,.51),(3,2,0,0)),
    duet: ("Facing reader pair", "tether shared seat", (1.602,1.298,1.401),(-3,-2,0,0)),
    fan: ("Folding hush fan", "silence privacy", (1.608,1.468,.271),(-1,-2,0,0)),
    circle: ("Four reader carousel", "round station chain", (1.627,1.337,1.616),(1,-2,0,0)),
    anchor: ("Four way tether anchor", "hook floor chain", (.959,.59,.917),(3,-2,0,0)),
}
route = [(-4.43,0),(4.43,0)]
