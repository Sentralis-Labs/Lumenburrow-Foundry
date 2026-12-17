from source.paddygold import pond,items,rice
from source.mesh import faces
pond()
def edge(y):
    return {(x,h) for pts,_ in faces for x,b,h in pts if abs(b-y)<1e-5}
assert edge(-1)==edge(1)
a,b=items[pond][-1]
assert b[1]-a[1]==2
for x,y,z,_ in items[rice][-1]:
    assert abs(x-a[0])<1.328 and abs(y)<2 and z==.237
assert any(abs(h-.237)<1e-6 for _,h in edge(1))
print("Paired terrace water levels and mature rice origins verified.")
