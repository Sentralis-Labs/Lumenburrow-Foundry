"""Voxel Rune Decoding Equipment. Inert Eye, Arrow and Trident puzzle props."""
from source.collision import box as proxy
from source.mesh import box,palette
theme=["voxel","fantasy","dungeon"]
category="structure"
palette.extend("191932 252347 403965 554e76 716487 9b8294 34515f 32747b 43aaa0 8de7c1 fff0b3 e9b45c b96343 904049 622e49 f28867".split())


def cell(x,y,z,w,d,h,c):
    box((2*x+w)/16,(2*y+d)/16,(2*z+h)/16,w/8,d/8,h/8,c)


# Five-cell sigils shared with the companion pixel set.
signs=["01110 10001 10101 10001 01110","00100 01110 10101 00100 00100","10101 10101 11111 00100 00100"]


def sigil(x,y,z,i):
    cell(x-3,y,z-3,7,1,7,16)
    for row,pattern in enumerate(signs[i].split()):
        for col,mark in enumerate(pattern):
            if mark=="1": cell(x-2+col,y-1,z+2-row,1,1,1,[25,27,31][i])

title="Voxel Rune Decoding Equipment"
category="furniture"


def reader():
    cell(-6,-4,0,12,8,1,17)
    for x in (-5,2):
        cell(x,-3,1,3,6,7,19)
        cell(x,-4,3,3,1,2,23)
    cell(-6,-4,8,12,8,2,18)
    cell(-5,1,10,10,2,8,22)
    sigil(0,0,14,0)
    for x in (-4,-1,2):
        cell(x,-3,10,2,2,1,27)


def key():
    cell(-5,-3,0,10,6,2,18)
    cell(-4,-2,2,8,4,1,27)
    cell(-1,-1,3,2,2,8,20)
    cell(1,-1,4,2,2,1,28)
    cell(1,-1,7,3,2,1,28)
    sigil(0,-1,14,1)


def drum():
    cell(-5,-4,0,10,8,2,17)
    cell(-4,-3,2,8,6,1,20)
    for s in (-5,4):
        cell(s,-2,2,1,4,7,27)
    cell(-4,-2,4,8,4,1,19)
    cell(-4,-2,10,8,4,1,19)
    cell(-4,-3,5,8,6,5,22)
    sigil(0,-4,7,2)
    cell(-2,0,11,4,2,1,16)
    cell(-1,0,12,2,2,1,31)
    cell(5,-1,6,2,2,2,28)
    cell(7,-1,6,1,2,4,27)
    cell(8,-1,9,2,2,1,18)


def press():
    cell(-6,-4,0,12,8,2,18)
    for x in (-5,3):
        cell(x,0,2,2,3,10,20)
        cell(x,-1,3,2,1,1,27)
    cell(-6,-1,12,12,5,2,17)
    cell(-1,-1,7,2,2,5,27)
    cell(-1,-1,14,2,2,2,27)
    cell(-5,-1,16,10,2,1,22)
    for x in (-5,4):
        cell(x,-1,17,1,2,2,25)
    cell(-2,-2,6,4,4,1,23)
    cell(-3,-3,2,6,5,1,16)
    cell(-2,-2,3,4,4,1,26)


def tray():
    cell(-8,-3,0,16,6,2,18)
    for x in (-7,5):
        cell(x,-3,2,2,6,3,27)
    for i,x in enumerate((-5,-1,3)):
        cell(x,-2,2,2,4,2,22)
        cell(x,-1,4,2,2,i+2,[25,27,31][i])
        cell(x,-4,1,2,1,1,[25,27,31][i])


def lectern():
    cell(-4,-3,0,8,6,1,17)
    cell(-3,-2,1,6,4,2,23)
    cell(-2,-1,3,4,2,5,19)
    cell(-3,-2,8,6,4,1,27)
    cell(-6,-4,9,12,8,1,16)
    for x in (-6,1):
        cell(x,-3,10,5,6,1,26)
        for j in range(3):
            cell(x+1,2*j-2,11,2+j%2,1,1,18)
    cell(-1,-4,10,2,8,1,29)
    cell(0,-5,7,1,1,4,29)


items={
    reader:("Eye reader","three input keys",(1.5,2.25,1),(-2.49,1.851,.25,0)),
    key:("Arrow key","fork bit",(1.25,2.25,.75),(2.313,1.866,.25,0)),
    drum:("Trident dial","hand crank",(1.25,1.62,1.14),(-2.913,.125,.25,0)),
    press:("Seal press","twin handles",(1.5,2.375,1),(2.745,0,.25,0)),
    tray:("Sequence tray","three crystals",(2,1,.75),(-2.483,-1.816,.25,0)),
    lectern:("Cipher lexicon","open guide",(1.5,1.5,1),(2.541,-1.713,.25,0)),
}
route_height=1.177
route=[(0,5.213),(0,-2.048)]
