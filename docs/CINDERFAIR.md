# Medieval Market Props - style and inventory

<a name="cinderfair---style-and-inventory"></a>

Medieval fantasy market, stylized low poly. Use broad silhouettes, planar facets and chunky trim. Keep an open sight line across the counter. Set golden fruit and brass against cool teal pottery, a cream and berry canopy and warm wood. Reserve dark iron for hardware. Use the sRGB swatches in source/mesh.py, including #583133 shadow, #B76539 timber, #FFE7B4 canvas, #B52F42 berry, #146069 teal and #FFB638 gold.

One rough nonmetallic vertex-color material per mesh, no texture maps. Light from upper front left with warm sun and cool fill. Design around a 1.8 m person and 0.94 m sales surface. Use a 0.1 m planning grid and connect fence sockets every 2 m. Static scenery only. No character or animation standard yet.

Triangle ceilings are 1,500 for structures, 1,000 for vehicles with spoked wheels, 650 for food clusters, 300 for vegetation and 500 for other props.

| Preview | Download GLB | ID | XYZ meters | Tris |
| --- | --- | --- | --- | ---: |
| <img src="../previews/apples.png" width="128" alt="Orchard fruit tray"> | [Orchard fruit tray](../portable/apples.glb) | cinderfair.apples | 0.66 x 0.29 x 0.48 | 396 |
| <img src="../previews/banner.png" width="128" alt="Diamond pennant"> | [Diamond pennant](../portable/banner.glb) | cinderfair.banner | 1.13 x 2.57 x 0.56 | 284 |
| <img src="../previews/barrel.png" width="128" alt="Iron-bound cask"> | [Iron-bound cask](../portable/barrel.glb) | cinderfair.barrel | 0.74 x 0.97 x 0.74 | 364 |
| <img src="../previews/bench.png" width="128" alt="Trestle bench"> | [Trestle bench](../portable/bench.glb) | cinderfair.bench | 1.65 x 0.49 x 0.47 | 108 |
| <img src="../previews/bread.png" width="128" alt="Baker’s loaf basket"> | [Baker’s loaf basket](../portable/bread.glb) | cinderfair.bread | 0.52 x 0.52 x 0.52 | 588 |
| <img src="../previews/canopy.png" width="128" alt="Striped festival shelter"> | [Striped festival shelter](../portable/canopy.glb) | cinderfair.canopy | 3.06 x 3.04 x 1.96 | 1336 |
| <img src="../previews/counter.png" width="128" alt="Plank sales counter"> | [Plank sales counter](../portable/counter.glb) | cinderfair.counter | 2.34 x 0.94 x 0.84 | 288 |
| <img src="../previews/crate.png" width="128" alt="Braced shipping crate"> | [Braced shipping crate](../portable/crate.glb) | cinderfair.crate | 0.76 x 0.70 x 0.80 | 228 |
| <img src="../previews/fence.png" width="128" alt="Pasture rail"> | [Pasture rail](../portable/fence.glb) | cinderfair.fence | 2.00 x 1.18 x 0.17 | 108 |
| <img src="../previews/fir.png" width="128" alt="Tiered evergreen"> | [Tiered evergreen](../portable/fir.glb) | cinderfair.fir | 1.88 x 3.41 x 1.91 | 178 |
| <img src="../previews/jug.png" width="128" alt="Glazed cider pitcher"> | [Glazed cider pitcher](../portable/jug.glb) | cinderfair.jug | 0.52 x 0.53 x 0.43 | 376 |
| <img src="../previews/lantern.png" width="128" alt="Amber travel lantern"> | [Amber travel lantern](../portable/lantern.glb) | cinderfair.lantern | 0.38 x 0.72 x 0.38 | 204 |
| <img src="../previews/handcart.png" width="128" alt="Teal vendor handcart"> | [Teal vendor handcart](../portable/handcart.glb) | cinderfair.handcart | 1.48 x 0.97 x 2.31 | 868 |
| <img src="../previews/balance.png" width="128" alt="Brass balance scale"> | [Brass balance scale](../portable/balance.glb) | cinderfair.balance | 0.83 x 0.65 x 0.30 | 432 |

## Trader setup

The static handcart pivots on the ground below its axle. Place cinderfair.crate at the cargo socket (0, 0.53, 0) in local glTF meters. The crate is optional. Three boxes represent the cart bed and handles. The balance is decorative and shares the support surface of the counter. Neither model has animated parts.
