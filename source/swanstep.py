from source.mesh import pot,rod,box,faces,palette
from math import sin,cos,pi
palette.extend("202139 344061 687794 b5c4cf 552e33 8d4e37 c0834c f7d898 135152 218679 61c59b edb43b 812141 b92c4c eb5846 fff1d8".split())


def paint(x,y,z,profile,tones,n=8):
    start=len(faces)
    pot(x,y,z,profile,tones[-1][0],n)
    for j,row in enumerate(tones):
        for i in range(n):
            k=start+2+j*n+i
            faces[k]=(faces[k][0],row[i%len(row)])



from source.collision import box as proxy
palette.extend("4d3263 7e5389 b97494 f6c4bc 99b5d1 6073a1 2e365a 653f30".split())
theme=["painted","ballet","swan"]


def pearl(x,y,z,r,c=31,n=7):
    paint(x,y,z-r,[(0,r*.42),(.877*r,r),(1.711*r,.771*r),(2*r,.301*r)],[[c],[c,c,35,c],[c]],n)



title="Painted Swan Ballet Dancers"
category="animal"


def ballet(c,d,skin,hair,leg,left,right,style):
    # Supporting foot at the origin. The free leg reaches from hip to knee to toe.
    box(0,-.047,.042,.098,.201,.084,d)
    rod((0,0,.071),(-.017,.033,.487),.059,35,7)
    rod((-.017,.033,.487),(.033,0,.884),.081,35,7)
    knee,ankle,toe=leg
    rod((.152,0,.884),knee,.076,35,7)
    rod(knee,ankle,.053,35,7)
    rod(ankle,toe,.052,d,7)
    paint(.084,0,.832,[(0,.184),(.224,.134),(.412,.188),(.493,.085)],[[c,d],[c,c,d],[c,27]],9)
    if style=="reach":
        paint(.084,0,.816,[(0,.193),(.053,.198),(.141,.155)],[[27],[c,d]],12)
        for s in (-1,1):
            rod((.084+s*.052,.124,.913),(.084+s*.32,.316,.53),.047,d,6)
    else:
        paint(.084,0,.769,[(0,.387),(.062,.402),(.204,.168)],[[27,d],[c,c,d]],14)
    for i in range(0 if style=='reach' else 8):
        a=pi*i/4
        rod((.084+.168*cos(a),.168*sin(a),.94),(.084+.376*cos(a),.376*sin(a),.828),.038,d,5)
    rod((.084,0,1.287),(.084,0,1.434),.065,skin,7)
    paint(.084,-.018,1.323,[(0,.069),(.145,.166),(.282,.128),(.332,.055)],[[skin],[skin],[skin]],9)
    pearl(.084,.027,1.574,.168,hair,8)
    pearl(.084,.136,1.707,.088,hair,6)
    for s,(elbow,hand) in [(-1,left),(1,right)]:
        rod((.084+s*.123,0,1.223),elbow,.056,skin,7)
        rod(elbow,hand,.043,skin,7)
        pearl(*hand,.055,skin,5)
        pearl(.084+s*.063,-.166,1.482,.017,16,5)
        for j in range(2):
            rod((.084+s*.098,.014,1.628),(.084+s*(.135+j*.069),.011,1.803-j*.079),.027,d,5)
    if style=="wand":
        rod(right[1],(.751,-.196,1.841),.022,27,6)
        pearl(.751,-.196,1.841,.084,31)
    if style=="queen":
        for x in (-.07,0,.07):
            pot(.084+x,-.094,1.636,[(0,.051),(.151-abs(x)*.6,.013)],27,5)


def queen():
    ballet(31,36,23,20,((.461,0,.614),(.138,-.084,.434),(.072,-.098,.302)),((-.316,0,1.492),(-.043,0,1.942)),((.493,0,1.492),(.189,0,1.942)),"queen")


def bow():
    ballet(32,33,22,16,((.233,.168,.468),(.283,.244,.094),(.336,.133,.052)),((-.291,-.114,1.044),(-.059,-.309,1.031)),((.532,.023,1.191),(.847,-.038,1.039)),"bow")


def wand():
    ballet(25,26,21,20,((.348,0,.496),(.473,0,.13),(.585,-.07,.052)),((-.337,0,1.116),(-.616,-.109,.946)),((.432,0,1.226),(.621,-.196,1.487)),"wand")


def glide():
    ballet(37,19,23,21,((.498,.127,.819),(.841,.249,.721),(.968,.311,.692)),((-.34,-.047,1.398),(-.641,-.067,1.524)),((.532,-.063,1.139),(.896,-.013,1.048)),"glide")


def reach():
    ballet(28,30,22,39,((.442,-.146,1.127),(.729,-.216,1.368),(.823,-.267,1.472)),((-.411,.03,1.277),(-.773,.063,1.181)),((.377,0,1.538),(.514,.083,1.923)),"reach")


def finish():
    ballet(34,35,21,16,((.445,-.076,.614),(.614,-.142,.241),(.657,-.212,.103)),((-.37,.061,1.383),(-.563,.126,1.698)),((.514,.053,1.411),(.697,.063,1.742)),"finish")


items={
    queen:("Crowned swan","balance",(.534,1.713,.46),(-2.351,1.727,0,0)),
    bow:("Twilight court bow","bow",(.578,1.689,.485),(0,1.727,0,0)),
    wand:("Reed enchantress","wand",(.623,1.739,.483),(2.351,1.727,0,0)),
    glide:("Lake crossing","arabesque",(.586,1.714,.499),(-2.351,-1.727,0,0)),
    reach:("Scarlet extension","kick",(.574,1.77,.492),(0,-1.727,0,0)),
    finish:("Sunrise finale","curtain call",(.61,1.68,.511),(2.351,-1.727,0,0)),
}
route=[(-3.894,0),(3.894,0)]
