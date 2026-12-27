"""Timber Shop Service Counters, authored in meters with Z up."""
from source.collision import box as proxy
from source.mesh import box, loft, palette, pot, rod

palette.extend("472926 704027 97552d bc743b e4ab61 f5dfb4 343743 54606a b87827 ffcb66 255557 43837b a74739 7d3032".split())
title = "Timber Shop Service Counters"
theme = ["medieval", "shop", "oak", "market"]
category = "furniture"


def frame():
    # The posts share a 1.728 m clear span, including at the plinth.
    for side in (-1, 1):
        x = side*.932
        box(x, 0, 1.3, .136, .213, 2.6, 17)
        for z in (.126, 2.207):
            box(x, 0, z, .135, .291, .216, 16)
            rod((x,-.134,z), (x,-.171,z), .036, 24, 8)
        box(x, -.114, 1.127, .063, .036, 1.734, 18)
    box(0, 0, 2.409, 1.761, .156, .285, 21)
    box(0, 0, 2.535, 1.754, .235, .13, 17)
    box(0, 0, 2.221, 1.774, .246, .142, 18)
    for x in (-.608, 0, .608):
        box(x, -.086, 2.384, .069, .064, .196, 17)


def canopy():
    frame()
    # A rigid leaf held above the counter on a pair of stay rods.
    for i in range(8):
        box((i-3.5)*.211, -.523, 2.139, .207, .943, .071, 18 if i%2 else 19)
    box(0, -.954, 2.105, 1.714, .129, .112, 17)
    for side in (-1,1):
        box(side*.687, -.522, 2.083, .083, .925, .081, 16)
        rod((side*.925,-.104,2.431),(side*.689,-.883,2.158),.027,22,6)
        box(side*.93,-.118,2.433,.092,.081,.115,22)
        box(side*.694,-.982,2.103,.139,.094,.139,24)


def folding():
    frame()
    # Each leaf follows its own folded line in plan.
    for side in (-1,1):
        for i in range(4):
            a = side*(.865-i*.102)
            b = side*(.865-(i+1)*.102)
            y0, y1 = ((0,-.417) if i%2==0 else (-.417,0))
            x0,y0,x1,y1 = ((a,y0,b,y1) if side<0 else (b,y1,a,y0))
            # CCW strip for a solid, outward-facing folded panel.
            if y0 < y1:
                x0,x1,y0,y1 = x1,x0,y1,y0
            for z, top, width, color in [(1.011,2.157,.046,26+i%2),
                                        (1.1,1.166,.061,17),(1.922,1.988,.061,17)]:
                loft([[(x0-width/2,y0,h),(x1-width/2,y1,h),
                       (x1+width/2,y1,h),(x0+width/2,y0,h)] for h in (z,top)],color)
            pot(b, -.417 if i%2==0 else 0, 1.012, [(0,.031),(1.14,.031)],24,6)


def grille():
    frame()
    # Keep the rectangular coin opening clear above the sill.
    for side in (-1,1):
        box(side*.573, 0, 1.011, .607, .155, .095, 17)
        for i in range(4):
            x = side*(.289+.157*i)
            box(x, 0, 1.588, .041, .057, 1.14, 22)
            for z in (1.376,1.906):
                box(x, -.038, z, .068, .072, .07, 24)
    for z in (1.376,1.906):
        box(0, 0, z, 1.754, .064, .046, 22)
    for x in (-.139,0,.139):
        box(x, 0, 1.751, .036, .057, .817, 22)
    box(0, -.014, 1.322, .663, .098, .086, 18)
    for x in (-.285,.285):
        box(x, -.021, 1.172, .071, .105, .302, 18)


def roller():
    frame()
    rod((-.893,-.17,2.186),(.893,-.17,2.186),.141,17,12)
    for side in (-1,1):
        box(side*.813,-.087,1.61,.117,.153,1.152,22)
        box(side*.805,-.164,2.169,.124,.346,.301,16)
    for i in range(5):
        box(0,-.125,2.061-i*.097,1.572,.067,.093,28 if i%2==0 else 29)
    box(0,-.127,1.574,1.637,.125,.094,17)
    for x in (-.126,.126):
        box(x,-.19,1.549,.038,.097,.081,24)
    box(0,-.242,1.521,.281,.039,.043,24)
    rod((.811,-.238,2.122),(.811,-.238,1.217),.017,20,6)
    pot(.811,-.238,1.13,[(0,.061),(.111,.04)],24,8)


