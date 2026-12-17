"""Static gameplay proxies, local glTF center and full size in meters."""


def box(x, y, z, width, height, depth):
    return dict(center=[x, y, z], size=[width, height, depth])


profiles = {
    'balance': [],
    'handcart': [box(0,.265,0,1.40,.53,1.32)] +
                [box(x,.415,1.15,.10,.11,.98) for x in (-.31,.31)],
    'canopy': [box(x, 1.10, z, .18, 2.20, .18)
               for x in (-1.28, 1.28) for z in (-.62, .62)]
              + [box(0, 2.30, 0, 3.06, .44, 1.88)],
    'counter': [box(0, .47, 0, 2.34, .94, .84)],
    'crate': [box(0, .35, 0, .76, .70, .76)],
    'barrel': [box(0, .475, 0, .67, .95, .67)],
    'bench': [box(0, .2475, 0, 1.65, .495, .43)],
    'banner': [box(0, .125, 0, .48, .25, .48), box(0, 1.25, 0, .10, 2, .10)],
    'fence': [box(0, .52, 0, 2, 1.04, .15)],
    'fir': [box(0, 1, 0, .40, 2, .40)],
    'apples': [], 'jug': [], 'bread': [], 'lantern': [],
}
