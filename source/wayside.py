"""Wayside Rest review models. Author in meters with Z up."""
from math import cos, sin, tau
from .mesh import box, loft, pot, rod

SIDES = (-1, 1)


def hitching_rail():
    for i in SIDES:
        x = i * .89
        box(x, 0, .5, .16, .17, 1, 1)
        box(x, 0, .1, .22, .22, .2, 6)
        box(x, 0, .96, .19, .2, .08, 5)
        pot(x, 0, 1, [(0, .108), (.10, .04)], 3, 4)
        box(i*.53, 0, .79, .075, .186, .2, 6)
        rod((i*.53, -.06, .79), (i*.53, -.115, .79), .037, 15, 6)
        points = [(i*.53 + .08*cos(tau*j/8), -.11, .71 + .08*sin(tau*j/8))
                  for j in range(8)]
        for j, point in enumerate(points):
            rod(points[j-1], point, .015, 7)
    box(0, 0, .79, 2, .16, .18, 2)


def direction_post():
    box(0, 0, 1.1, .15, .13, 2.2, 1)
    box(0, 0, .19, .22, .22, .38, 6)
    pot(0, 0, 2.2, [(0, .10), (.08, .115), (.20, .018)], 15, 6)
    for i, h, color in [(1, 1.92, 11), (-1, 1.51, 2)]:
        # A separate triangular tip avoids concave polygon fan artifacts.
        box(i*(.025 if i==1 else .125), -.084, h, 1.01 if i==1 else .81, .06, .30, color)
        loft([[(.53*i, y, h-.15), (.53*i, y, h+.15), (.70*i, y, h)][::i]
              for y in [-.114, -.054]], color)
        for j in SIDES:
            rod((.28*i, -.119, h+.075*j), (.39*i, -.119, h), .02, 8)
        rod((0, -.09, h), (0, -.14, h), .032, 15, 6)


def water_trough():
    box(0, 0, .12, 1.98, .88, .24, 6)
    box(0, 0, .35, 1.82, .71, .26, 12)
    for i in SIDES:
        box(.946*i, 0, .4, .12, .92, .46, 7)
        for j in range(5):
            box((j-2)*.354, i*.40, .4, .35, .12, .46, 6+j%2)
        box(0, i*.4, .625, 1.77, .15, .07, 7)
        box(1.075*i, 0, 1.08, .13, .16, 2.16, 1)
        box(1.075*i, 0, .16, .17, .2, .32, 5)
        rod((1.075*i, 0, 1.6), (.66*i, 0, 2.04), .066, 2)
        for j in range(8):
            x = (j-3.5)*.30
            loft([[(x+a,b*i,z+h) for a,b,z in
                   [(-.15,0,2.36),(.15,0,2.36),(.15,.60,2),(-.15,.60,2)]][::i]
                  for h in [0,.07]], 11 if j%3 else 12)
        box(0, i*.56, 2, 2.4, .08, .12, 2)
        rod((1.075*i, 0, 1.72), (1.075*i, .55, 2), .059, 3)
        rod((1.075*i, 0, 1.72), (1.075*i, -.55, 2), .059, 3)
    box(0, 0, 2.04, 2.3, .14, .13, 2)
    box(0, 0, 2.425, 2.4, .13, .15, 3)


recipes = {
    "hitching-rail": (hitching_rail, 480, "Hitching rail"),
    "direction-post": (direction_post, 420, "Wayfinding post"),
    "water-trough": (water_trough, 1450, "Sheltered trough"),
}

layout = {
    "hitching-rail": [(-1.5, 0, 0, 90), (-1.5, 2, 0, 90)],
    "direction-post": [(1.35, -1.65, 0, 10)],
    "water-trough": [(2, .68, 0, -90)],
    "bench": [(2.45, 2.5, 0, 0)],
    "lantern": [(2.9, 2.5, .495, 0)],
    "fir": [(-2.9, 2.9, 0, 0), (3.6, 3.36, 0, 0)],
}
