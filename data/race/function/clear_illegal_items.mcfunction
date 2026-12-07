#
# Description: Clear illegal items from inventories
# Called by: Player
# Entity @s: Player
#
# Revoke advancement
#
advancement revoke @s only race:illegal_item_detection
#
# Clear Items
#
clear @s #race:resource_blocks
clear @s #minecraft:boats
clear @s elytra
clear @s saddle
#
# Tellraw & Sound
#
tellraw @s {text:"<WARNING> You had some illegal items in your inventory, they have been cleared.",color:"red"}
execute at @s run playsound minecraft:block.note_block.didgeridoo master @s ~ ~ ~ 100 0