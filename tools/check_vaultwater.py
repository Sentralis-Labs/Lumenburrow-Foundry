"""Verify span, ruined end, support and channel spill lip."""
from source.vaultwater import span,pier,lip,ruin,items
from source.mesh import faces

def span_data(fn):
    x,y,z,yaw=items[fn][3]
    assert not yaw
    faces.clear()
    fn()
    points=[(x+a,y+b,z+c,col) for pts,col in faces for a,b,c in pts]
    return min(p[0] for p in points),max(p[0] for p in points),max((p[2] for p in points if p[3] in (24,25)),default=0)

end=span_data(ruin)[1]
for fn in (span,pier,lip):
    start,stop,surface=span_data(fn)
    assert abs(start-end)<1e-5 and abs(surface-3.931)<1e-5
    end=stop
print("Measured channel seams and continuous water level")
