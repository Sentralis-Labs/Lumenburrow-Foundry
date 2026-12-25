extends SceneTree

func _initialize():
    call_deferred("verify")

func verify():
    var line=load("res://line.gd").new()
    root.add_child(line)
    if not line.setup(OS.get_cmdline_user_args()[1]):
        quit(1)
        return
    var first=line.stocks[0].transform
    var second=line.stocks[1].transform
    for tick in range(361):
        line.advance(tick*TAU/360.0)
        var axis=line.shaft.transform*(Vector3.UP*line.RISE)
        if axis.distance_to(line.wheel.transform*Vector3.UP+Vector3.RIGHT*1.82)>0.0001:
            quit(2)
            return
        for i in range(2):
            var arm=line.stocks[i].transform
            var contact=line.gap(line.shaft.basis,arm.basis,i*2-1)
            var bottom=2.0
            for z in [0.626,1.012]:
                var corner=arm*Vector3(0,0,z)
                bottom=minf(bottom,corner.y)
                if corner.z<0.333 or corner.z>1.325:
                    push_error("Vat clearance "+str([tick,corner]))
                    quit(3)
                    return
            if abs(contact)>0.00001 or bottom<0.40361:
                push_error("Cam or bed interference "+str(tick))
                quit(4)
                return
            if tick%180==0:
                var strike=(tick==180)==(i==0)
                if (strike and abs(bottom-0.40363140)>0.005) or (not strike and bottom<0.55):
                    quit(5)
                    return
    if not first.is_equal_approx(line.stocks[0].transform) or not second.is_equal_approx(line.stocks[1].transform):
        quit(6)
        return
    print("Verified 361 cam positions, opposed strikes and bed clearance")
    quit()
