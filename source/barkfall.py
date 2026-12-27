"""Small fallen bark fragments, insect runs and exposed cambium."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "vegetation"
theme = ["forest","decay","habitat"]
D, H, R, C, O, M, W, F, S, T, I, K = range(len(palette),len(palette)+12)
palette.extend("2c1d23 523035 853d31 b55835 d97d3f e8a254 f2ce91 113832 236554 45846b 78b693 b8c767".split())
sides = (-1,1)

title = "Bark Fragments and Insect Galleries"


def cut(x,y,u,v,z=.298):
    rod((x,y,z),(u,v,z),.042,H,4)


def plate(w,d,h,c):
    outline=[(-.833,-1),(.73,-.85),(1,.36),(.471,.943),(-.644,.824),(-1,.168)]
    loft([[(x*w*r,y*d*r,z) for x,y in outline] for z,r in [(0,1),(h,.919)]],c)


def star():
    # Six brood tunnels converge at a common bore.
    pot(0,0,0,[(0,.624),(.166,.736)],D,8)
    pot(0,0,.144,[(0,.643),(.14,.584)],O,8)
    pot(0,0,.261,[(0,.133),(.071,.126)],D,7)
    for i in range(6):
        a=i*pi/3
        x,y=.336*cos(a),.336*sin(a)
        cut(0,0,x,y)
        cut(x,y,.492*cos(a+.268),.492*sin(a+.268))
        pot(.495*cos(a+.27),.495*sin(a+.27),.267,[(0,.047),(.061,.041)],D,3)


def hatch():
    # Paired larval tunnels depart from a long central gallery.
    plate(1.17,.814,.216,D)
    box(0,0,.207,1.783,.782,.186,M)
    cut(-.784,.011,.79,.011)
    for i in range(6):
        x=(i-2.5)*.234
        for s in sides:
            cut(x,0,x+.111,.298*s)
    pot(-.759,0,.274,[(0,.101),(.073,.072)],H,6)


def bend():
    # A winding gallery widens towards the exit.
    for i in range(3):
        y=(i-1)*.372
        box(.126*i,y,.088,1.781-.13*i,.397,.176,H if i%2 else D)
    box(.096,0,.19,1.406,.982,.138,O)
    pts=[(-.492,.298),(.483,.298),(.611,.162),(.481,.054),(-.365,.054),
         (-.49,-.122),(-.371,-.286),(.448,-.286)]
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        rod((*a,.267),(*b,.267),.031+.006*i,D,5)
    for i in range(5):
        pot(.399+i*.094,-.291+.037*sin(i*2),.137 if i>3 else .246,[(0,.074),(.118,.044)],M,4)


def holes():
    # Repeated exit holes across a standing shell.
    for i in range(4):
        x=(i-1.5)*.306
        y=.104*abs(i-1.5)
        h=[.84,1.126,.912,.723][i]
        loft([[(x+u*r,y+v*.211,z) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for z,r in [(0,.209),(h,.129)]],R if i%2 else H)
        for j in range(1+i%2):
            z=.291+.135*sin(i*2)+.379*j
            rod((x,y-.19,z),(x,y-.236,z),.098,O,6)
            rod((x,y-.227,z),(x,y-.244,z),.073,D,6)


def curl():
    # A spiral of thin birch bark peeling away from a mossy chip.
    plate(.706,.547,.119,H)
    for i in range(16):
        def seam(j):
            a=j*.313-1.396
            r=.528-j*.019
            return [((r+.027*u)*cos(a),v*.441,.555+(r+.027*u)*sin(a))
                    for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
        loft([seam(i),seam(i+1)],W if i%4 else M)
    pot(-.432,-.204,.102,[(0,.201),(.134,.169)],S,6)


def splinters():
    # Uneven shards hinged at a single fracture.
    plate(.463,.617,.211,D)
    for i in range(6):
        x=.906*(-1)**i
        y=(i-2.5)*.173
        h=.672+.36*sin(1.61*i)
        loft([[(u+r*a,y+r*b,z) for a,b in [(-1,-.43),(1,-.3),(.41,.642)]]
              for u,r,z in [(0,.113,.114),(x*.5,.213,(h+.114)*.5),(x,.061,h)]],R if i%2 else C)
        rod((0,y,.149),(x*.747,y,h*.773),.023,M)


def burl():
    plate(.797,.61,.182,D)
    for x,y,z,r in [(-.234,.039,.112,.439),(.246,-.166,.111,.377),(.306,.268,.082,.31)]:
        pot(x,y,z,[(0,r*.75),(.214,r),(.423,r*.617)],R,7)
        pot(x,y,z+.394,[(0,r*.561),(.068,r*.51)],M,7)
        pot(x,y,z+.447,[(0,r*.315),(.043,r*.266)],H,6)


def fringe():
    # Bark flap lifting away from moss and pale underbark.
    box(0,.136,.474,1.354,.299,.948,H)
    box(0,-.041,.448,1.246,.084,.81,C)
    for i in range(5):
        x=(i-2)*.246
        y=-.249-.116*cos(2*i)
        h=.763+.267*sin(4*i)
        loft([[(x+a*r,u+b*.06,z) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
              for z,u,r in [(.064,-.102,.136),((.064+h)*.5,(y-.102)*.5,.138),(h,y,.121)]],D if i%2 else R)
    for i in range(4):
        x=(i-1.5)*.309
        pot(x,.12,.909,[(0,.221),(.186,.134)],S if i%2 else T,5)
        rod((x,.079,.988),(x,-.126,.608),.074,I)


items = {
    star: ("Radial brood chamber","beetle",None,(-3.6,1.42,0,0)),
    hatch: ("Herringbone gallery","tunnels",None,(-1.2,1.42,0,0)),
    bend: ("Winding frass trail","gallery",None,(1.2,1.42,0,0)),
    holes: ("Borer exit shell","beetle holes",None,(3.6,1.42,0,0)),
    curl: ("Birch bark curl","spiral",None,(-3.6,-1.42,0,0)),
    splinters: ("Split bark fan","fracture",None,(-1.2,-1.42,0,0)),
    burl: ("Weathered burl chip","rings",None,(1.2,-1.42,0,0)),
    fringe: ("Moss backed bark flaps","peeling",None,(3.6,-1.42,0,0)),
}
route = [(-4.8,0),(4.8,0)]
