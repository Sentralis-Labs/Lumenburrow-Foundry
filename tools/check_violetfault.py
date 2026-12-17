from source.violetfault import arch
from source.mesh import faces
arch()
for f,c in faces:
    if min(v[0] for v in f)<.75 and max(v[0] for v in f)>-.75:
        assert min(v[2] for v in f)>2.04
print("Clear center corridor at least 1.5 m wide and 2.04 m high")
