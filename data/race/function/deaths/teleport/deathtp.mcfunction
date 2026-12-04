#
# Description: Get player's last death location
# Called by: race:deaths/teleport/lastdeath
# Entity @s: Player
#
# Revoke advancement
#
advancement revoke @s only race:deathtp
#
# Get coordinates & dimension and store
#
data modify storage race:coords x set from entity @s LastDeathLocation.pos[0]
data modify storage race:coords y set from entity @s LastDeathLocation.pos[1]
data modify storage race:coords z set from entity @s LastDeathLocation.pos[2]
data modify storage race:coords dimension set from entity @s LastDeathLocation.dimension
#
# Call macro function with stored player location
#
function race:deaths/teleport/teleport with storage race:coords