#
# Description: Teleport player to last death location
# Called by: race:deaths/deathpoint/location
# Entity @s: Player
#
# Sound
#
execute at @s run playsound minecraft:entity.enderman.teleport master @a
#
# Particles at Previous location
#
execute at @s run particle minecraft:poof ~ ~ ~ 0.5 1 0.5 0.25 100 force
#
# Teleport
#
$execute in $(dimension) run tp @s $(x) $(y) $(z)
#
# Sound
#
execute at @s run playsound minecraft:entity.enderman.teleport master @a
#
# Particles at New location
#
execute at @s run particle minecraft:poof ~ ~ ~ 0.5 1 0.5 0.25 100 force
#
# Temporary Effects
#
effect give @s resistance 5 4 true
effect give @s fire_resistance 5 0 true
effect give @s regeneration 5 1 true