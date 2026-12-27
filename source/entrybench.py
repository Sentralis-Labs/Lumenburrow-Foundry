"""A communal townhouse vestibule. All garments and fixtures are static."""
from math import sin, cos, pi
from source.mesh import box, palette, pot, rod, loft

category = "structure"
theme = ["townhouse","courtyard","utility"]
D, O, H, T, P, W, S, F, G, I, B, C = range(len(palette),len(palette)+12)
palette.extend("34282b 694038 9c5d3f bd7738 efcf9d f8e8bf 1d403c 3d725b d89b3e 4e5461 66858b ad4937".split())
sides = (-1,1)


def stud(x,y,z,r=.04):
    rod((x,y,z),(x,y-.058,z),r,G,8)

title = "Shared Vestibule Storage and Boot Care"


def shoe(x,y,z,c):
    box(x,y-.083,z+.029,.169,.369,.058,D)
    box(x,y-.071,z+.093,.157,.346,.092,c)
    pot(x,y,z+.112,[(0,.087),(.19,.096)],c,8)
    pot(x,y,z+.277,[(0,.106),(.053,.109)],T,8)


def cubby():
    box(0,.237,.563,1.617,.074,1.114,S)
    for i in range(3):
        box(0,0,.101+i*.512,1.753,.643,.102,H)
    for i in (0,2):
        for s in sides:
            box(.534*s*i/2+s*.267,0,.574,.067,.562,1.148,F)
    for x,z,c in [(-.531,.147,H),(0,.147,C),(.531,.66,O)]:
        for s in sides:
            shoe(x+s*.111,.062,z,c)
    for x in (-.534,0,.534):
        box(x,-.322,1.127,.241,.049,.086,G)


def parasol():
    pot(0,0,0,[(0,.392),(.127,.402)],S,8)
    pot(0,0,.103,[(0,.294),(.412,.263),(.526,.373)],P,8)
    pot(0,0,.591,[(0,.381),(.109,.38)],F,8)
    for x,y,c,h in [(-.182,-.036,B,.873),(.136,-.105,C,.71),(.041,.184,G,.975)]:
        pot(x,y,.553,[(0,.041),(h*.72,.129),(h,.109)],c,7)
        pot(x,y,.529+.61*h,[(0,.131),(.079,.131)],O,7)
        z=.538+h
        rod((x,y,z),(x,y,z+.246),.034,H)
        rod((x,y,z+.23),(x+.134,y,z+.227),.034,H)
        rod((x+.134,y,z+.231),(x+.14,y,z+.122),.034,H)


def cloak():
    # Tapered coats and curved shoulders on pegs around a hat tree.
    pot(0,0,0,[(0,.49),(.095,.49),(.186,.208)],O,8)
    pot(0,0,.158,[(0,.074),(1.989,.074)],H,8)
    pot(0,0,2.125,[(0,.103),(.114,.12),(.183,.043)],G,8)
    for i in range(4):
        a=i*pi/2
        x,y=cos(a),sin(a)
        rod((0,0,1.671),(.511*x,.511*y,1.963),.054,O)
        if i!=3:
            pot(.401*x,.401*y,.521,[(0,.263),(.951,.161),(1.181,.202),(1.332,.087)],(S,T,C)[i],7)
            pot(.401*x,.401*y,1.731,[(0,.17),(.139,.116)],P,7)


def keys():
    box(0,0,.083,1.037,.637,.166,S)
    box(0,.132,.633,.296,.191,1.097,O)
    box(0,.098,1.479,1.244,.143,1.226,H)
    for s in sides:
        box(.609*s,.061,1.483,.106,.204,1.328,F)
    box(0,.061,2.105,1.461,.241,.143,S)
    for i in range(4):
        for j in range(3):
            x=(i-1.5)*.287
            z=1.193+.326*j
            stud(x,.037,z,.042)
            if (i+j)%3:
                box(x,-.017,z-.073,.157,.054,.149,P if i%2 else C)
                rod((x,-.035,z-.123),(x,-.035,z-.241),.019,G)
                box(x+.026,-.035,z-.213,.074,.026,.033,G)


