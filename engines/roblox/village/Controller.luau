-- One server controller for all installed objects. Session rewards never persist.
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local actions = {
    ["village.door"] = "Open",
    ["village.gate"] = "Open",
    ["village.storage"] = "Open",
    ["cupule.lamp"] = "Switch",
    ["pearbell.drop"] = "Collect mail",
    ["postroom.cubbies"] = "Deliver mail",
    ["petalshop.counter"] = "Buy roses (1 stamp)",
    ["jamleaf.cupboard"] = "Buy jam (1 stamp)",
    ["village.oven"] = "Buy bread (1 stamp)",
}
local goods = {
    ["petalshop.counter"] = "Roses",
    ["jamleaf.cupboard"] = "Jam",
    ["village.oven"] = "Bread",
}

local function transact(player, key)
    local stamps = player:GetAttribute("VillageStamps") or 0
    if key == "pearbell.drop" then
        player:SetAttribute("VillageMail",true)
    elseif key == "postroom.cubbies" and player:GetAttribute("VillageMail") then
        player:SetAttribute("VillageMail",false)
        player:SetAttribute("VillageStamps",math.min(99,stamps+1))
    elseif goods[key] and stamps > 0 then
        player:SetAttribute("VillageStamps",stamps-1)
        player:SetAttribute("VillagePurchase",goods[key])
    end
end

local function swing(model, key, opening)
    -- Recompute the hinge in world space to allow repositioning in edit mode.
    local lid = model:FindFirstChild("Lid")
    local moving = lid or model
    local closed = moving:GetPivot()
    local radius = (key == "village.door" and .63 or .98)/.28
    local offset = lid and CFrame.identity or CFrame.new(-radius,0,0)
    local angle = lid and -1.48 or -math.pi/2
    local driver = Instance.new("NumberValue")
    driver.Changed:Connect(function(value)
        local turn = lid and CFrame.Angles(value,0,0) or CFrame.Angles(0,value,0)
        moving:PivotTo(closed * offset * turn * offset:Inverse())
    end)
    local tween = TweenService:Create(driver,TweenInfo.new(.38,Enum.EasingStyle.Sine),
        {Value = opening and angle or -angle})
    tween.Completed:Once(function() driver:Destroy() end)
    tween:Play()
end

return function(root)
    local demo = root["Demo Environment"]
    local config = root.Configuration
    local nextUse = {}
    Players.PlayerRemoving:Connect(function(player) nextUse[player] = nil end)

    local function bind(model)
        local key = model:GetAttribute("FoundryId")
        if not key then return end
        local function enabled()
            return config:GetAttribute("Interactions") == true and model:GetAttribute("Interactive") == true
        end
        local function sync()
            for _, child in ipairs(model:GetDescendants()) do
                if child:IsA("Seat") then child.Disabled = not enabled() end
                if child:IsA("ProximityPrompt") then child.Enabled = enabled() end
            end
        end
        if not actions[key] and not model:FindFirstChildWhichIsA("Seat") then return end
        config:GetAttributeChangedSignal("Interactions"):Connect(sync)
        model:GetAttributeChangedSignal("Interactive"):Connect(sync)
        if not actions[key] then sync() return end
        local art = model.Artwork
        local prompt = Instance.new("ProximityPrompt")
        prompt.ObjectText = model.Name
        prompt.ActionText = actions[key]
        prompt.MaxActivationDistance = 9
        prompt.Parent = art
        sync()
        local ready = 0
        prompt.Triggered:Connect(function(player)
            local char = player.Character
            local human = char and char:FindFirstChildOfClass("Humanoid")
            local hrp = char and char:FindFirstChild("HumanoidRootPart")
            local now = os.clock()
            if not enabled() or not model:IsDescendantOf(demo) or not prompt.Enabled
                or not human or human.Health <= 0 or not hrp or not art.Anchored
                or now < ready or now < (nextUse[player] or 0)
                or (hrp.Position-art.Position).Magnitude > 9 then return end
            local filter = RaycastParams.new()
            filter.FilterType = Enum.RaycastFilterType.Exclude
            filter.FilterDescendantsInstances = {char,model}
            if workspace:Raycast(hrp.Position, art.Position-hrp.Position, filter) then return end
            nextUse[player] = now + .5
            ready = now + .5
            if actions[key] == "Open" then
                local opening = not model:GetAttribute("Open")
                swing(model,key,opening)
                model:SetAttribute("Open",opening)
                prompt.ActionText = opening and "Close" or "Open"
            elseif key == "cupule.lamp" then
                local light = art.Bulb.PointLight
                light.Enabled = not light.Enabled
            else
                transact(player,key)
            end
        end)
    end
    for _, obj in ipairs(demo:GetDescendants()) do
        if obj:IsA("Model") then bind(obj) end
    end
end

