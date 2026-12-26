"""Painted Palace Birds. Static aviary birds with contrasting feather bands."""
from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("192340 243c70 32569a 568ac1 0f525e 128483 37b69e 8bdfb5 ad5028 e89232 f7c95a fff1bc 792849 ce4460 f08e75 ebd6a6".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])


title="Painted Palace Birds"
category="animal"
theme=["painted","palace","birds"]


def feet(w,h,c=25):
    for s in (-1,1):
        box(w*s,-.042,.022,.076,.186,.044,c)
        rod((w*s,0,.021),(w*s,0,h),.024,c,6)


def head(x,y,z,r,c,length,bill=26):
    paint(x,y,z-r,[(0,.49*r),(.722*r,.978*r),(1.44*r,.893*r),(1.937*r,.437*r)],[[c],[c],[c,c+1]],9)
    for s in (-1,1):
        a=(x+s*r*.527,y-r*.58,z+.113*r)
        b=(x+s*r*.76,y-r*.816,z+.113*r)
        rod(a,b,.213*r,16,7)
        rod(b,(b[0]+s*.009,b[1]-.009,b[2]),.076*r,27,5)
    rod((x,y-.61*r,z),(x,y-r-length*.61,z-.043),r*.301,bill,6)
    rod((x,y-r-length*.57,z-.043),(x,y-r-length,z-.066),r*.162,bill,5)


def breast(z,r,c):
    paint(0,0,z,[(0,r*.472),(.661*r,r),(1.283*r,.912*r),(1.751*r,.431*r)],[[c],[c,c+1],[c+1]],10)
    for s in (-1,1):
        paint(s*.821*r,.038,z+.184*r,[(0,.154*r),(.491*r,.431*r),(1.08*r,.393*r),(1.351*r,.167*r)],[[c],[c+1,c+2],[c+1]],6)


def peacock():
    feet(.098,.317)
    breast(.226,.272,17)
    rod((0,-.105,.477),(0,-.252,.885),.099,18,8)
    head(0,-.247,.907,.139,18,.111)
    for i in range(-3,4):
        t=i*.411
        x,z=.916*sin(t),.512+.916*cos(t)
        rod((0,.169,.429),(x,.349,z),.146,20+i%2,5)
        rod((x,.366,z),(x,.168,z),.178,22,7)
        rod((x,.177,z),(x,.139,z),.111,26,5)
        rod((x,.146,z),(x,.124,z),.063,17,5)
    for i in (-1,0,1):
        rod((0,-.231,1.004),(.071*i,-.201,1.177-.028*abs(i)),.018,22,4)


def flamingo():
    feet(.079,.841,29)
    breast(.757,.242,28)
    for a,b in zip([(-.133,1.011),(-.361,1.198),(-.216,1.471)],[(-.361,1.198),(-.216,1.471),(-.339,1.676)]):
        rod((0,*a),(0,*b),.059,30,7)
    head(0,-.357,1.677,.126,29,.169,16)
    rod((0,-.625,1.626),(0,-.63,1.53),.034,16,6)


def cockatoo():
    feet(.103,.194)
    breast(.129,.249,25)
    head(0,-.088,.662,.201,26,.114,16)
    for i in range(5):
        rod((0,-.119+i*.033,.756),(0,.012+i*.079,1.129-.058*i),.046,25+i%2,6)
    for s in (-1,1):
        rod((s*.082,.12,.324),(s*.14,.554,.101),.07,27,6)


def mandarin():
    feet(.099,.173)
    breast(.102,.261,24)
    head(0,-.182,.554,.153,20,.163,25)
    for s in (-1,1):
        rod((s*.184,.055,.314),(s*.237,.291,.593),.093,25,7)
        rod((s*.173,.086,.341),(s*.273,.167,.537),.038,27,6)
        rod((s*.091,-.143,.516),(s*.174,.045,.559),.043,29,6)
    rod((0,.146,.307),(0,.483,.443),.087,17,8)


def crane():
    feet(.095,.659,16)
    breast(.57,.244,25)
    rod((0,-.119,.828),(0,-.231,1.409),.073,27,8)
    head(0,-.233,1.443,.146,26,.369,24)
    pot(0,-.226,1.543,[(0,.101),(.077,.059)],29,8)
    for s in (-1,1):
        for j in range(3):
            rod((s*.186,.023,.849-j*.041),(s*(.115+j*.045),.55-j*.069,.552),.057,16+j,6)


def dove():
    feet(.071,.17,29)
    breast(.107,.192,21)
    head(0,-.101,.479,.115,22,.081,25)
    for i in range(-3,4):
        rod((0,.098,.266),(i*.101,.357,.696-.036*i*i),.074,26+i%2,7)


items={
    peacock:("Displaying peacock","train eyespots",(.559,.976,.519),(-2.404,1.669,0,0)),
    flamingo:("Rose flamingo","curved neck",(.495,1.326,.489),(0,1.718,0,0)),
    cockatoo:("Crested cockatoo","yellow crest",(.521,.832,.495),(2.39,1.724,0,0)),
    mandarin:("Mandarin duck","sail feathers",(.547,.573,.533),(-2.451,-1.759,0,0)),
    crane:("Red crown crane","wader bill",(.49,1.369,.484),(0,-1.72,0,0)),
    dove:("Fantail dove","tail fan",(.41,.521,.397),(2.391,-1.724,0,0)),
}
route=[(-4.07,0),(4.13,0)]
