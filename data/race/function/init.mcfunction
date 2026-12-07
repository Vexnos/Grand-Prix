# Teams
team add blue "Blue"
team modify blue friendlyFire true
team modify blue color blue

team add red "Red"
team modify red friendlyFire true
team modify red color red

team add yellow "Yellow"
team modify yellow friendlyFire true
team modify yellow color yellow

team add green "Green"
team modify green friendlyFire true
team modify green color green

# Horse Teams (Up to 8 Players)
team add 1
team modify 1 friendlyFire false
team modify 1 color reset

team add 2
team modify 2 friendlyFire false
team modify 2 color reset

team add 3
team modify 3 friendlyFire false
team modify 3 color reset

team add 4
team modify 4 friendlyFire false
team modify 4 color reset

team add 5
team modify 5 friendlyFire false
team modify 5 color reset

team add 6
team modify 6 friendlyFire false
team modify 6 color reset

team add 7
team modify 7 friendlyFire false
team modify 7 color reset

team add 8
team modify 8 friendlyFire false
team modify 8 color reset

# Scoreboards
scoreboard objectives add checkpoints dummy
scoreboard objectives add health health {"text":"❤","color":"red"}
scoreboard objectives add countdown dummy
scoreboard objectives add deaths deathCount
scoreboard objectives add timer dummy
scoreboard objectives add gamemode dummy
scoreboard objectives add start trigger
scoreboard objectives add reset trigger
scoreboard objectives add phase dummy
scoreboard objectives add ability dummy
scoreboard objectives add death_cooldown minecraft.custom:time_since_death
scoreboard objectives add kills minecraft.killed:minecraft.player
scoreboard objectives add sugarcane_mined minecraft.mined:minecraft.sugar_cane
scoreboard objectives setdisplay below_name health
scoreboard players set #countdown countdown 0

# Forceload the Sign
execute in minecraft:overworld run forceload add -302 -4283

# Main
function race:main_10t