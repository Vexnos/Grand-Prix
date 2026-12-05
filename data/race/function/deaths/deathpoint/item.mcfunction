#
# Description: Give player item to tp to last death
# Called by: race:main
# Entity @s: Player
#
# Give Item
#
give @s nether_star[custom_name={text:"TP to Last Death",color:"green",italic:false},custom_data={deathtp:"yes"},consumable={animation:trident,consume_seconds:0.05},max_stack_size=1]
#
# Tellraw
#
tellraw @s [{text:"You have unlocked the ability to teleport to your last ",color:"gray"},{text:"Death Point",color:"green",underlined:true}]
#
# Sound
#
execute at @s run playsound minecraft:entity.arrow.hit_player master @s