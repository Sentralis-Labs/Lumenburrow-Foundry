from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","dojo","training"]
palette.extend("202238 414259 63617c 9090a1 c1bcc4 ede5cf 601c38 a82d3c ed4b38 f0933c ffcc59 164652 236767 32aba0 7ff1c8 fff8bd".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


title="Voxel Martial Artists"
category="animal"
palette.extend("8b4f39 d27b52 eeaa70 fbc895".split())


def uniform(c,b,skin,hair,h=6):
    cell(-2,-1,h,4,3,5,c)
    cell(-2,-2,h+1,4,1,1,b)
    cell(0,-2,h+2,1,1,3,b)
    cell(-1,-3,h+1,1,1,1,b)
    cell(-2,-2,h+5,4,3,4,skin)
    cell(-2,-2,h+9,4,4,1,hair)
    cell(-2,1,h+5,4,1,4,hair)
    for x in (-2,1):cell(x,-3,h+6,1,1,1,16)


def stance(c,gap=1):
    for x in (-gap-2,gap):
        cell(x,-2,0,2,4,1,34)
        cell(x,0,1,2,2,3,c)
        cell(min(-2,x) if x<0 else 0,0,4,2+gap,2,2,c)


def bow():
    stance(21,0)
    uniform(21,16,34,17)
    for x in (-3,2):
        cell(x,-1,8,1,3,3,21)
        cell(x,-2,6,1,2,2,34)


def block():
    stance(28,2)
    uniform(28,26,32,16)
    cell(-5,-1,9,3,2,2,28)
    cell(-5,-1,11,2,2,3,28)
    cell(-5,-1,14,2,2,2,32)
    cell(2,0,8,2,2,3,28)
    cell(2,-2,8,2,2,2,32)


def crane():
    uniform(21,23,35,22)
    cell(-2,-2,0,2,4,1,35)
    cell(-2,0,1,2,2,5,21)
    cell(2,0,6,2,2,2,21)
    cell(2,0,4,2,2,2,21)
    cell(1,-1,3,3,3,1,35)
    for x in (-6,2):
        cell(x,-1,9,4,2,2,21)
        cell(-7 if x<0 else 6,-1,10,1,2,2,35)


def kick():
    uniform(17,24,33,16)
    cell(-2,-2,0,2,4,1,33)
    cell(-2,0,1,2,2,5,17)
    cell(0,0,5,5,2,1,17)
    cell(2,0,6,3,2,1,17)
    cell(4,0,7,3,2,2,17)
    cell(7,0,7,1,2,3,33)
    for x in (-4,2):
        cell(x,-1,9,2,2,2,17)
        cell(x,-3,10,2,2,2,33)


def guard():
    stance(21,2)
    uniform(21,28,34,17)
    for x in (-4,2):
        cell(x,-1,8,2,2,3,21)
        cell(x,-3,10,2,2,3,34)
    cell(-1,1,16,2,2,1,17)


def stretch():
    stance(29,1)
    uniform(29,16,35,18)
    for x in (-4,2):
        cell(x,0,9,2,2,6,29)
        cell(x,0,15,2,2,2,35)
    cell(-3,0,17,6,2,1,35)


items={
    bow:("Attention stance","attention",(.539,1.976,.416),(-2.141,1.572,0,0)),
    block:("High block","block",(.811,1.968,.427),(0,1.572,0,0)),
    crane:("Crane balance","crane",(.617,1.962,.426),(2.141,1.572,0,0)),
    kick:("Side kick","kick",(.634,1.957,.431),(-2.141,-1.572,0,0)),
    guard:("Closed guard","guard",(.902,2.045,.498),(0,-1.572,0,0)),
    stretch:("Overhead stretch","stretch",(.769,2.187,.457),(2.141,-1.572,0,0)),
}
route=[(-3.655,0),(3.655,0)]
