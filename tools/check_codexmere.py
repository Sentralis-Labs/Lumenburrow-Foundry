"""Check the top surfaces along the elbow and full-width proxy joints."""
from source.codexmere import stair,turn,gallery,items,proxies
from source.mesh import faces
def surface(fn,x,y,top):
    faces.clear()
    fn()
    for pts,_ in faces:
        if all(abs(p[2]-top)<1e-6 for p in pts):
            if min(p[0] for p in pts)<x<max(p[0] for p in pts) and min(p[1] for p in pts)<y<max(p[1] for p in pts):
                return
    raise ValueError(fn.__name__)
cursor=-3.85
h=0
for step in proxies["stair"]:
    w,t,d=step["size"]
    y=items[stair][3][1]-step["center"][2]
    assert w>=1.6 and abs(y-d/2-cursor)<1e-6 and abs(t-h-.15)<1e-6
    surface(stair,0,y+2.375,t)
    cursor=y+d/2
    h=t
x,y,_,_=items[turn][3]
a,b,c=proxies['turn'][0]['size']
assert abs(y-c/2-cursor)<1e-6 and abs(b-h)<1e-6
assert abs(x+a/2-(items[gallery][3][0]-items[gallery][2][0]/2))<1e-6
assert b==items[gallery][2][1] and y==items[gallery][3][1]
for i in range(4):
    surface(turn,.08,i*.4-.6,h)
    surface(turn,i*.4-.6,.08,h)
    surface(gallery,i*.6-.9,.08,h)
print("Ten 15 cm rises and 12 landing samples passed")
