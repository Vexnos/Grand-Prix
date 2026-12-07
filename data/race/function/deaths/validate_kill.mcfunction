#
# Description: Validate a player has killed another player and not themself
# Called by: Player
# Entity @s: Player
#
# Revoke advancement
#
advancement revoke @s only race:validate_kill
#
# Increase score
#
scoreboard players add @s kills 1