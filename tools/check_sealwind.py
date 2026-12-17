from source.sealwind import items,bridge,deck,motor,rotor,courier
from source.mesh import faces
bridge()
planks=[z for f,c in faces for x,y,z in f if abs(x)>.94]
assert abs(items[bridge][3][2]+max(planks)-deck)<1e-6
assert deck==1.22
for x,y,z,a in items[motor][3]:
    assert z+2*rotor+.14 < 5.862-2.271 and abs(y)-rotor-.14>.95
print("Bellmoor 1.22 m boarding datum and rotor sweep clearance checked")
