extends Node3D
# The GLBs can also be used without this demonstration.
var gate: Node3D
var barrier: AnimatableBody3D
var freight: MeshInstance3D
var query := PhysicsShapeQueryParameters3D.new()
var clock_time := 0.0
var side := 1
var requested := 0
var locked := false
var started := false

func model(folder, slug, at, yaw=0):
    var doc=GLTFDocument.new()
    var state=GLTFState.new()
    if doc.append_from_file(folder.path_join(slug+".glb"),state)!=OK:
        return null
    var scene=doc.generate_scene(state)
    add_child(scene)
    scene.position=at
    scene.rotation_degrees.y=yaw
    return scene

func setup(folder):
    for spec in [["feed",-3.0],["weigh",-1.5],["diverter",0.0]]:
        if not model(folder,spec[0],Vector3(spec[1],0,0)):
            return false
    for sign_value in [-1,1]:
        if not model(folder,"slide",Vector3(0,0,sign_value*1.5),-90*sign_value):
            return false
        if not model(folder,"bin",Vector3(0,0,sign_value*3.0),-90*sign_value):
            return false
    gate=model(folder,"gate",Vector3(-0.861,0.91,0))
    if not gate:
        return false
    barrier=AnimatableBody3D.new()
    barrier.sync_to_physics=false
    add_child(barrier)
    var blocker=CollisionShape3D.new()
    blocker.shape=BoxShape3D.new()
    blocker.shape.size=Vector3(0.153,0.357,1.15)
    barrier.add_child(blocker)
    freight=MeshInstance3D.new()
    freight.mesh=BoxMesh.new()
    freight.mesh.size=Vector3(0.4,0.31,0.4)
    var paper=StandardMaterial3D.new()
    paper.albedo_color=Color("c9793a")
    freight.material_override=paper
    add_child(freight)
    query.shape=BoxShape3D.new()
    query.shape.size=freight.mesh.size
    update_line(0)
    return true

func height(z):
    return 0.9-clampf((abs(z)-0.75)/3.0,0,0.5)

func lift(fraction):
    gate.position.y=0.91+0.56*fraction
    barrier.position=gate.position+Vector3(0,0.1785,0)

func blocked(at):
    query.transform=Transform3D(Basis.IDENTITY,at)
    return not get_world_3d().direct_space_state.intersect_shape(query,1).is_empty()

func update_line(t):
    var open=minf(clampf((t-2.0)/0.5,0,1),clampf((4.4-t)/0.5,0,1))
    lift(open)
    var x=-3.38+2.13*clampf(t/2.0,0,1)+1.25*clampf((t-2.5)/1.25,0,1)
    var z=side*3.0*clampf((t-3.75)/2.5,0,1)
    # Keep the parcel base on the highest supporting point as it crosses a lip.
    var base=height(maxf(abs(z)-0.2,0))
    freight.position=Vector3(x,base+0.156,z)

func _ready():
    if Engine.is_editor_hint() or "--audit" in OS.get_cmdline_user_args():
        return
    if not setup("res://portable/parcelmill"):
        push_error("Copy the parcelmill models into portable/parcelmill in this project")
        return
    var camera=Camera3D.new()
    add_child(camera)
    camera.position=Vector3(7,8,5)
    camera.look_at(Vector3(-1,0.5,0))
    camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    camera.size=8.8
    var light=DirectionalLight3D.new()
    light.rotation_degrees=Vector3(-55,32,0)
    add_child(light)
    var label=Label.new()
    label.text="Left / Right   choose bin      Space   hold next parcel"
    label.position=Vector2(20,20)
    add_child(label)
    started=true

func _unhandled_key_input(event):
    if not event.pressed or event.echo:
        return
    if event.keycode==KEY_SPACE:
        locked=not locked
    if event.keycode==KEY_LEFT or event.keycode==KEY_RIGHT:
        requested=-1 if event.keycode==KEY_LEFT else 1

func _physics_process(delta):
    if not started:
        return
    if clock_time<3.75 and requested:
        side=requested
        requested=0
    if locked and clock_time<=2.0:
        clock_time=minf(clock_time+delta,2.0)
    else:
        clock_time+=delta
    if clock_time>=7.0:
        clock_time-=7.0
        side=-side
    update_line(clock_time)
