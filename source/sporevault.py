"""Sporevault. Damp brickwork, bronze instruments and amber fruit bodies."""
from source.mesh import box,loft,pot,rod,palette
from source.collision import box as proxy
from math import cos,sin,pi
category="structure"
theme=["medieval","fantasy","dungeon"]
title="Sporevault   /   Mushroom works"
palette.extend("29273c 464051 69606a 92655c b78263 54373b 864d38 bd7543 edb961 ffe7b1 305952 448476 89ba83".split())


def vault():
    for s in (-1,1):
        for j in range(8):
            box(1.139*s,0,.103+j*.206,.476,.693,.206,17+(j+int(s>0))%3)
            if j%3==0:
                box(1.139*s,0,.023+j*.206,.533,.75,.046,26)
        box(1.139*s,0,1.664,.561,.766,.096,18)
    for i in range(15):
        a,b=pi*i/15,pi*(i+1)/15
        r=1.488 if i==7 else 1.374
        d=.423 if i==7 else .361
        loft([[(q*cos(t),y,1.699+q*sin(t)) for q,t in [(.906,a),(r,a),(r,b),(.906,b)]] for y in [d,-d]],20 if i==7 else 17+i%3)
    for i in range(7):
        x=-1.147+i*.06
        rod((x,-.353,1.731),(x,-.378,1.275+.202*sin(i*2.3)),.031,27 if i%3 else 26,5)


def sprouts(x,y,h):
    for j in range(3):
        a=x+(j-1)*.057
        b=h+.098+.037*(j%2)
        rod((a,y,h),(a,y-.06,b),.016,25,4)
        pot(a,y-.063,b,[(0,.058),(.027,.061),(.063,.019)],23+j%2,6)


def sacks():
    for s in (-1,1):
        box(s*.757,0,1.111,.117,.155,2.222,21)
        box(s*.757,0,.062,.217,.784,.124,22)
    box(0,0,2.187,1.72,.171,.152,22)
    for i in range(3):
        x=(i-1)*.464
        h=.537+.173*(i%2)
        rod((x,0,h+.869),(x,0,2.17),.023,24,6)
        pot(x,0,h,[(0,.147),(.129,.196),(.713,.191),(.876,.06),(.94,.085)],20,8)
        for z in (.157,.661,.851):
            pot(x,0,h+z,[(0,.204 if z<.8 else .095),(.039,.204 if z<.8 else .095)],21,8)
        for z in (.212,.458):
            sprouts(x,-.179,h+z)


def drum():
    for s in (-1,1):
        x=s*.633
        box(x,0,.062,.179,.887,.124,21)
        for t in (-1,1):
            rod((x,t*.363,.086),(x,0,.881),.087,22)
        rod((x-.063,0,.876),(x+.063,0,.876),.097,24,8)
    rod((-.729,0,.876),(.912,0,.876),.044,16,8)
    rod((-.518,0,.876),(.518,0,.876),.499,26,12)
    for i in (-1,0,1):
        x=i*.433
        rod((x-.041,0,.876),(x+.041,0,.876),.521,23,12)
    for i in range(12):
        a=(i+.5)*pi/6
        y,z=.49*cos(a),.876+.49*sin(a)
        rod((-.476,y,z),(.476,y,z),.022,27,6)
    rod((.883,0,.876),(.883,-.207,.713),.038,23,6)
    rod((.861,-.207,.713),(1.077,-.207,.713),.048,22,8)


def dial():
    pot(0,0,0,[(0,.301),(.079,.281),(.159,.071),(1.138,.052)],26)
    rod((0,-.08,1.386),(0,.113,1.386),.347,23,16)
    rod((0,-.1,1.386),(0,-.075,1.386),.294,25,16)
    for i in range(11):
        a=i*.409-.469
        rod((.208*cos(a),-.109,1.386+.208*sin(a)),(.266*cos(a),-.109,1.386+.266*sin(a)),.016,26 if i<6 else 22)
    rod((0,-.123,1.386),(.138,-.123,1.521),.017,9)
    rod((0,-.149,1.386),(0,-.084,1.386),.038,16,8)


def trolley():
    for s in (-1,1):
        for t in (-1,1):
            x,y=.391*s,.267*t
            rod((x-.051,y,.14782),(x+.051,y,.14782),.16,16,8)
            box(x,y,.557,.052,.055,.836,26)
        box(0,0,.581+.313*s,.924,.633,.087,22)
        box(0,0,.629+.313*s,.857,.584,.04,20)
        for j in range(3):
            sprouts((j-1)*.279,0,.646+.313*s)
    for s in (-1,1):
        rod((.39,s*.267,.85),(.608,s*.267,1.177),.032,26)
    rod((.608,-.281,1.177),(.608,.281,1.177),.044,21,8)


def cartons():
    for s in (-1,1):
        for t in (-1,1):
            box(.741*s,.342*t,.466,.113,.122,.932,21)
        box(s*.735,0,1.09,.066,.886,.352,22)
    box(0,0,.927,1.651,.896,.073,23)
    for j in range(11):
        x=(j-5)*.129
        rod((x,-.417,.997),(x,.416,.997),.059,18,8)
    for i in (-1,1):
        x=i*.326
        box(x,0,1.246,.528,.529,.387,20)
        box(x,0,1.455,.564,.557,.073,24)
        box(x,0,1.279,.116,.575,.464,26)
        box(x,-.296,1.328,.057,.022,.092,25)


items={
    vault:("Damp brick vault","arched entrance",None,(0,1.832,0,0)),
    sacks:("Grow sacks","oyster cap hanging",(1.614,2.218,.379),(-2.374,1.064,0,0)),
    drum:("Culture drum","crank cultivation",(1.372,1.362,.976),(2.427,1.119,0,0)),
    dial:("Humidity gauge","dial bronze",(.27,1.631,.187),(-1.396,-.059,0,0)),
    trolley:("Harvest trolley","mushroom rolling",(.898,.961,.602),(-1.986,-1.255,0,-16)),
    cartons:("Carton rollers","packing station",(1.573,1.171,.837),(1.943,-.994,0,0)),
}
proxies={"vault":[proxy(1.139*s,1.019,0,.472,2.038,.693) for s in (-1,1)]+[proxy(0,2.772,0,1.966,.61,.744)]}
route=[(0,2.156),(0,-2.831)]
