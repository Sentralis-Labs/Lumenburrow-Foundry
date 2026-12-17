from source.honeyturn import pitch,radius,items,mill,feed
x,y,_,_=items[mill][3]
u,v,_,_=items[feed][3]
assert .02 < pitch-2*radius < .025
assert abs((u-x)+pitch/2)<.01
assert abs(y-v-.629/2-.793)<.025
print("Mill nip spacing and feed table centered on left channel")
