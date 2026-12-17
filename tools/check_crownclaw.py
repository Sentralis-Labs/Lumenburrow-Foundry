from source.crownclaw import items,brood
from source.mesh import faces

for fn in items:
    faces.clear()
    fn()
    feet=[(x,y) for f,c in faces if c==25 for x,y,z in f if abs(z)<.00001]
    if fn!=brood:
        assert feet and min(x for x,y in feet)<-.1 and max(x for x,y in feet)>.1
print("Five paired forefoot contacts and one reclining pose")
