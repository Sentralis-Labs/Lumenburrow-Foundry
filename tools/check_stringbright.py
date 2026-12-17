from source.stringbright import bridge,owl,puppeteer,items,booth
from source.mesh import faces
for player in [owl,puppeteer]:
    faces.clear()
    player()
    height=max(z for f,c in faces for x,y,z in f)+items[player][3][2]
    seat=items[bridge][3][2]
    assert seat<height<seat+.132
    assert items[player][3][2]>.9365
    print(player.__name__,"strings engage pulley beam at",height,"m")
