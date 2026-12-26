-- Server-only demonstration economy. No client-controlled item names or prices.
local goods = {
    ["petalshop.counter"] = "Roses",
    ["jamleaf.cupboard"] = "Jam",
    ["village.oven"] = "Bread",
}

return function(player, key)
    local stamps = player:GetAttribute("VillageStamps") or 0
    if key == "pearbell.drop" then
        player:SetAttribute("VillageMail",true)
        return "Take your letter to the sorting shelves inside Orchard Post."
    elseif key == "postroom.cubbies" then
        if not player:GetAttribute("VillageMail") then
            return "Collect a letter at the red letter pillar first."
        end
        if stamps >= 99 then return "Spend a stamp before delivering more mail." end
        player:SetAttribute("VillageMail",false)
        player:SetAttribute("VillageStamps",stamps+1)
        return "Delivered! Spend a stamp on bread, jam or roses."
    elseif goods[key] then
        if stamps < 1 then return "Deliver mail to earn a stamp." end
        player:SetAttribute("VillageStamps",stamps-1)
        player:SetAttribute("VillagePurchase",goods[key])
        local inventory = "Village" .. goods[key]
        player:SetAttribute(inventory,(player:GetAttribute(inventory) or 0)+1)
        return goods[key] .. " collected. Stamps left: " .. (stamps-1)
    end
end

