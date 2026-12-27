"""Cinnamon Harvest and Drying Yard. Copper foliage, curled bark and teal bindings."""
from math import cos, pi, sin
from source.mesh import box, loft, palette, pot, rod

title = "Cinnamon Harvest and Drying Yard"
theme = ["cinnamon", "tropical", "spice", "farm"]
category = "structure"
categories = {"coppice": "vegetation", "hooks": "equipment", "gauge": "equipment"}
palette.extend("412830 643131 8c4130 b35432 cf6931 e8893d f5a956 f9d687 593426 92502f bb7847 215141 397547 75a643 b6c354 1f6862 43a58c 38414a 94b4ac".split())
sides = (-1, 1)


def leaf(x,y,z,a,length,slope,c):
    outline = [(0,0),(.34,-.159),(.687,-.144),(1,0),(.687,.144),(.34,.159)]
    loft([[(x+length*(t*cos(a)-w*sin(a)), y+length*(t*sin(a)+w*cos(a)),
            z+slope*t+h) for t,w in outline] for h in (-.014,.014)],c)


def coppice():
    pot(0,0,0,[(0,.244),(.349,.155)],24,6)
    for i in range(3):
        a = i*2*pi/3+.549
        end = (.44*cos(a),.44*sin(a),[2.02,2.45,1.689][i])
        rod((0,0,.19),end,.062,25,4)
        for j in range(4):
            t = .543+j*.15
            x,y,z = end[0]*t,end[1]*t,.19+(end[2]-.19)*t
            angle = a+(-.83,.94,-.09,2.372)[j]
            leaf(x,y,z,angle,.779-.073*j,.354 if j>2 else .124,
                 [28,27,29,20][j])


def hooks():
    # Three profiles on an edge-on carrying bar.
    box(0,0,.053,1.032,.572,.106,24)
    for s in sides:
        box(s*.382,0,.486,.084,.095,.909,25)
        rod((s*.382,-.202,.102),(s*.382,0,.429),.049,26,4)
    box(0,0,.895,.912,.149,.148,26)
    for i in range(3):
        x = (i-1)*.288
        pot(x,-.115,.263,[(0,.067),(.067,.059),(.411,.041)],25,7)
        pot(x,-.115,.606,[(0,.054),(.084,.054)],23,7)
        pot(x,-.115,.671,[(0,.032),(.369,.032)],33,6)
        box(x,-.091,.904,.139,.109,.074,31)
    # Crescent, arching billhook and squared scraping blade.
    rod((-.288,-.115,1.025),(-.344,-.115,1.186),.048,34,4)
    rod((-.344,-.115,1.171),(-.237,-.115,1.277),.051,34,4)
    rod((-.247,-.115,1.275),(-.138,-.115,1.211),.042,34,4)
    box(0,-.115,1.151,.091,.064,.271,34)
    rod((0,-.115,1.269),(.143,-.115,1.339),.043,34,4)
    box(.288,-.115,1.071,.222,.047,.122,34)


def roller():
    # Split timber rubbing horse and adjustable brass roller.
    for x in (-.639,.639):
        box(x,0,.056,.213,.713,.112,24)
        box(x,0,.422,.124,.178,.731,25)
        box(x,0,.738,.219,.511,.164,26)
        rod((x,0,.383),(x*.521,0,.756),.066,24,4)
    box(0,0,.841,1.678,.404,.108,26)
    box(0,0,.901,1.541,.268,.069,24)
    rod((-.863,0,.975),(.831,0,.975),.071,19,9)
    for y in (-.189,.189):
        box(.354,y,1.01,.134,.089,.379,31)
    rod((.354,-.301,1.114),(.354,.291,1.114),.038,33,8)
    rod((.354,-.141,1.114),(.354,.141,1.114),.092,22,10)
    rod((.354,-.263,1.114),(.58,-.263,1.413),.044,33,7)
    rod((.58,-.236,1.413),(.58,-.498,1.413),.057,25,8)


def ribbon(x,w,points,c):
    # Each folded segment is its own convex strip.
    for (y,z),(u,v) in zip(points,points[1:]):
        length = ((u-y)**2+(v-z)**2)**.5
        dy,dz = (u-y)/length,(v-z)/length
        loft([[(x+p*w/2, a-q*dz*.017, b+q*dy*.017)
               for p,q in ((-1,-1),(-1,1),(1,1),(1,-1))]
              for a,b in [(y,z),(u,v)]],c)


def peeler():
    box(0,0,.058,1.052,.781,.116,24)
    box(0,.146,.468,.673,.36,.787,25)
    for x in (-.41,.41):
        rod((x,-.307,.076),(x*.71,.121,.736),.084,26,4)
    box(0,0,.878,1.097,.811,.141,26)
    for x in (-.38,.38):
        box(x,.031,1.042,.104,.394,.199,24)
    rod((-.509,0,1.118),(.529,0,1.118),.134,23,10)
    for x in (-.377,.377):
        rod((x-.082,0,1.118),(x+.082,0,1.118),.158,18,10)
    ribbon(.027,.371,[(.079,1.219),(-.151,1.24),(-.393,1.096),
                      (-.511,.864),(-.557,.478),(-.469,.327),(-.348,.367)],20)
    rod((.381,.117,1.084),(.677,.281,1.423),.041,31,7)
    rod((.644,.263,1.384),(.761,.341,1.515),.072,24,8)


