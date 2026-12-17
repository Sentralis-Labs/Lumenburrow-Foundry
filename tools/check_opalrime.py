from source.opalrime import pools,soak
from source.mesh import faces
for model,expected in [(pools,[.36,.676,1.083]),(soak,[.432])]:
    faces.clear()
    model()
    levels=[round(f[0][2],3) for f,c in faces if c==27 and len(f)==20]
    assert sorted(levels)[1::2]==expected, levels
    print(model.__name__,expected)
