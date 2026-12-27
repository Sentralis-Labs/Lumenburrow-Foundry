"""Static mine cage loading and arrest props, Z up in meters."""
from math import tau, sin, cos
from source.mesh import box, loft, palette, pot, rod

palette.extend("27232d 3e3840 5a5460 87868b b4aba0 634034 905237 bf7040 36536b 487492 7397a7 9e4127 df782c f5b944 673131".split())
title = "Mine Cage Loading and Arrest Fixtures"
theme = ["mine", "underground", "shaft", "loading"]
category = "structure"


def hub(x,y,z,r,color):
    rod((x,y+.066,z),(x,y-.093,z),r,color,10)
    rod((x,y-.087,z),(x,y-.127,z),r*.48,16,6)


def cage():
    box(0,0,.085,1.619,1.307,.17,16)
    for x in (-.453,.453):
        box(x,0,.21,.079,1.306,.122,19)
    for x in (-.726,.726):
        for y in (-.568,.568):
            box(x,y,1.242,.123,.114,2.366,25)
        for i in range(4):
            box(x,0,.367+.171*i,.112,1.114,.147,22)
        for side in (-1,1):
            rod((x,side*.572,.929),(x,-side*.572,2.33),.056,18)
        box(x,0,1.569,.069,1.12,.084,16)
    box(0,0,2.427,1.672,1.362,.163,24)
    for x in (-.207,.207):
        box(x,0,2.571,.123,.226,.206,18)
    rod((-.325,0,2.617),(.325,0,2.617),.058,29,8)
    for y in (-.682,.682):
        for i in range(5):
            box((i-2)*.285,y,2.419,.148,.031,.11,28)
    for z in (.423,.916,1.451):
        box(0,.56,z,1.469,.102,.085,18)


def buffers():
    # Twin impact springs on transverse base rails.
    box(0,0,.072,1.772,1.182,.144,17)
    for side in (-1,1):
        x=side*.492
        pot(x,0,.126,[(0,.344),(.091,.344),(.156,.214),(.517,.214)],18,10)
        for i in range(22):
            def point(j):
                return x+.26*cos(tau*j/7),.26*sin(tau*j/7),.241+j*.017
            rod(point(i),point(i+1),.041,28)
        pot(x,0,.596,[(0,.301),(.071,.301),(.124,.271)],20,10)
        for y in (-.451,.451):
            rod((x,y,.118),(x,0,.49),.091,24)
    box(0,0,.746,1.571,.728,.108,16)


def wedge():
    # Inclined sawteeth and opposed serrated guide shoes.
    box(0,0,.072,1.179,.904,.144,17)
    box(0,.138,1.257,.206,.254,2.352,19)
    for i in range(8):
        z=.363+i*.263
        loft([[(x,-.094,z),(x,.044,z),(x,.044,z+.163)] for x in (-.105,.105)],16)
    for side in (-1,1):
        x=side*.313
        rod((side*.412,0,.114),(x,0,1.323),.117,24)
        box(x,0,1.377,.349,.474,.721,25)
        rod((x,-.271,1.113),(side*.181,-.271,1.692),.068,28)
        hub(x,-.24,1.221,.117,29)
        box(side*.179,-.026,1.557,.154,.276,.394,18)
    box(0,.227,1.166,.924,.126,.136,17)


def gate():
    # Folding lattice with latch and diagonal leaves in the shut position.
    for side in (-1,1):
        x=.823*side
        box(x,0,.072,.227,.784,.144,16)
        box(x,0,1.119,.135,.147,2.174,24)
        box(x,0,2.129,.207,.197,.143,17)
        for z in (.427,1.753):
            box(x,-.029,z,.166,.144,.226,28)
    for z in (.396,1.788):
        box(0,0,z,1.665,.089,.071,18)
    for i in range(6):
        x=-.774+i*.258
        for j in range(3):
            z=.396+j*.464
            rod((x,0,z),(x+.258,0,z+.464),.037,20)
            rod((x+.258,-.027,z),(x,-.027,z+.464),.037,19)
    box(.011,0,1.087,.114,.147,1.483,25)
    box(.063,-.089,1.133,.262,.07,.191,27)
    hub(.072,-.096,1.133,.063,29)


