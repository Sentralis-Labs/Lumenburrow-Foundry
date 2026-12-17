from source.bluebreak import service,back,apron,runout,items,net
from source.mesh import faces
for m,bounds in [(service,(0,6.4)),(back,(6.4,11.885)),(runout,(11.885,18)),(apron,(-11.885,11.885))]:
    faces.clear()
    m()
    ys=[v[1] for f,c in faces for v in f]
    slots=items[m][-1][:4 if m==apron else 1]
    assert abs(min(ys)+slots[0][1]-bounds[0])<1e-6
    assert abs(max(ys)+slots[-1][1]-bounds[1])<1e-6
    if m in (service,back):
        xs=[round(abs(v[0]),4) for f,c in faces if c==24 for v in f]
        assert 4.09 in xs and 5.485 in xs
print("Continuous court from net to runback with aligned singles and doubles")
