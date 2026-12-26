local transact = require("./Errands")
local player = {}
function player:GetAttribute(key) return self[key] end
function player:SetAttribute(key,value) self[key] = value end

for _,shop in ipairs({"petalshop.counter","jamleaf.cupboard","village.oven"}) do
    transact(player,shop)
    assert((player.VillageStamps or 0) == 0)
    transact(player,"pearbell.drop")
    transact(player,"pearbell.drop")
    transact(player,"postroom.cubbies")
    transact(player,"postroom.cubbies")
    assert(player.VillageStamps == 1 and not player.VillageMail)
    assert(transact(player,"unlisted") == nil and player.VillageStamps == 1)
    transact(player,shop)
    transact(player,shop)
    assert(player.VillageStamps == 0)
end
assert(player.VillageBread == 1 and player.VillageJam == 1 and player.VillageRoses == 1)
player.VillageStamps = 99
transact(player,"pearbell.drop")
transact(player,"postroom.cubbies")
assert(player.VillageStamps == 99 and player.VillageMail)
print("Mail, repeat delivery, invalid shop, stamp cap and three purchases passed")