def bridge():
    # A short hinged rail tongue for the gap to a shaft cage.
    box(0,0,.072,1.566,1.323,.144,17)
    for x in (-.625,.625):
        box(x,0,.149,.192,1.392,.142,24)
        for i in range(4):
            box(x,-.418+i*.274,.217,.143,.121,.016,28)
    for x in (-.453,.453):
        box(x,0,.201,.079,1.506,.14,19)
    for i in range(6):
        box(0,-.504+i*.196,.141,.811,.094,.068,18)
    for x in (-.681,0,.681):
        rod((x-.11,-.658,.123),(x+.11,-.658,.123),.101,26,8)
    rod((-.829,-.658,.123),(.829,-.658,.123),.042,16,8)


def chocks():
    box(0,0,.057,1.554,1.177,.114,17)
    for x in (-.453,.453):
        box(x,0,.179,.079,1.408,.184,19)
        box(x,.119,.314,.261,.437,.163,27)
        loft([[(u,-.087,.37),(u,.328,.37),(u,.328,.74),(u,.147,.703)]
              for u in (x-.109,x+.109)],28)
        box(x,.223,.688,.243,.234,.094,16)
    rod((-.814,.233,.361),(.814,.233,.361),.073,18,10)
    for x in (-.682,.682):
        box(x,.237,.219,.114,.222,.342,24)
    rod((.758,.229,.349),(.758,-.336,.756),.048,27)
    rod((.729,-.351,.762),(.951,-.351,.762),.069,29,8)


def pusher():
    box(0,0,.097,1.693,.958,.194,17)
    for y in (-.339,.339):
        box(0,y,.284,1.551,.107,.229,25)
        for i in range(4):
            hub(-.579+i*.369,y,.326,.115,19)
    for i in range(6):
        x=-.613+.219*i
        box(x,0,.443,.167,.742,.107,18)
        box(x,0,.503,.069,.661,.038,20)
    box(-.316,0,.598,.173,.476,.31,27)
    rod((-.326,-.156,.682),(-.326,.156,.682),.112,28,10)
    for side in (-1,1):
        rod((-.326,side*.109,.712),(.087,side*.109,1.03),.064,26)
    box(.118,0,1.047,.096,.65,.284,29)
    box(.188,0,1.047,.073,.571,.201,16)


def chair():
    # Retractable landing support, showing its extended crosshead.
    box(0,0,.079,1.723,.897,.158,17)
    for x in (-.536,.536):
        box(x,.184,.532,.236,.296,.898,24)
        rod((x,.223,.548),(x,-.396,.874),.121,28)
        box(x,-.416,.909,.291,.281,.194,18)
        hub(x,.006,.539,.127,29)
        rod((x,.241,.193),(x,-.317,.88),.052,19)
    box(0,-.44,1.044,1.492,.283,.109,16)
    for x in (-.453,.453):
        box(x,-.44,1.122,.277,.246,.064,20)
    rod((-.778,.205,.539),(.778,.205,.539),.084,19,10)
    rod((-.726,.205,.556),(-.726,.447,1.26),.061,27)
    box(-.726,.451,1.257,.194,.161,.181,29)


items = {
    buffers: ("Impact buffer bed", "springs shock", (1.754,.8,1.174),(-2,2,0,0)),
    cage: ("Rail deck shaft cage", "open cage guide", (1.614,2.494,1.298),(-2,2,.8,0)),
    gate: ("Folding loading barrier", "lattice interlock", (1.696,2.131,.378),(0,2,0,0)),
    wedge: ("Opposed arrest wedges", "brake shoes teeth", (1.003,2.381,.752),(2,2,0,0)),
    bridge: ("Hinged rail tongue", "transfer bridge hinge", (1.554,.271,1.501),(-3,-2,0,0)),
    chocks: ("Wheel retention pawls", "rail chock", (1.556,.693,1.383),(-1,-2,0,0)),
    pusher: ("Chain dog loader", "pusher face", (1.675,1.151,.929),(1,-2,0,0)),
    chair: ("Retractable landing chair", "seat crosshead support", (1.68,1.131,.914),(3,-2,0,0)),
}
route = [(-4.404,0),(4.404,0)]
