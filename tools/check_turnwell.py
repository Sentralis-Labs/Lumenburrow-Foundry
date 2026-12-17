"""Dry assembly check for the waterfall outlet."""
from source.turnwell import flume,basin,items
from source.mesh import faces
flume()
outlet=max(p[0] for pts,c in faces if c==24 for p in pts)+items[flume][3][0]
h=max(p[2] for pts,c in faces if c==24 for p in pts)
faces.clear()
basin()
water=[p for pts,c in faces if c==24 for p in pts]
x=outlet-items[basin][3][0]
assert min(p[0] for p in water)<x<max(p[0] for p in water)
assert items[flume][3][1]==items[basin][3][1]
assert h-max(p[2] for p in water)>1
print("Flume outlet over basin, water drop greater than 1 m")
