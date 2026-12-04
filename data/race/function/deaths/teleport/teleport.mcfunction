#
# Description: Teleport player to last death location
# Called by: race:deaths/teleport/deathtp
# Entity @s: Player
#
$execute in $(dimension) run tp @s $(x) $(y) $(z)