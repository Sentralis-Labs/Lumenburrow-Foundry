extends Node3D
var bridge
var barriers=[]
var elapsed=0.0
var paused=false
var active=false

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

func solid(node,size,offset):
    var body=StaticBody3D.new()
    var shape=CollisionShape3D.new()
    shape.shape=BoxShape3D.new()
    shape.shape.size=size
    shape.position=offset
    node.add_child(body)
    body.add_child(shape)

func setup(folder):
    bridge=model(folder,"span",Vector3(0,0.5625,0))
    if not bridge or not model(folder,"hub",Vector3.ZERO) or not model(folder,"lever",Vector3(-4.4,0,-1.4375)):
        return false
    solid(bridge,Vector3(5,0.3125,1.25),Vector3(0,0.15625,0))
    for s in [-1,1]:
        solid(bridge,Vector3(1,0.3125,0.625),Vector3(2.5*s,0.15625,0))
        for t in [-1,1]:
            if not model(folder,"lantern",Vector3(3.625*s,0,1.375*t)):
                return false
    for i in range(4):
        var d=Vector3.RIGHT.rotated(Vector3.UP,i*PI/2)
        var pad=model(folder,"landing",d*3.8125,90*i)
        var grille=model(folder,"gate",d*3.4375,90*i)
        if not pad or not grille:
            return false
        solid(pad,Vector3(1.5,0.875,2),Vector3(0,0.4375,0))
        solid(grille,Vector3(0.125,0.875,1.75),Vector3(0,0.4375,0))
        barriers.append(grille)
    advance(0)
    return true

func advance(t):
    var quarter=floori(t/4)
    var phase=fmod(t,4.0)
    bridge.rotation.y=(quarter+smoothstep(1.5,3.5,phase))*PI/2
    for i in range(4):
        var height=smoothstep(1,1.45,phase) if (quarter+i)%2==0 else 1.0-smoothstep(3.55,4,phase)
        barriers[i].position.y=lerpf(-0.125,0.875,height)

func _ready():
    if "--audit" in OS.get_cmdline_user_args():
        return
    if not setup("res://portable/crossrotor"):
        push_error("Missing turntable models")
        return
    var camera=Camera3D.new()
    add_child(camera)
    camera.position=Vector3(6,11,8)
    camera.look_at(Vector3.ZERO)
    camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    camera.size=12
    var light=DirectionalLight3D.new()
    light.rotation_degrees=Vector3(-55,32,0)
    add_child(light)
    var label=Label.new()
    label.text="Space   pause / resume turntable"
    add_child(label)
    active=true

func _unhandled_key_input(event):
    if event.pressed and not event.echo and event.keycode==KEY_SPACE:
        paused=not paused

func _physics_process(delta):
    if active and not paused:
        elapsed=fmod(elapsed+delta,16.0)
        advance(elapsed)
