"""Mycelune. Jewel-toned cave ecology."""
from source.mesh import palette,pot,rod,loft
from math import sin,cos,tau
palette.extend("342e4c 554067 795782 374367 206070 17a8a8 5fead0 ddffc8 cb598d ff9e8b efce78 b8ae9a".split())
category="vegetation"
theme=["fantasy","cave"]
title="Mycelune   /   Cave ecology"


def shelves():
    loft([[(x+r*cos(i*tau/6),r*sin(i*tau/6),z) for i in range(6)]
          for x,r,z in [(0,.52,0),(-.106,.416,.416),(.046,.289,1.374),(.094,.116,1.638)]],16)
    for j in range(5):
        x,y,z=(-1)**j*(.338-.026*j),-.214,.383+.224*j
        pot(x,y,z,[(0,.074),(.065,.389-j*.024),(.122,.314-j*.023),(.175,.071)],24+j%2,6)


def caps():
    for x,y,h,r in [(-.311,.102,1.571,.551),(.422,.016,.936,.39),(.037,-.352,.507,.261)]:
        pot(x,y,0,[(0,r*.366),(h*.58,r*.15),(h,r*.248)],20,5)
        pot(x,y,h-.065,[(0,r*.314),(.127,r),(.191,r*.908)],22,6)
        pot(x,y,h+.111,[(0,r*1.023),(r*.65,r*.718),(r*.912,r*.131)],21,6)


def blossom():
    pot(0,0,0,[(0,.318),(.196,.204),(.631,.117),(.717,.232)],19,7)
    for j in range(7):
        a=tau*j/7
        loft([[(r*cos(a)+w*cos(tau*i/4),r*sin(a)+w*sin(tau*i/4),z) for i in range(4)]
              for r,w,z in [(.116,.09,.602),(.348,.187,.793),(.462,.021,1.163-j%2*.269)]],24+j%2)
    pot(0,0,.688,[(0,.119),(.246,.218),(.433,.073)],26,7)


def tendrils():
    pot(0,0,0,[(0,.52),(.181,.321)],16,5)
    for j in range(5):
        a=j*tau/5
        x,y=cos(a),sin(a)
        h=1.193+j%3*.481
        loft([[(r*x-s*y+w*cos(tau*i/4),r*y+s*x+w*sin(tau*i/4),z*h) for i in range(4)]
              for r,s,w,z in [(.282,0,.111,.03),(.219,.21,.083,.34),(.322,.06,.074,.629),
                              (.416,-.11,.048,.881),(.316,-.16,.023,1)]],20+j%2)
        pot(.316*x+.16*y,.316*y-.16*x,h-.042,[(0,.058),(.121,.074),(.189,.031)],22,4)


def puff():
    pot(0,0,0,[(0,.274),(.202,.455),(.581,.551),(.828,.357),(.922,.153)],27,9)
    pot(0,0,.894,[(0,.181),(.111,.139),(.111,.083),(.034,.072)],18,7)
    for j in range(9):
        a=j*tau/9
        rod((.469*cos(a),.469*sin(a),.49),(.59*cos(a),.59*sin(a),.562),.068,26,5)


def colony():
    pot(0,0,0,[(0,.291),(.398,.387),(.716,.118)],17,7)
    for j in range(6):
        a=tau*j/6
        x,y=cos(a),sin(a)
        rod((.163*x,.163*y,.423),(.743*x,.743*y,.083),.093,18)
        pot(.743*x,.743*y,0,[(0,.106),(.171,.081),(.312+j%2*.184,.021)],21+j%2,5)


items={
    shelves:("Rose shelves","bracket fungus",(.719,1.221,.72),(-1.39,1.386,0,16)),
    caps:("Tide caps","glow mushroom",(.893,1.184,.555),(1.473,1.486,0,6)),
    blossom:("Spore flower","bloom crown",None,(-1.944,-.224,0,19)),
    tendrils:("Wisp tendrils","curl lights",(.713,1.565,.698),(1.733,-.076,0,-19)),
    puff:("Honey puff","puffball spots",None,(1.002,-1.542,0,12)),
    colony:("Star roots","colony shoots",(.643,.536,.651),(-1.319,-1.721,0,7)),
}
route=[(0,2.196),(0,-2.261)]