def till():
    box(0,0,.455,1.569,.641,.847,17)
    box(0,0,.063,1.674,.72,.126,16)
    box(0,0,.909,1.728,.811,.102,19)
    for i in range(3):
        for j in range(2):
            x = (i-1)*.502
            z = .324+j*.341
            box(x,-.334,z,.47,.076,.302,18)
            box(x,-.374,z,.347,.039,.189,27)
            rod((x,-.378,z),(x,-.441,z),.046,24,8)
    box(0,-.417,.904,.409,.063,.089,22)
    box(0,-.449,.904,.298,.018,.026,25)


def parcel():
    for x in (-.739,.739):
        for y in (-.236,.236):
            box(x,y,.444,.109,.123,.888,17)
            box(x,y,.093,.152,.161,.186,16)
    box(0,0,.283,1.563,.593,.074,18)
    box(0,0,.781,1.65,.667,.116,17)
    for side in (-1,1):
        box(0,side*.329,.87,1.728,.093,.18,18)
        rod((side*.689,-.192,.343),(side*.256,-.192,.768),.054,19)
    for i in range(9):
        x = (i-4)*.18
        rod((x,-.317,.88),(x,.317,.88),.079,23 if i%2 else 20,10)


def bins():
    box(0,0,.082,1.604,.667,.164,16)
    box(0,0,.501,1.528,.627,.725,18)
    box(0,0,.909,1.728,.746,.102,19)
    for x in (-.509,0,.509):
        box(x,-.329,.298,.465,.089,.205,17)
        for side in (-1,1):
            box(x+side*.217,-.407,.481,.043,.259,.409,16)
        box(x,-.428,.381,.428,.214,.062,20)
        box(x,-.493,.44,.459,.089,.204,19)
        box(x,-.541,.437,.19,.029,.098,21)
        for i in range(2):
            pot(x+(i-.5)*.168,-.404,.404,[(0,.073),(.117,.072),(.182,.048)], [23,28,24][round(x/.509)+1],6)


def ledger():
    # A writing slope, book ledge and open knee space.
    for x in (-.708,.708):
        box(x,0,.391,.108,.593,.782,17)
        box(x,0,.065,.171,.771,.13,16)
        rod((x,-.241,.521),(x,-.397,.741),.049,19)
    box(0,.191,.279,1.414,.087,.111,18)
    box(0,0,.73,1.728,.821,.086,18)
    loft([[(x,-.388,.759),(x,.382,.759),(x,.382,.96),(x,-.388,.799)]
          for x in (-.707,.707)], 17)
    for x in (-.763,.763):
        box(x,.014,.824,.135,.76,.117,19)
        pot(x,.194,.875,[(0,.059),(.069,.059)],22,8)
    box(0,-.372,.814,1.436,.056,.076,24)
    box(0,.342,.926,1.427,.052,.058,19)


walls = (canopy, folding, grille, roller)
counters = (till, parcel, bins, ledger)
categories = {fn.__name__: "structure" for fn in walls}
# Local Godot XYZ, meters. The counter origin mates to the wall's receiver.
sockets = {
    fn.__name__: {"left": (-1,0,0), "right": (1,0,0),
                  "beam_left": (-1,2.6,0), "beam_right": (1,2.6,0),
                  "receiver": (0,0,.128)}
    for fn in walls
}
sockets.update({fn.__name__: {"mount": (0,0,0), "top_limit": (0,.96,0)} for fn in counters})

items = {
    canopy: ("Stay-braced canopy hatch", "shutter raised stay", None, (-3,0,0,0)),
    folding: ("Concertina shutters", "hinged leaves shutter", None, (-1,0,0,0)),
    grille: ("Coin exchange grille", "bars pay window", None, (1,0,0,0)),
    roller: ("Slatted roller hatch", "rolling shutter pull", None, (3,0,0,0)),
    bins: ("Dry goods scoop bins", "scoop bulk grain", (1.604,.96,.757), (-3,-.128,0,0)),
    parcel: ("Parcel roller counter", "shipment conveyor", (1.638,.96,.675), (-1,-.128,0,0)),
    till: ("Money drawer counter", "drawer cash slot", (1.674,.96,.752), (1,-.128,0,0)),
    ledger: ("Sloping ledger desk", "writing slope ink", (1.708,.96,.751), (3,-.128,0,0)),
}
proxies = {fn.__name__: [
    proxy(-.932,1.3,0,.136,2.6,.226), proxy(.932,1.3,0,.136,2.6,.226),
    proxy(0,2.375,0,1.728,.45,.226)] for fn in walls}
proxies["canopy"].append(proxy(0,2.125,.56,1.714,.1,.906))
proxies["folding"].extend(proxy(x,1.58,.21,.432,1.138,.454) for x in (-.648,.648))
proxies["grille"].append(proxy(0,1.743,0,1.728,.814,.1))
proxies["roller"].append(proxy(0,1.847,.125,1.641,.62,.127))
route = [(-4.43,1.64),(4.43,1.64)]
