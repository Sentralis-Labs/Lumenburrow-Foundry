extends Node3D
var wagons=[]
var elapsed=0.0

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
    for x in [-4,-2,0,2,4]:
        if not model(folder,"track",Vector3(x,0,0)):
            return false
    for item in [["stop",5.3125,0],["beacon",3, -1.75],["bunker",0,1.625]]:
        if not model(folder,item[0],Vector3(item[1],0,item[2])):
            return false
    for i in range(2):
        var base=model(folder,"bogie",Vector3.ZERO)
        var tub=model(folder,"hopper",Vector3.ZERO)
        if not base or not tub:
            return false
        var ore=MeshInstance3D.new()
        ore.mesh=BoxMesh.new()
        ore.mesh.size=Vector3(0.96,0.82,0.94)
        var mat=StandardMaterial3D.new()
        mat.albedo_color=Color("354c63")
        ore.material_override=mat
        add_child(ore)
        wagons.append([base,tub,ore])
    advance(0.0)
    return true

func advance(t):
    var x=-1.25*(1.0-smoothstep(0.0,2.0,t)+smoothstep(6.0,8.0,t))
    var angle=125.0*(smoothstep(2.0,3.5,t)-smoothstep(4.5,6.0,t))
    for i in range(2):
        var car=wagons[i]
        car[0].position=Vector3(x-2.5*i,0.25,0)
        var pivot=car[0].position+Vector3.UP*1.5
        car[1].rotation_degrees.x=angle if i==0 else 0.0
        car[1].position=pivot-car[1].basis.y*0.5
        var drop=smoothstep(3.05,3.88,t)
        car[2].visible=i==0 and t<3.88
        car[2].position=pivot+car[1].basis.y*(0.035+drop*1.2)-Vector3.UP*drop*drop*0.48
        car[2].basis=car[1].basis
        car[2].scale=Vector3.ONE*(1.0-0.98*drop)

func _ready():
    if "--audit" in OS.get_cmdline_user_args():
        return
    if not setup("res://portable/oretram"):
        push_error("Missing tram models")
        return
    var camera=Camera3D.new()
    add_child(camera)
    camera.position=Vector3(5,6,11)
    camera.look_at(Vector3(0,1,0))
    camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    camera.size=12
    var light=DirectionalLight3D.new()
    light.rotation_degrees=Vector3(-55,32,0)
    add_child(light)

func _physics_process(delta):
    if wagons.size()==2 and not "--audit" in OS.get_cmdline_user_args():
        elapsed=fmod(elapsed+delta,8.0)
        advance(elapsed)
