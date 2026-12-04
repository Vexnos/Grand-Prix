#
# Description: Teleport player to last death location
# Called by: race:deaths/teleport/deathtp
# Entity @s: Player
#
$execute in $(dimension) run tp @s $(x) $(y) $(z)
#
# Temporary Effects
#
effect give @s resistance 5 4 true
effect give @s fire_resistance 5 0 true
effect give @s regeneration 5 1 true