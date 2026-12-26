-- Run in edit mode with the imported GLB model as the only argument.
local plan = require(script.Plan)
local scale = 1 / 0.28
local function metres(x, y, z)
    return Vector3.new(x, y, z) * scale
end

local function folder(parent, name)
    local result = Instance.new("Folder")
    result.Name = name
    result.Parent = parent
    return result
end

local function block(parent, name, size, position, kind)
    local part = Instance.new(kind or "Part")
    part.Name = name
    part.Size = size
    part.CFrame = CFrame.new(position)
    part.Anchored = true
    part.CanTouch = part:IsA("Seat")
    part.Transparency = 1
    part.CastShadow = false
    part.Parent = parent
    return part
end

local function decorate(model, key, visual)
    if key == "capnook.seat" or key == "capnook.bench" then
        local bench = key == "capnook.bench"
        for _, x in ipairs(bench and {-.319, .319} or {0}) do
            local seat = block(model, "Seat", metres(.56,.09,.51),
                metres(x, bench and .507 or .472, 0), "Seat")
            seat.CFrame *= CFrame.Angles(0,math.pi,0)
        end
    elseif key == "cupule.lamp" then
        local bulb = Instance.new("Attachment")
        bulb.Name = "Bulb"
        bulb.Position = metres(0,1.78,0) - visual.Position
        bulb.Parent = visual
        local light = Instance.new("PointLight")
        light.Color = Color3.fromRGB(255,204,133)
        light.Brightness = 1.6
        light.Range = 17
        light.Shadows = false
        light.Parent = bulb
    elseif key == "village.storage" then
        local lid = block(model,"Lid",metres(1.34,.092,.82),metres(0,.746,0))
        lid.Color = Color3.fromRGB(112,66,51)
        lid.TopSurface = Enum.SurfaceType.Smooth
        lid.BottomSurface = Enum.SurfaceType.Smooth
        lid.Transparency = 0
        lid.PivotOffset = CFrame.new(metres(0,-.046,-.41))
    elseif key == "village.plaque" then
        local gui = Instance.new("SurfaceGui")
        gui.Face = Enum.NormalId.Front
        gui.CanvasSize = Vector2.new(640,160)
        gui.Parent = visual
        local label = Instance.new("TextLabel")
        label.Size = UDim2.fromScale(.78,.62)
        label.Position = UDim2.fromScale(.11,.19)
        label.Font = Enum.Font.GothamBold
        label.BackgroundTransparency = 1
        label.TextColor3 = Color3.fromRGB(255,231,180)
        label.TextScaled = true
        label.Text = "VILLAGE"
        label.Parent = gui
    end
end

local function template(key, info, source)
    local model = Instance.new("Model")
    model.Name = info.name
    model:SetAttribute("FoundryId", key)
    model:SetAttribute("Interactive", true)
    local visual = source:Clone()
    visual:ClearAllChildren()
    visual.Name = "Artwork"
    visual.Size = metres(table.unpack(info.dimensions_m))
    local low = metres(table.unpack(info.bounds_m[1]))
    -- Studio's Front/Top GLB import stores artwork facing local -Z.
    -- Restore Foundry +Z while leaving catalog proxies in model axes.
    visual.CFrame = CFrame.new(low + visual.Size / 2) * CFrame.Angles(0,math.pi,0)
    visual.Anchored = true
    visual.CanCollide = false
    visual.CanTouch = false
    visual.CanQuery = false
    visual.Parent = model
    for _, box in ipairs(info.collision_boxes_m) do
        block(model,"Collision",metres(table.unpack(box.size)),metres(table.unpack(box.center)))
    end
    if info.threshold then
        local size = metres(table.unpack(info.threshold))
        local sill = block(model,"Oak threshold",size,Vector3.new(0,size.Y/2,0))
        sill.TopSurface = Enum.SurfaceType.Smooth
        sill.BottomSurface = Enum.SurfaceType.Smooth
        sill.Color = Color3.fromRGB(169,102,67)
        sill.Transparency = 0
    end
    if info.hinge then
        model:SetAttribute("HingeOffset",metres(table.unpack(info.hinge)))
    end
    if key == "village.path" then
        block(model,"Walking Surface",metres(2,.08,2),metres(0,.04,0))
    end
    decorate(model,key,visual)
    -- PrimaryPart keeps the ground origin when cloning a model.
    visual.PivotOffset = visual.CFrame:Inverse()
    model.PrimaryPart = visual
    return model
