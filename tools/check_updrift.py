from source.updrift import deck,items,platform,wicket
from source.mesh import faces
platform()
assert any(all(p[2]==deck for p in pts) and max(p[0] for p in pts)==1.5 for pts,c in faces)
assert [p[0] for p in items[platform][-1]]==[-3,0,3]
assert items[wicket][-1][2]==deck
print("Level 9 m boarding deck at 480 mm matches the Snowcarrier ramp.")