def hanging():
    for x in (-1.028,1.028):
        box(x,0,.064,.227,1.172,.128,24)
        box(x,0,1.134,.136,.146,2.137,25)
        for s in sides:
            rod((x,s*.446,.092),(x,0,.671),.065,26,4)
        box(x,0,1.953,.175,.172,.184,31)
    rod((-1.217,0,1.944),(1.217,0,1.944),.093,24,8)
    for i in range(8):
        x = (i-3.5)*.246
        z = .561+(i*7%5)*.132
        ribbon(x,.179,[(.181,z+.13),(.133,1.606),(.071,2.013),
                        (-.071,2.013),(-.156,1.785),(-.124,1.213),
                        (-.205,z),(-.15,z-.096)],18+i%5)


def quill(x,y,z,length,r,c):
    # Open section with a tightening radius at the inner lip.
    def point(i,d):
        a = -.66+i*.621
        radius = r*(1-.021*i)+d
        return (y+radius*cos(a),z+radius*sin(a))
    for i in range(11):
        loft([[(u,*point(j,d)) for j,d in [(i,0),(i+1,0),(i+1,-.017),(i,-.017)]]
              for u in (x-length/2,x+length/2)], c if i<9 else 23)


def cradle():
    for x in (-.728,.728):
        for s in sides:
            rod((x,s*.426,.047),(x,-s*.438,.778),.063,25,4)
            box(x,s*.411,.049,.181,.181,.098,24)
        box(x,0,.689,.111,1.114,.13,26)
    for s in sides:
        box(0,s*.473,.761,1.812,.127,.16,31)
    for i in range(7):
        box(0,(i-3)*.128,.776,1.771,.09,.074,26)
    for i in range(5):
        quill(.053*sin(3*i), (i-2)*.169, .872, 1.48+.123*(i%3), .084, 18+i)


def gauge():
    # Freestanding stepped quill gauges with an inclined foot.
    box(0,0,.059,1.081,.604,.118,24)
    box(0,.137,.701,.091,.137,1.269,25)
    box(0,.137,1.272,1.081,.124,.158,31)
    for i in range(4):
        x = (i-1.5)*.249
        z = .278+i*.173
        box(x,.058,(1.265+z)/2,.072,.074,1.265-z,26)
        box(x,-.042,z,.177,.304,.078,21)
        box(x,-.057,1.07,.159,.206,.063,18)
        rod((x,-.102,z+.014),(x,-.102,1.152),.051,19+i,6)
        box(x,.063,1.28,.093,.05,.048,23)
    for s in sides:
        rod((0,.137,.569),(.404*s,.137,.101),.051,25,5)


def press():
    box(0,0,.082,1.481,.841,.164,24)
    box(0,0,.169,1.301,.643,.124,25)
    for s in sides:
        box(0,s*.336,.867,.173,.125,1.517,25)
        box(0,s*.336,.414,.203,.159,.214,31)
        box(0,s*.336,1.524,.217,.166,.196,31)
    box(0,0,1.5,.276,1.063,.153,26)
    for i in range(3):
        for j in range(3-i):
            y = (j-1+i*.5)*.152
            rod((-.791,y,.29+i*.128),(.771,y,.29+i*.128),.083,18+i+j,8)
    box(0,0,.681,1.016,.518,.134,26)
    pot(0,0,.738,[(0,.093),(.102,.093),(.137,.059),(1.01,.059)],33,8)
    for i in range(6):
        pot(0,0,.922+i*.078,[(0,.079),(.037,.079)],34,8)
    rod((-.459,0,1.735),(.459,0,1.735),.042,22,8)
    for s in sides:
        pot(s*.422,0,1.646,[(0,.053),(.097,.079),(.162,.059)],24,8)


items = {
    coppice: ("Cinnamon shoot coppice","cinnamon leaves shoots",(.381,1.629,.354),[(-3.521,1.872,0,0),(-3.832,3.29,0,115),(-2.312,3.462,0,247)]),
    hooks: ("Harvest hook and scraper rail","tools scraper hook",(.918,.89,.227),(-3.453,-1.533,0,0)),
    roller: ("Bark rubbing horse","bark timber roller",(1.578,.977,.445),(-1.541,1.643,0,0)),
    peeler: ("Peel lifting clamp","cinnamon peeling rind",(1.04,1.176,.742),(-1.581,-1.547,0,0)),
    hanging: ("Suspended bark ribbons","drying bark curls",(2.147,1.968,.401),(.876,1.688,0,0)),
    cradle: ("Cross leg quill cradle","cinnamon quill air drying",(1.683,.892,.947),(.553,-1.547,0,0)),
    gauge: ("Stepped quill length gauge","grading measure sticks",(1.044,1.291,.289),(3.019,1.594,0,0)),
    press: ("Quill bundling screw press","bundle spindle compression",(1.402,.742,.762),(2.986,-1.587,0,0)),
}
route = [(-4.81,0),(4.56,0)]
