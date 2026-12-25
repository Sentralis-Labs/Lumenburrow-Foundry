extends Node3D

const RISE=0.32077276
const PIVOT=1.40077276
var shaft
var wheel
var stocks=[]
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
    for spec in [["stand",Vector3.ZERO],["trough",Vector3(0,0,0.697)],["sluice",Vector3(-1.82,-0.134,-0.726)]]:
        if not model(folder,spec[0],spec[1]):
            return false
    shaft=model(folder,"camshaft",Vector3.ZERO)
    wheel=model(folder,"wheel",Vector3.ZERO)
    for side in [-1,1]:
        var arm=model(folder,"stock",Vector3.ZERO)
        if not arm:
            return false
        stocks.append(arm)
    if not wheel or not shaft:
        return false
    advance(0)
    return true

# Signed distance from the highest cam vertex to the underside of the lever.
func gap(rot,tilt,side):
    var peak=-10.0
    var center=Vector3(0,1-PIVOT,-0.726)+rot.y*(0.105*side)
    for j in range(16):
        var a=(j+0.5)*TAU/16
        var v=center+rot*Vector3(0,0.22*cos(a),0.22*sin(a))
        peak=maxf(peak,v.dot(tilt.y))
    return -0.08-peak

func advance(angle):
    var rot=Basis(Vector3.RIGHT,angle)
    shaft.transform=Transform3D(rot,Vector3(0,1,-0.726)-rot.y*RISE)
    wheel.transform=Transform3D(rot,Vector3(-1.82,1,-0.726)-rot.y)
    for i in range(2):
        var side=2*i-1
        var lo=-0.5
        var hi=0.04
        for j in range(18):
            var mid=(lo+hi)*0.5
            if gap(rot,Basis(Vector3.RIGHT,mid),side)>0:
                hi=mid
            else:
                lo=mid
        var tilt=Basis(Vector3.RIGHT,(hi+lo)*0.5)
        stocks[i].transform=Transform3D(tilt,Vector3(side*0.415,PIVOT,0)-tilt.y)

func _ready():
    if "--audit" in OS.get_cmdline_user_args():
        return
    if not setup("res://portable/fulling"):
        push_error("Missing fulling models")
        return
    var camera=Camera3D.new()
    add_child(camera)
    camera.position=Vector3(-5,4,7)
    camera.look_at(Vector3(-0.5,0.8,0))
    camera.projection=Camera3D.PROJECTION_ORTHOGONAL
    camera.size=6.8
    var light=DirectionalLight3D.new()
    light.rotation_degrees=Vector3(-55,32,0)
    add_child(light)

func _physics_process(delta):
    if stocks.size()==2 and not "--audit" in OS.get_cmdline_user_args():
        elapsed=fmod(elapsed+delta,4.0)
        advance(elapsed*TAU/4.0)
