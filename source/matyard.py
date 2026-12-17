"""Matyard. Gymnastic training and scoring fixtures."""
title="Matyard   /   Hall fittings"
from source.mesh import box,rod,loft,pot,palette
from source.collision import box as proxy
from math import sin,cos,pi
category="structure"
theme=["modern","urban"]
palette.extend("1a293d 233d67 275090 4277b8 71badc c4e6e9 f4eedf 7d3936 ba4c32 ec8140 e4b784 c58f64 55657d 94a9b4".split())


def chalk():
    pot(0,0,0,[(0,.311),(.067,.336),(.124,.094),(.747,.063)],28)
    pot(0,0,.726,[(0,.126),(.176,.311),(.252,.334)],18)
    pot(0,0,.973,[(0,.352),(.051,.352)],20)
    pot(0,0,1.024,[(0,.309),(.028,.206)],22)
    for i in range(4):
        box((i-2)*.091,.05*(-1)**i,1.066,.079,.114,.063,21+i%2)


def board():
    box(0,0,.027,1.394,.669,.054,16)
    for i in range(4):
        for y in [-.227,.227]:
            pot(.161+i*.139,y,.054,[(0,.043),(.085+.019*i,.063)],29,8)
    def corners(h):
        return [(-.685,-.32,.054+h),(.685,-.32,.215+h),(.685,.32,.215+h),(-.685,.32,.054+h)]
    loft([corners(0),corners(.046)],27)
    loft([corners(.046),corners(.064)],24)
    box(.426,0,.251,.043,.639,.016,22)


def trolley():
    for s in [-1,1]:
        for t in [-1,1]:
            x,y=s*.821,t*.411
            z=.104*cos(pi/12)
            rod((x,y-.052,z),(x,y+.052,z),.104,16,12)
            rod((x,y-.059,z),(x,y+.059,z),.053,29,12)
    box(0,0,.222,2.244,1.122,.088,28)
    for i in range(5):
        box(.03*(-1)**i,0,.343+i*.158,1.989,1.073,.154,18+i%2)
        for s in [-1,1]:
            box(s*.524,-.539,.343+i*.158,.204,.027,.057,16)
    for y in [-.472,.472]:
        box(-1.069,y,.746,.059,.059,1.022,29)
    rod((-1.069,-.525,1.241),(-1.069,.525,1.241),.063,16,8)


def landing():
    box(0,0,.193,1.835,1.212,.386,18)
    box(0,0,.569,1.835,1.212,.366,19)
    box(0,0,.817,1.841,1.218,.13,20)
    for s in [-1,1]:
        box(s*.589,0,.885,.084,1.205,.006,22)
        for t in [-1,1]:
            box(s*.529,t*.617,.24,.234,.038,.068,16)
        box(s*.918,0,.561,.016,.479,.112,25)

def podium():
    for j,(h,glyph) in enumerate([(.422,"abged"),(.652,"bc"),(.301,"abgcd")]):
        x=(j-1)*.962
        box(x,0,h/2,.956,.848,h,17+j)
        box(x,0,h+.026,.956,.856,.052,20)
        for segment,(u,z,w,d) in zip("abcdefg",[(0,1,1,.28),(.5,.5,.28,1),(.5,-.5,.28,1),(0,-1,1,.28),(-.5,-.5,.28,1),(-.5,.5,.28,1),(0,0,1,.28)]):
            if segment in glyph:
                box(x+.094*u,-.434,h/2+.094*z,.094*w,.021,.094*d,22)


def ladder():
    for s in [-1,1]:
        box(s*.542,0,1.236,.112,.151,2.472,27)
        for h in [.267,2.194]:
            box(s*.542,.081,h,.168,.177,.163,28)
        box(s*.542,-.127,2.384,.119,.414,.154,27)
    for i in range(11):
        rod((-.524,0,.172+i*.189),(.524,0,.172+i*.189),.034,26,8)
    rod((-.548,-.269,2.384),(.548,-.269,2.384),.044,18,8)


items={
    ladder:("Wall bars","training rungs",(1.212,2.47,.249),(-3.48,1.866,0,0)),
    trolley:("Mat trolley","stacked pads",(2.214,1.033,1.13),(0,1.866,0,0)),
    podium:("Awards podium","three ranks",None,(3.48,1.866,0,0)),
    board:("Springboard","vault approach",(1.39,.222,.665),(-3.48,-1.866,0,0)),
    chalk:("Chalk basin","powder stand",(.623,1.063,.623),(0,-1.866,0,0)),
    landing:("Landing block","foam riser",(1.835,.884,1.212),(3.48,-1.866,0,0)),
}
proxies={"podium":[proxy((i-1)*.962,h/2,0,.956,h,.856) for i,h in enumerate([.474,.704,.353])]}
route=[(-4,0),(4,0)]
