"""Original static gallery exhibits in midnight blue, ivory and spectral accents."""
from math import cos, sin, pi
from source.mesh import box, loft, palette, pot, rod

title = "Optics and Color Science Gallery"
theme = ["science", "museum", "optics"]
category = "furniture"
N, B, W, R, O, Y, G, C, I, V, M = range(len(palette), len(palette)+11)
palette.extend("172041 374774 f8f7e4 ed3950 ff8226 ffd348 43d67b 2dcadb 3760de 863adb db409c".split())
SPECTRUM = [R, O, Y, G, C, I, V]


def panel(points, back, front, color):
    # Positive winding in XZ faces the visitor at negative depth.
    loft([[(x, y, z) for x, z in points] for y in (back, front)], color)


def beam(a, b, r, color, y):
    rod((a[0], y, a[1]), (b[0], y, b[1]), r, color, 4)


def prism():
    box(0, 0, .083, 1.693, .496, .166, N)
    for s in (-1, 1):
        box(.633*s, .051, .424, .116, .217, .544, B)
    box(0, .063, 1.141, 1.838, .132, 1.109, B)
    box(0, -.004, 1.141, 1.742, .031, 1.018, N)
    box(0, -.006, .618, 1.826, .283, .097, W)
    box(-.742, -.07, 1.242, .174, .142, .174, O)
    beam((-.711, 1.242), (-.109, 1.162), .038, W, -.04)
    for i, color in enumerate(SPECTRUM):
        beam((-.004, 1.117), (.821, 1.337-i*.1), .029, color, -.036)
    panel([(-.394, .863), (.197, .863), (-.099, 1.442)], -.009, -.137, C)
    panel([(-.331, .901), (.087, .901), (-.099, 1.327)], -.134, -.151, W)
    panel([(-.327, .901), (-.169, .901), (-.099, 1.326)], -.147, -.157, I)


def wheel():
    pot(0, .03, 0, [(0, .427), (.114, .427), (.174, .261)], N, 12)
    box(0, .087, .672, .237, .213, 1.074, B)
    rod((0, .07, 1.184), (0, -.133, 1.184), .578, N, 28)
    def point(i):
        a = i*pi/7
        return (.528*cos(a), 1.184+.528*sin(a))
    for i, color in enumerate(SPECTRUM):
        panel([(0, 1.184), point(2*i), point(2*i+1), point(2*i+2)], -.12, -.146, color)
    rod((0, -.141, 1.184), (0, -.226, 1.184), .124, W, 12)
    rod((0, -.189, 1.184), (0, -.245, 1.184), .066, B, 8)
    rod((-.327, -.13, .981), (-.327, -.296, .981), .042, N, 8)
    rod((-.327, -.255, .981), (-.327, -.362, .981), .061, W, 8)


def kaleidoscope():
    for s in (-1, 1):
        for t in (-1, 1):
            rod((.388*s, .372*t, .039), (.201*s, .199*t, 1.112), .042, B, 6)
            box(.388*s, .372*t, .035, .121, .117, .07, N)
    rod((0, -.49, 1.19), (0, .485, 1.19), .351, W, 12)
    for y in (-.408, .387):
        rod((0, y-.045, 1.19), (0, y+.045, 1.19), .368, O, 12)
    rod((0, -.518, 1.19), (0, -.468, 1.19), .376, N, 12)
    rod((0, .435, 1.19), (0, .601, 1.19), .152, B, 8)
    def pt(a, r):
        return (cos(a)*r, 1.19+sin(a)*r)
    for i in range(6):
        a = i*pi/3
        panel([pt(a, .033), pt(a+.472, .276), pt(a+.94, .128)], -.512, -.533, C if i%2 else M)
        panel([pt(a+.54, .301), pt(a+1.01, .291), pt(a+.968, .161)], -.512, -.54, Y)
    rod((0, -.518, 1.19), (0, -.563, 1.19), .063, W, 6)


def shadowbox():
    box(0, 0, .366, 1.323, .674, .732, B)
    box(0, 0, .764, 1.433, .799, .092, W)
    box(0, .318, 1.286, 1.401, .131, 1.002, N)
    box(0, .243, 1.279, 1.294, .043, .864, W)
    for i, color in enumerate([C, M, Y]):
        x = (i-1)*.257
        y = .218-.025*i
        rod((x, y+.021, 1.436), (x, y-.02, 1.436), .186, color, 10)
        box(x, y, 1.139, .089, .042, .358, color)
    box(0, .016, .964, .058, .077, .324, N)
    rod((0, .051, 1.16), (0, -.054, 1.16), .115, N, 10)
    for i, color in enumerate([R, G, I]):
        x = (i-1)*.482
        box(x, -.286, .845, .193, .168, .087, N)
        rod((x, -.402, .927), (x, -.161, .972), .086, color, 8)


