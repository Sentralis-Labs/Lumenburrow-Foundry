from source.ironzig import floor,turn,flight,items,proxies
deck=items[turn][3][2]
levels=[p[2] for p in items[floor][3]]
assert levels==[0,3] and deck==1.5
for p,z in zip(items[flight][3],[deck,3]):
    assert abs(p[2]+8*.1875-z)<1e-6
    assert abs(abs(p[1])-.64)<1e-6
assert len(proxies["flight"])==8
print("Two flights of eight 187.5 mm rises meet the 3 m apartment pitch")