def jack():
    # A two-prong boot jack extends under an armrest.
    box(0,.211,.09,1.378,.698,.18,F)
    box(0,.223,.328,1.266,.568,.344,H)
    box(0,.173,.538,1.422,.711,.142,P)
    for s in sides:
        box(.662*s,.182,.641,.097,.516,.576,S)
        box(.661*s,.14,.924,.157,.676,.094,O)
        rod((.257*s,-.14,.219),(.501*s,-.642,.296),.081,T,4)
    box(0,-.193,.172,.741,.521,.221,O)
    box(0,-.619,.113,.273,.281,.226,H)
    for s in sides:
        rod((.058*s,-.521,.17),(.173*s,-.803,.261),.052,G)


def polish():
    box(0,0,.143,.983,.831,.286,O)
    box(0,.186,.537,.763,.352,.594,S)
    box(0,.163,.842,.898,.454,.126,H)
    box(0,-.216,.389,.314,.322,.237,T)
    shoe(0,-.163,.499,O)
    for s in sides:
        pot(.236*s,.144,.899,[(0,.124),(.094,.124)],D,8)
        pot(.236*s,.144,.974,[(0,.128),(.062,.128)],C if s<0 else G,8)
        box(s*.369,-.226,.338,.172,.303,.126,P)
        box(s*.369,-.226,.432,.158,.337,.092,H)


def brush():
    # Paired foot brushes surround the runner. Handrail on one side only.
    box(0,0,.066,.987,.851,.132,H)
    for s in sides:
        box(.316*s,0,.192,.127,.699,.213,S)
        for j in range(6):
            y=(j-2.5)*.108
            box(.227*s,y,.218,.158,.079,.12,P if j%2 else T)
    box(.411,0,.609,.092,.091,1.117,F)
    rod((.411,-.387,1.121),(.411,.377,1.121),.066,G)
    for j in range(-3,4):
        box(0,j*.105,.139,.314,.042,.049,D)


def hats():
    # Brimmed hats sit on independent shelves around an angled spine.
    for s in sides:
        box(.433*s,0,.071,.218,.846,.142,O)
        rod((.435*s,0,.101),(0,0,.753),.083,H)
    pot(0,0,.518,[(0,.094),(1.38,.094)],S,8)
    for i,c in enumerate((H,B,C,F)):
        x=.376*(-1)**i
        z=.534+i*.399
        box(.5*x,0,z,.393,.137,.074,G)
        pot(x,0,z-.034,[(0,.302),(.077,.302)],T,10)
        pot(x,0,z+.039,[(0,.251),(.048,.266)],c,10)
        pot(x,0,z+.075,[(0,.16),(.212,.13)],c,10)
        pot(x,0,z+.104,[(0,.166),(.052,.16)],P,10)


items = {
    cubby: ("Paired boot cubbies","shoe cabinet",(1.697,1.162,.614),(-4.5,1.967,0,0)),
    parasol: ("Parasol drip crock","umbrella",(.721,1.533,.721),(-1.5,1.967,0,0)),
    cloak: ("Occupied cloak tree","coat hooks",(1.141,2.128,1.141),(1.5,1.967,0,0)),
    keys: ("Shared key board","fobs",(1.217,2.131,.413),(4.5,1.967,0,0)),
    jack: ("Boot jack seat","heel fork",(1.312,.827,1.228),(-4.5,-1.967,0,0)),
    polish: ("Shoe shine pedestal","polish",(.899,.951,.782),(-1.5,-1.967,0,0)),
    brush: ("Walkup foot brushes","boot care",(.982,.361,.846),(1.5,-1.967,0,0)),
    hats: ("Brimmed hat tower","shelves",(1.178,1.862,.703),(4.5,-1.967,0,0)),
}
route = [(-6.01,0),(6.01,0)]