end

return function(library)
    assert(library and library:IsA("Model"), "Pass the imported Library model")
    local storage = game:GetService("ServerStorage")
    local title = "Cozy Village Starter Kit"
    assert(not workspace:FindFirstChild(title) and not storage:FindFirstChild(title), "Village already exists")
    local sources = {}
    for _, part in ipairs(library:GetDescendants()) do
        if part:IsA("MeshPart") then
            assert(not sources[part.Name], "Duplicate mesh " .. part.Name)
            sources[part.Name] = part
        end
    end
    local archive = folder(nil,title)
    local templates = {}
    for key, info in pairs(plan[1]) do
        local mesh = assert(sources[(key:gsub("%.","_"))], "Missing mesh " .. key)
        local obj = template(key,info,mesh)
        obj.Parent = archive:FindFirstChild(info.group) or folder(archive,info.group)
        templates[key] = obj
    end
    local root = Instance.new("Model")
    root.Name = title
    local demo = folder(root,"Demo Environment")
    local meadow = block(demo,"Meadow",metres(50,.4,32),metres(0,-.2,0))
    meadow.Transparency = 0
    meadow.Color = Color3.fromRGB(143,174,102)
    meadow.Material = Enum.Material.Grass
    local buildings = folder(demo,"Buildings")
    local rooms = {}
    for _, row in ipairs(plan[2]) do
        local key,x,y,z,yaw,label,building = table.unpack(row)
        local model = templates[key]:Clone()
        model:PivotTo(CFrame.new(metres(x,y,z)) * CFrame.Angles(0,math.rad(yaw),0))
        if label == "threshold" then
            model.Artwork.Size *= Vector3.new(1,1,.65)
            model["Walking Surface"].Size *= Vector3.new(1,1,.65)
        elseif label ~= "" then
            model.Artwork.SurfaceGui.TextLabel.Text = label
        end
        local group = plan[1][key].group
        local parent = demo
        if building ~= "" then
            if not rooms[building] then
                local room = Instance.new("Model")
                room.Name = building
                room.Parent = buildings
                rooms[building] = room
            end
            parent = rooms[building]
            if key == "lockhouse.entry" then
                parent.WorldPivot = model:GetPivot() * CFrame.new(metres(0,0,-2.6))
            end
        end
        model.Parent = parent:FindFirstChild(group) or folder(parent,group)
    end
    for _, room in pairs(rooms) do
        local copy = room:Clone()
        copy:PivotTo(CFrame.identity)
        copy.Parent = archive.Buildings
    end
    local guide = Instance.new("StringValue")
    guide.Name = "Documentation"
    guide.Value = "Templates are in ServerStorage. Duplicate into Demo Environment before Play. "
        .. "Toggle Configuration.Interactions or a model's Interactive attribute. "
        .. "Collect a letter at the red pillar, deliver to Orchard Post shelves and spend stamps at shops."
    guide.Parent = root
    local config = folder(root,"Configuration")
    config:SetAttribute("Interactions",true)
    local scripts = folder(root,"Scripts")
    script.Errands:Clone().Parent = scripts
    script.Controller:Clone().Parent = scripts
    local start = script.Start:Clone()
    start.Parent = scripts
    start.Enabled = true
    archive.Parent = storage
    library.Parent = storage
    root.Parent = workspace
    return root
end

