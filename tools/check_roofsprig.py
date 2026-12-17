from source.roofsprig import corner,bay,items,proxies
for fn in (corner,bay):
    a,b=items[fn][-1]
    assert b[1]-a[1]==proxies[fn.__name__][0]["size"][2]==2
assert items[bay][-1][0][2]==2.35
assert proxies["corner"][-1]["center"][1]-.066>2.2
print("Matched 2 m greenhouse bays and 2.35 m roof line.")
