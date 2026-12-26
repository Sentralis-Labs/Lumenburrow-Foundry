from source.mesh import box,rod,loft,pot,palette
from math import sin,cos,pi
palette.extend("161229 28234b 433681 6c51b1 9b78d2 ebb4ed 16638b 16aec5 55eeee 9effed fce6b7 ffba5a fa686a e1397a 8d255a 595879".split())
theme=["retro","ice","skating"]


def globe(x,y,z,r,c,n=8):
    pot(x,y,z-r,[(0,r*.23),(.433*r,r*.829),(r,r),(r*1.673,r*.748),(2*r,r*.241)],c,n)


title="Retro Figure Skating Arena"
category="structure"


def ice():
    box(0,0,.08,3.2,3.2,.16,22)
    box(0,0,.173,3.2,3.2,.045,25)
    for j in (-1,1):
        box(0,j*1.414,.195,3.2,.053,.012,23)
    pot(0,0,.193,[(0,.879),(.013,.879)],23,16)
    pot(0,0,.204,[(0,.789),(.011,.789)],25,16)


def board():
    box(0,0,.523,3.2,.199,1.046,17)
    box(0,0,.093,3.2,.264,.186,19)
    box(0,0,1.049,3.2,.282,.101,29)
    for s in (-1,1):
        for j in range(4):
            x=s*(.231+.366*j)
            rod((x,-.106,.429),(x+s*.171,-.106,.761),.052,23+j%3,5)


def podium():
    for x,z,c in ((-1.061,.521,19),(0,.811,29),(1.061,.331,22)):
        box(x,0,z/2,1.066,1.124,z,c)
        box(x,0,z,1.067,1.135,.051,25)
        rod((x,-.537,z*.52),(x,-.609,z*.52),.137,27,8)


def light():
    pot(0,0,0,[(0,.434),(.186,.364),(.27,.121),(2.579,.112)],17,9)
    for j in range(3):
        z=1.417+j*.588
        rod((0,.217,z),(0,-.243,z),.311,18,9)
        rod((0,-.238,z),(0,-.297,z),.234,23+3*j,9)


def judges():
    for x in (-1.047,0,1.047):
        box(x,0,.461,.269,.707,.922,18)
        box(x,.154,1.113,.687,.114,.384,17)
        for j in range(4):
            box(x+.133*(j-1.5),.082,1.082+j*.015,.078,.051,.114+j*.033,24)
    box(0,0,.924,3.2,.843,.101,19)
    box(0,-.331,.526,3.2,.124,.616,22)
    box(0,-.393,.53,3.056,.071,.06,29)


def arch():
    for x in (-1.441,1.441):
        box(x,0,1.453,.318,.439,2.906,17)
        box(x,-.215,1.462,.097,.074,2.74,24)
    box(0,0,2.89,3.2,.51,.421,19)
    for j in range(9):
        rod(((j-4)*.336,-.247,2.896),((j-4)*.336,-.299,2.896),.112,23+j%3*3,5)


from source.collision import box as proxy
items={
    ice:("Circle ice panel","ice",(3.2,.202,3.2),(-3.2,2.692,0,0)),
    board:("Neon rink boards","board",(3.2,1.091,.226),(0,2.692,0,0)),
    podium:("Medal rostrum","podium",None,(3.2,2.692,0,0)),
    light:("Show light column","light",(.461,2.864,.461),(-3.2,-2.692,0,0)),
    judges:("Judging desk","desk",(3.2,1.152,.834),(0,-2.692,0,0)),
    arch:("Entrance marquee","entry",None,(3.2,-2.692,0,0)),
}
proxies={"arch":[proxy(x,1.34,0,.318,2.68,.439) for x in (-1.441,1.441)]+[proxy(0,2.89,0,3.2,.421,.51)],
         "podium":[proxy(x,h/2,0,1.06,h,1.125) for x,h in ((-1.061,.546),(0,.836),(1.061,.356))]}
route=[(-5.661,0),(5.661,0)]
