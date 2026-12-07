# function race:checkpoints/safezones
execute if score #mode gamemode matches 1 run effect give @a[tag=president] glowing infinite 0 true
execute if score #mode gamemode matches 4 run effect give @a[tag=president] glowing infinite 0 true
execute if score #mode gamemode matches 4 run effect give @a[tag=bodyguard] speed infinite 4 true
execute if score #mode gamemode matches 4 as @a[tag=president,predicate=race:is_riding_camel] at @s run function race:president/passive_regen
execute if score #startline phase matches 1 run effect give @a saturation infinite 0 true
execute if score #startline phase matches 1 run effect give @a regeneration infinite 1 true

execute as @e[type=nautilus,predicate=race:is_nautilus_in_water] run kill @s

execute as @a[scores={sugarcane_mined=1..}] run scoreboard players set @s sugarcane_mined 0

# Loop the function
schedule function race:main_10t 10t