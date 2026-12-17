"""Campquill. Pavilion and field furniture."""
title="Campquill   /   Campaign service"
from source.mesh import pot,box,rod,palette,loft
from source.collision import box as proxy
from math import sin,cos,pi
palette.extend("2a2331 45303a 57312e 824431 ac633a d79553 f6c67a 343540 62616a 949092 b73936 741f37".split())
category="structure"
theme=["medieval","fantasy"]


def canopy(w,d,h,c):
    for s in [-1,1]:
        for t in [-1,1]:
            box(w*s,d*t,h/2,.108,.108,h,19)
    loft([[(i*u,j*v,z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
          for u,v,z in [(w+.175,d+.175,h-.113),(w+.175,d+.175,h),(.148,d*.74,h+.626)]],c)
    for s in [-1,1]:
        box(s*(w+.169),0,h-.134,.063,2*d+.367,.16,22)
        box(0,s*(d+.17),h-.128,2*w+.34,.044,.104,21)


def command():
    canopy(1.42,1.082,2.446,27)
    for s in [-1,1]:
        box(.655*s,0,.428,.153,.721,.856,18)
    box(0,0,.847,1.739,.946,.113,20)
    box(0,0,.911,1.333,.746,.019,8)
    for i in range(5):
        x=(i-2)*.264
        y=.181*sin(i*2)
        pot(x,y,.913,[(0,.077),(.162,.036)],11 if i%2 else 26,5)
    for s in [-1,1]:
        rod((s*.62,-.381,.963),(s*.62,.381,.963),.065,22,8)


def standard():
    pot(0,0,0,[(0,.466),(.232,.244)],23,8)
    rod((0,0,.116),(0,0,2.937),.079,19,8)
    pot(0,0,2.901,[(0,.136),(.294,.018)],22,6)
    for j in range(3):
        s=(-1)**j
        z=2.601-j*.661
        rod((0,0,z),(s*1.05,0,z),.043,21)
        box(s*.532,0,z-.201,.903,.054,.401,26+j%2)
        for t in [-1,1]:
            box(s*.532+t*.236,0,z-.416,.347,.057,.17,26+j%2)
        box(s*.532,-.039,z-.206,.254,.024,.169,22)


def chair():
    for s in [-1,1]:
        for t in [-1,1]:
            box(s*.391,t*.313,.039,.133,.147,.078,18)
            rod((s*.391,t*.313,.055),(s*.391,-t*.313,.628),.061,19)
        box(s*.383,.283,.88,.081,.095,.877,20)
        rod((.323*s,0,.34),(.44*s,0,.34),.074,25,8)
    box(0,0,.59,.751,.694,.085,27)
    box(0,.282,1.131,.738,.07,.276,26)
    box(0,.239,1.131,.194,.034,.151,22)


def sledge():
    for s in [-1,1]:
        box(s*.531,0,.091,.136,1.813,.182,18)
        rod((s*.531,-.816,.093),(s*.531,-1.221,.481),.097,19)
    box(0,0,.213,1.281,1.747,.103,20)
    for j in range(4):
        box(.309,.01,.32+j*.122,.474,1.491,.117,19+j%2)
    for j in range(3):
        y=.472-j*.48
        box(-.276,y,.417,.532,.35,.341,18)
        box(-.276,y,.578,.576,.365,.083,23)
        box(-.276,y-.188,.487,.107,.056,.116,21)


def stores():
    canopy(1.083,.686,2.241,21)
    for j in range(3):
        x=(j-1)*.593
        box(x,.007,.336,.548,.873,.672,18+j%2)
        box(x,.007,.678,.569,.916,.091,20)
        for s in [-1,1]:
            box(x+s*.157,.007,.372,.057,.927,.743,23)
    for j in range(2):
        rod((-.883,j*.401-.201,.932),(.881,j*.401-.201,.932),.214,27-j%2,9)


def tubs():
    for x,y,h in [(-.407,.236,.763),(.404,.188,.621),(-.015,-.399,.427)]:
        pot(x,y,0,[(0,.286),(h,.378)],19,10)
        for z,r in [(.043,.327),(h-.116,.392)]:
            pot(x,y,z,[(0,r),(.068,r)],23,10)
        pot(x,y,h-.011,[(0,.346),(.052,.293)],21,10)
        for j in range(7):
            a=j*pi*2/7
            pot(x+.222*cos(a),y+.222*sin(a),h+.014,[(0,.106),(.098,.062)],22,5)


items={
    command:("Map pavilion","planning tent",None,(-3.791,2.381,0,0)),
    standard:("Pennant tree","camp flags",(.57,2.931,.56),(.228,2.343,0,0)),
    stores:("Supply awning","blankets crates",None,(3.651,2.294,0,0)),
    chair:("Courier seat","folding stool",(.809,.889,.662),(-3.588,-2.172,0,0)),
    sledge:("Repair sledge","spares planks",(1.213,.702,1.762),(-.018,-2.163,0,0)),
    tubs:("Ration tubs","grain stores",(1.312,.59,1.211),(3.685,-2.216,0,0)),
}
proxies={
    "command":[proxy(s*1.42,1.22,t*1.082,.129,2.44,.13) for s in [-1,1] for t in [-1,1]]+[proxy(0,.451,0,1.733,.902,.935)],
    "stores":[proxy(s*1.083,1.12,t*.686,.133,2.24,.132) for s in [-1,1] for t in [-1,1]]+[proxy(0,.545,0,1.747,1.09,.893)],
}
route=[(-5,0),(5,0)]
