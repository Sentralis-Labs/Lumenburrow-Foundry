from source.mesh import box, rod, pot, palette
from source.collision import box as proxy

palette.extend("382735 61352f 874830 b57749 d6a470 f0d9ab fceaca 305156 44726c 80a68d bdc6a0 823442 a64237 e1ad52 45617a 91b5be".split())
theme = ["kitchen","shop","scenery"]
category = "structure"


title = "Food Dock Crate Exchange"


def legs(w,d,h):
    for x in (-w*.432,w*.432):
        for y in (-d*.397,d*.397):
            box(x,y,(h-.037)/2,.096,.096,h-.037,6)
    box(0,0,h-.041,w,d,.082,7)


def crate(x,y,z,c):
    box(x,y,z+.08,.621,.469,.16,c)
    for s in (-1,1):
        box(x+s*.278,y,z+.143,.057,.468,.26,c)
        box(x,y+s*.208,z+.164,.619,.05,.241,c)
    for j in range(5):
        box(x+.106*(j-2),y-.23,z+.131,.049,.029,.139,6)
    box(x,y,z+.269,.642,.49,.049,c)


def roller():
    legs(2.182,.887,.674)
    for i in range(15):
        x=(i-7)*.142
        rod((x,-.397,.73),(x,.397,.73),.07,7,10)
    for y in (-.399,.399):
        box(0,y,.739,2.173,.073,.173,24)
    crate(-.536,0,.788,24)
    crate(.397,0,.788,29)


def tunnel():
    legs(1.626,.933,.8)
    for x in (-.694,.694):
        box(x,0,1.247,.139,.846,.918,24)
    box(0,0,1.683,1.583,.963,.173,7)
    for i in range(9):
        box((i-4)*.137,-.123,1.217,.132,.046,.794,31+i%2*-6)
    box(.697,-.433,1.282,.096,.046,.123,29)


def tower():
    box(0,0,.119,.934,.787,.238,6)
    for i in range(5):
        crate(0,0,.228+i*.291,24 if i%2 else 7)
    for s in (-1,1):
        box(s*.377,.184,.946,.061,.296,1.729,23)
        box(s*.351,.087,1.746,.169,.431,.097,29)


def lift():
    box(0,0,.107,1.337,.936,.214,6)
    for y in (-.326,.326):
        for s in (-1,1):
            rod((s*.52,y,.184),(-s*.52,y,.713),.061,29)
    box(0,0,.733,1.314,.908,.134,7)
    crate(0,0,.794,24)


def scales():
    box(0,0,.119,1.546,.992,.238,6)
    box(-.216,0,.263,1.039,.834,.093,7)
    for y in (-.214,.214):
        box(-.216,y,.318,.916,.093,.031,23)
    box(.554,.166,.727,.138,.137,1.069,24)
    box(.554,.166,1.243,.476,.282,.278,6)
    box(.554,.018,1.252,.354,.037,.151,31)


def hatch():
    legs(2.323,1.103,.8)
    for x in (-1.061,1.061):
        box(x,0,1.467,.16,.337,1.434,23)
    for i in range(6):
        box(0,0,1.653+.092*i,2.077,.127,.086,7)
    box(0,0,2.199,2.326,.47,.184,24)
    crate(-.514,-.226,.797,29)


def buffer():
    box(0,0,.071,1.693,.93,.142,6)
    for x in (-.667,0,.667):
        box(x,0,.247,.133,.849,.229,16)
    for y in (-.441,.441):
        box(0,y,.177,1.653,.088,.236,29)
    for x in (-.318,.318):
        box(x,.333,.428,.129,.121,.626,24)
    box(0,.333,.713,.861,.143,.084,7)


def split():
    legs(2.211,.839,.8)
    for x in (-.724,0,.724):
        crate(x,0,.796,24 if x else 29)
        box(x,.347,1.176,.069,.074,.779,6)
        box(x,.347,1.539,.427,.091,.196,22)


items = {
    roller: ("Crate transfer rollers","arrival",(2.18,1.07,0.88),(-4.5,2.89,0,0)),
    tunnel: ("Strip curtain tunnel","clean",(1.61,1.75,0.93),(-1.5,2.89,0,0)),
    tower: ("Empty crate stacker","return",(0.92,1.79,0.78),(1.5,2.89,0,0)),
    lift: ("Crate lift platform","scissor",(1.33,1.08,0.93),(4.5,2.89,0,0)),
    scales: ("Incoming floor scale","weigh",(1.54,0.98,0.99),(-4.5,-2.89,0,0)),
    hatch: ("Receiving shutter","window",(2.32,2.27,1.09),(-1.5,-2.89,0,0)),
    buffer: ("Dolly capture stop","bumper",(1.69,0.51,0.92),(1.5,-2.89,0,0)),
    split: ("Crate grading lanes","sorting",(2.2,1.37,0.83),(4.5,-2.89,0,0)),
}
route = [(-6.652,0),(6.652,0)]