def periscope():
    pot(0, 0, 0, [(0, .388), (.094, .388), (.157, .194)], N, 12)
    pot(0, 0, .124, [(0, .158), (.561, .158)], B, 10)
    box(0, 0, 1.47, .245, .278, 1.682, W)
    for z in (.683, 1.632, 2.072):
        box(0, 0, z, .297, .327, .086, O)
    box(0, .141, 2.275, .352, .628, .298, B)
    box(0, .454, 2.27, .296, .074, .209, C)
    box(0, -.14, 1.173, .373, .591, .314, B)
    box(0, -.438, 1.174, .326, .084, .246, N)
    box(0, -.481, 1.174, .267, .034, .167, C)
    for s in (-1, 1):
        box(.245*s, -.225, 1.139, .146, .066, .071, N)
        box(.317*s, -.224, 1.111, .065, .081, .284, O)
    beam((.071, 1.333), (.071, 2.14), .016, C, -.146)


def reflector():
    box(0, 0, .066, 1.378, .535, .132, N)
    box(.444, 0, .546, .223, .233, .877, B)
    box(.432, -.119, .367, .156, .057, .188, O)
    # Exposed mirror arc and three incident and reflected ray paths.
    arc = [(.611-.97*t*t,1.263+t) for t in [i*.15 for i in range(-4,5)]]
    for a,b in zip(arc, arc[1:]):
        beam(a,b,.081,B,0)
        beam(a,b,.042,C,-.064)
    for i in (1, 4, 7):
        a = arc[i]
        beam((-.654, a[1]), a, .022, W, -.031)
        if i != 4:
            beam(a, (.353, 1.263), .025, Y, -.046)
    rod((.353, -.106, 1.263), (.353, .016, 1.263), .068, O, 10)
    box(-.645, 0, 1.266, .086, .121, 1.062, B)
    box(-.644, 0, .429, .073, .09, .638, N)
    for z in (.813,1.263,1.713):
        box(-.65, -.021, z, .138, .155, .116, O)


def filters():
    # Rotary stack of three tinted demonstration paddles.
    pot(0, 0, 0, [(0, .356), (.089, .356), (.103, .315)], B, 12)
    pot(0, 0, .093, [(0, .123), (.698, .123)], W, 8)
    pot(0, 0, .694, [(0, .163), (.115, .163)], N, 8)
    for i, color in enumerate((C, M, Y)):
        x = (i-1)*.518
        z = 1.562 if i == 1 else 1.273
        y = -.092 - .078*i
        beam((0, .836), (x, z), .067, B, y)
        rod((x,y+.034,z), (x,y-.018,z), .313, N, 8)
        rod((x,y-.01,z), (x,y-.047,z), .274, color, 8)
        beam((x-.113, z+.092), (x-.023,z+.19), .017, W, y-.051)
    rod((0, 0, .834), (0, -.334, .834), .122, O, 12)
    rod((0, -.315, .834), (0, -.374, .834), .063, N, 8)


def moire():
    # A front grating over an alternating tilting pattern.
    box(0, 0, .513, .914, .478, 1.026, N)
    box(0, -.225, .701, .809, .067, .467, B)
    box(0, 0, 1.049, 1.314, .638, .091, O)
    box(0, .123, 1.409, 1.243, .092, .685, B)
    box(0, .066, 1.419, 1.164, .037, .573, W)
    for i in range(11):
        x = (i-5)*.102
        beam((x-.043,1.149),(x+.043,1.689),.034,I,.044)
    box(0, -.016, 1.106, 1.231, .152, .08, N)
    box(0, -.016, 1.711, 1.231, .11, .084, N)
    for i in range(10):
        box((i-4.5)*.109, -.027, 1.411, .041, .04, .563, C)
    box(-.251, -.14, 1.11, .079, .189, .064, O)
    box(-.251, -.225, 1.172, .102, .083, .152, R)


items = {
    periscope: ("Lookout periscope", "mirror handles", (.378, 2.392, .466), (-2.426, 1.509, 0, 0)),
    prism: ("Prism spectrum lightbox", "dispersion rainbow", (1.812, 1.665, .459), (-.845, 1.509, 0, 0)),
    shadowbox: ("Colored shadow theater", "additive lighting", (1.392, 1.712, .751), (1.002, 1.509, 0, 0)),
    wheel: ("Hand crank color wheel", "spectrum rotation", (1.104, 1.716, .472), (2.574, 1.509, 0, 0)),
    kaleidoscope: ("Mirror kaleidoscope", "symmetry pattern", (.793, 1.474, 1.048), (-2.447, -1.372, 0, 0)),
    reflector: ("Parabolic ray tracer", "focus reflection", (1.378, 1.813, .475), (-1.037, -1.372, 0, 0)),
    filters: ("Color filter fan", "subtractive paddle", (1.489, 1.774, .413), (.802, -1.372, 0, 0)),
    moire: ("Sliding moire grating", "overlap pattern", (1.274, 1.718, .54), (2.545, -1.372, 0, 0)),
}
route = [(-3.551, 0), (3.551, 0)]
