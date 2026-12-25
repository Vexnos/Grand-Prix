'''
-----------------------------------------------
   File: checkpoints.py
Project: Ardonia Grand Prix Checkpoint Compiler
   Date: 2025-12-28
Authors: Vexnos, Mathmagician8191
-----------------------------------------------
'''
#-------Libraries-------
import json
import json5
import os
import shutil
from itertools import tee, islice, chain
from shared_functions import PORTALS, import_course, get_uuid

#-------Functions-------
# Function to check previous iterable by nosklo
def previous_and_next(some_iterable):
    prevs, items, nexts = tee(some_iterable, 3)
    prevs = chain([None], prevs)
    nexts = chain(islice(nexts, 1, None), [None])
    return zip(prevs, items, nexts)

def clear_folder(path):
    try:
        shutil.rmtree(path)
    except FileNotFoundError:
        pass
    os.makedirs(path)

def get_frame(checkpoint, nxt):
    if nxt is None:
        return "goal"
    elif checkpoint["dimension"] != "overworld":
        return "challenge"
    else:
        return "task"

def get_emoji(checkpoints, nxt, index):
    if len(checkpoints) - 1 == index:
        return "⚐"
    elif nxt["dimension"] == "the_nether":
        return "🔥"
    elif nxt["dimension"] == "the_end":
        return "⏼"
    else:
        return "☆"

# Compile Advancements
def compile_advancements(course):
    clear_folder(ADVANCEMENTS_PATH) # Delete old advancements
    for previous, checkpoint, nxt in previous_and_next(course["checkpoints"]):
        advancement = {
            "display": {
                "icon": {
                    "id": checkpoint['advancement_icon']
                },
                "title": {
                    "text": checkpoint['name'],
                    "type": "text",
                    "color": "#FFFF55"
                },
                "description": {
                    "text": checkpoint['description'],
                    "type": "text",
                    "color": "#FFFF55"
                },
                "frame": get_frame(checkpoint, nxt),
                "show_toast": True,
                "announce_to_chat": True,
                "hidden": False
            },
            "parent": f"race:checkpoints/{previous['id']}" if previous is not None else "race:root",
            "criteria": {
                f"reach_{checkpoint['id']}": {
                    "trigger": "minecraft:impossible"
                }
            }
        }
        if "custom_model_data" in checkpoint:
            advancement["display"]["icon"]["components"] = {
                "minecraft:custom_model_data": {
                    "floats": [
                        checkpoint["custom_model_data"]
                    ]
                }
            }
        if "potion_contents" in checkpoint:
            advancement["display"]["icon"]["components"] = {
                "potion_contents": checkpoint["potion_contents"],
                "enchantment_glint_override": True
            }
        if "banner_patterns" in checkpoint:
            advancement["display"]["icon"]["components"] = {
                "minecraft:banner_patterns": checkpoint["banner_patterns"]
            }
        with open(f"{ADVANCEMENTS_PATH}{checkpoint['id']}.json", "w") as file:
            json.dump(advancement, file, indent=4)

def compile_checkpoints(course):
    # Compile checkpoints.mcfunction
    checkpoints_lines = []
    for previous, checkpoint, nxt in previous_and_next(course["checkpoints"]):
        x, y, z = checkpoint["lodestone"] # Retrieve coordinates for each checkpoint
        y += 2
        if previous == None: # First checkpoint doesn't need to be verified
            # Normal Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 0..1 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard] run function race:checkpoints/{checkpoint['id']}")
            # Horse Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 2 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_horse] run function race:checkpoints/{checkpoint['id']}")
            # Nautilus Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 3 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_nautilus] run function race:checkpoints/{checkpoint['id']}")
            # Camel Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 4 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_camel] run function race:checkpoints/{checkpoint['id']}")
        elif nxt == None: # Finish Line needs special treatment
            # Normal Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 0..1 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard] if score @s checkpoints >= #max checkpoints run function race:checkpoints/{checkpoint['id']}")
            checkpoints_lines.append(f"execute if score #mode gamemode matches 0..1 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard] if score @s checkpoints < #max checkpoints run function race:notfinished")
            # Horse Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 2 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_horse] if score @s checkpoints >= #max checkpoints run function race:checkpoints/{checkpoint['id']}")
            checkpoints_lines.append(f"execute if score #mode gamemode matches 2 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_horse] if score @s checkpoints < #max checkpoints run function race:notfinished")
            # Nautilus Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 3 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_nautilus] if score @s checkpoints >= #max checkpoints run function race:checkpoints/{checkpoint['id']}")
            checkpoints_lines.append(f"execute if score #mode gamemode matches 3 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_nautilus] if score @s checkpoints < #max checkpoints run function race:notfinished")
            # Camel Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 4 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_camel] if score @s checkpoints >= #max checkpoints run function race:checkpoints/{checkpoint['id']}")
            checkpoints_lines.append(f"execute if score #mode gamemode matches 4 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_camel] if score @s checkpoints < #max checkpoints run function race:notfinished")
        else: # All checkpoints after the first checkpoint, but before Finish Line
            # Normal Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 0..1 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard] run function race:checkpoints/verify/{checkpoint['id']}")
            # Horse Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 2 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_horse] run function race:checkpoints/verify/{checkpoint['id']}")
            # Nautilus Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 3 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_nautilus] run function race:checkpoints/verify/{checkpoint['id']}")
            # Camel Mode
            checkpoints_lines.append(f"execute if score #mode gamemode matches 4 in minecraft:{checkpoint['dimension']} positioned {x} {y} {z} as @a[distance=..2,tag=!{checkpoint['id']},tag=!bodyguard,predicate=race:is_riding_camel] run function race:checkpoints/verify/{checkpoint['id']}")
    with open("data/race/function/checkpoints.mcfunction", "w") as file:
        file.write("\n".join(checkpoints_lines))

    # Clear old checkpoints if any exist
    clear_folder(CHECKPOINTS_PATH)
    os.makedirs(f"{CHECKPOINTS_PATH}/verify")
    os.makedirs(f"{CHECKPOINTS_PATH}/items")
    os.makedirs(f"{CHECKPOINTS_PATH}/mount_items")

    # Compile Individual Checkpoint Functions
    index = 1 # To track for compass emojis
    for previous, checkpoint, nxt in previous_and_next(course["checkpoints"]):
        x, y, z = checkpoint['lodestone']
        y += 2
        checkpoints_lines = ["# Set Spawnpoint"]
        checkpoints_lines.append(f"execute in minecraft:{checkpoint['dimension']} run spawnpoint @s {x} {y} {z}")
        checkpoints_lines.append("tellraw @s " + "{text:\"Spawnpoint Set!\",color:\"green\"}")
        checkpoints_lines.append(f"advancement grant @s only race:checkpoints/{checkpoint['id']}\n")
        checkpoints_lines.append("# Compasses")
        checkpoints_lines.append("clear @s compass")
        if nxt is None:
            checkpoints_lines.append("\n#Titles")
            checkpoints_lines.append(f"execute unless score #{checkpoint['id']} checkpoints matches 1.. as @s run function race:finish/win")
            checkpoints_lines.append(f"execute if score #{checkpoint['id']} checkpoints matches 1.. as @s run function race:finish/loser")
            checkpoints_lines.append("execute as @a at @s run playsound minecraft:ui.toast.challenge_complete master @s\n")
            checkpoints_lines.append("# Tags and Scoreboards")
            checkpoints_lines.append(f"scoreboard players set #{checkpoint['id']} checkpoints 1")
            checkpoints_lines.append(f"tag @s add {checkpoint['id']}\n")
            checkpoints_lines.append("# Resistance")
            checkpoints_lines.append("effect give @s resistance infinite 5 true")
        else:
            color = "gold"
            if nxt['dimension'] != "overworld":
                data = PORTALS[nxt['dimension']]
                x, y, z = data['lodestone']
                color = data['color']
                nxt_emoji = get_emoji(course["checkpoints"], nxt, index)
                checkpoints_lines.append("give @s compass[lodestone_tracker={target:{dimension:\"overworld\"" + f",pos:[I; {x}, {y}, {z}]" + "}},custom_name={text:\"" + f"{nxt_emoji} " + data['name'] + f" {nxt_emoji}\",color:\"" + color + "\",italic:false}]")
            if "color" in nxt:
                color = nxt['color']
            x, y, z = nxt['lodestone']
            nxt_emoji = get_emoji(course["checkpoints"], nxt, index)
            checkpoints_lines.append("give @s compass[lodestone_tracker={target:{dimension:\"" + nxt['dimension'] + f"\",pos:[I; {x}, {y}, {z}]" + "}},custom_name={text:\"" + f"{nxt_emoji} " + nxt['name'] + f" {nxt_emoji}\",color:\"" + color + "\",italic:false}]\n")
            checkpoints_lines.append("# Checkpoint score")
            checkpoints_lines.append("scoreboard players add @s checkpoints 1\n")
            if "items" in checkpoint:
                checkpoints_lines.append("# Items")
                checkpoints_lines.append(f"execute unless score #{checkpoint['id']} checkpoints matches 1.. run function race:checkpoints/items/{checkpoint['id']}\n")
                result = "\n".join(checkpoint["items"])
                with open(f"{CHECKPOINTS_PATH}items/{checkpoint['id']}.mcfunction", "w") as file:
                    file.write(result)
            if "mount_items" in checkpoint:
                checkpoints_lines.append("# Mount Specific Items")
                checkpoints_lines.append(f"execute unless score #{checkpoint['id']} checkpoints matches 1.. if score #mode gamemode matches 2..4 run function race:checkpoints/mount_items/{checkpoint['id']}\n")
                result = "\n".join(checkpoint["mount_items"])
                with open(f"{CHECKPOINTS_PATH}mount_items/{checkpoint['id']}.mcfunction", "w") as file:
                    file.write(result)
            checkpoints_lines.append("# Tags and Scoreboards")
            checkpoints_lines.append(f"scoreboard players set #{checkpoint['id']} checkpoints 1")
            checkpoints_lines.append(f"tag @s add {checkpoint['id']}\n")
            checkpoints_lines.append("# Titles")
            checkpoints_lines.append("title @s actionbar {text:\"Checkpoint!\",color:\"green\"}")
            checkpoints_lines.append(f"execute as @s at @s run playsound minecraft:entity.experience_orb.pickup master @s\n")

            # Catchup Mechanic
            checkpoints_lines.append("# Catchup Mechanic")
            checkpoints_lines.append(f"execute unless score #mode gamemode matches 2 run effect give @a[tag=!{checkpoint['id']},predicate=!race:is_in_{checkpoint['dimension']}] speed 40 1 false") # Give speed to players not in the same dimension
            checkpoints_lines.append(f"execute unless score #mode gamemode matches 2 run effect give @a[tag=!{checkpoint['id']},distance=35..74] speed 40 1 false")
            checkpoints_lines.append(f"execute unless score #mode gamemode matches 2 run effect give @a[tag=!{checkpoint['id']},distance=75..149] speed 60 2 false")
            checkpoints_lines.append(f"execute unless score #mode gamemode matches 2 run effect give @a[tag=!{checkpoint['id']},distance=150..299] speed 60 3 false")
            checkpoints_lines.append(f"execute unless score #mode gamemode matches 2 run effect give @a[tag=!{checkpoint['id']},distance=300..] speed 60 4 false")
            if previous is not None:
                checkpoints_lines.append(f"execute unless score #mode gamemode matches 2 run effect give @a[tag=!{checkpoint['id']},tag=!{previous['id']}] speed 60 4 false")

            # Catchup Mechanic for other modes
            checkpoints_lines.append(f"execute if score #mode gamemode matches 2 run effect give @a[tag=!{checkpoint['id']},distance=30..] luck 20 0 true")
            checkpoints_lines.append(f"execute if score #mode gamemode matches 4 run effect give @a[tag=!{checkpoint['id']},tag=president,distance=30..] luck 20 0 true")
            checkpoints_lines.append("\n# Clear death tps")
            checkpoints_lines.append("clear @s nether_star[custom_data={deathtp:yes}]")
            checkpoints_lines.append("kill @e[type=item,nbt={Item:{id:\"minecraft:nether_star\",components:{\"minecraft:custom_data\":{deathtp:\"yes\"}}}}]")
        with open(f"{CHECKPOINTS_PATH}{checkpoint['id']}.mcfunction", "w") as file:
            file.write("\n".join(checkpoints_lines))
        index += 1

    # Compile Verify Functions
    for previous, checkpoint, nxt in previous_and_next(course["checkpoints"]):
        if previous is None:
            continue
        result = []
        result.append(f"execute as @s[tag={previous['id']}] run function race:checkpoints/{checkpoint['id']}")
        result.append(f"execute as @s[tag=!{previous['id']}] run title @s actionbar [" + "{text:\"You have missed \",color:\"red\"},{text:\"" + previous['name'] + "!\",color:\"gold\",bold:true},{text:\" Go back!\",color:\"red\"}]")
        result.append(f"execute as @s[tag=!{previous['id']}] at @s run playsound minecraft:entity.ender_dragon.growl master @s")
        with open(f"{CHECKPOINTS_PATH}verify/{checkpoint['id']}.mcfunction", "w") as file:
            file.write("\n".join(result))

    # Compile Reset Checkpoints Function
    reset_lines = ["scoreboard players set @a checkpoints 0", "advancement revoke @a everything"]
    for checkpoint in course["checkpoints"]:
        reset_lines.append(f"scoreboard players set #{checkpoint['id']} checkpoints 0")
        reset_lines.append(f"tag @e remove {checkpoint['id']}")
    with open("data/race/function/resetcheckpoints.mcfunction", "w") as file:
        file.write("\n".join(reset_lines))

def compile_setup_function(course):
    # Create Setup Directory
    os.makedirs("data/race/function/setup/", exist_ok=True)

    # Create Forceloading Function
    last_iteration_index = len(course["checkpoints"]) - 1 # Check the max amount of checkpoints and take away 1 to detect the finish line
    setup = [f"scoreboard players set #max checkpoints {last_iteration_index}"] # List of lines for the setup.mcfunction
    place_checkpoints = ["kill @e[type=item_display]", "kill @e[type=text_display]"] # List of lines for the place_checkpoints.mcfunction
    for i, checkpoint in enumerate(course["checkpoints"]):
        x, y, z = checkpoint["lodestone"] # Retrieve coordinates for each checkpoint
        setup.append(f"execute in minecraft:{checkpoint['dimension']} run forceload add {x} {z}") # Forceload each checkpoint area
        place_checkpoints.append(f"execute in minecraft:{checkpoint['dimension']} run setblock {x} {y} {z} lodestone replace") # Place lodestones
        if i == last_iteration_index: # If finish line is detected, use different text and color
            glow_color = "16777045"
            text_color = "yellow"
            text_name = "Finish Line"
        else:
            glow_color = "65280"
            text_color = "green"
            text_name = "Checkpoint"
        y += 3.1875 # Increase Y level for item and text displays
        # Text Display
        place_checkpoints.append(f"execute in minecraft:{checkpoint['dimension']} run summon text_display {x} {y} {z} " + "{Invulnerable:1b,alignment:\"center\",background:0,billboard:\"center\",default_background:1b,glow_color_override:0,height:0.0f,interpolation_duration:0,line_width:200,see_through:0b,shadow:0b,shadow_radius:0.0f,shadow_strength:1.0f,teleport_duration:0,text:{color:\"" + text_color + "\",text:\"" + text_name + "\"},text_opacity:-1b,transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[1.0f,1.0f,1.0f],translation:[0.0f,0.0f,0.0f]},view_range:0.99647886f,width:0.0f}")
        y += 0.4375
        # Item Display
        place_checkpoints.append(f"execute in minecraft:{checkpoint['dimension']} run summon item_display {x} {y} {z} " + "{Glowing:1b,Invulnerable:1b,Rotation:[0.0f,0.0f],billboard:\"center\",glow_color_override:" + glow_color + ",height:0.0f,interpolation_duration:0,item:{count:1,id:\"minecraft:nether_star\"},item_display:\"ground\",shadow_radius:0.0f,shadow_strength:1.0f,teleport_duration:0,transformation:{left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[1.0f,1.0f,1.0f],translation:[0.0f,0.0f,0.0f]},view_range:1.0f,width:0.0f}")
    # Remove Forceloads
    place_checkpoints.append("forceload remove all")
    place_checkpoints.append("execute in minecraft:overworld run forceload add -302 -4283")
    place_checkpoints.append("execute as @a at @s run playsound minecraft:entity.experience_orb.pickup master @s")
    place_checkpoints.append('title @a actionbar {text:"' + f'{course["name"]} Setup Complete!' + '",color:"green"}')
    setup.append("schedule function race:setup/place_checkpoints 10s") # Schedule the place_checkpoints function after 10s
    # Write to files
    with open("data/race/function/setup/setup.mcfunction", "w") as file:
        file.write("\n".join(setup))
    with open("data/race/function/setup/place_checkpoints.mcfunction", "w") as file:
        file.write("\n".join(place_checkpoints))

    # Create Start Line
    result = []
    x, y, z = course["start_coordinates"]
    result.append(f"tp @a {x} {y} {z}")
    result.append(f"setworldspawn {x} {y} {z}")
    result.append(f"spawnpoint @a {x} {y} {z}")
    x, z = course["worldborder_center"]
    result.append(f"worldborder center {x} {z}")
    size = course["worldborder_size"]
    result.append(f"worldborder set {size}")
    with open("data/race/function/start/worldborder.mcfunction", "w") as file:
        file.write("\n".join(result))

    # First Compass
    result = []
    first_checkpoint = course["checkpoints"][0]
    color = "gold"
    if "color" in first_checkpoint:
        color = first_checkpoint['color']
    if first_checkpoint['dimension'] != "overworld":
        data = PORTALS[first_checkpoint['dimension']]
        x, y, z = data['lodestone']
        color = data['color']
        nxt_emoji = get_emoji(course["checkpoints"], first_checkpoint, 0)
        result.append("give @s compass[lodestone_tracker={target:{dimension:\"overworld\"" + f",pos:[I; {x}, {y}, {z}]" + "}},custom_name={text:\"" + f"{nxt_emoji} " + data['name'] + f" {nxt_emoji}\",color:\"" + color + "\",italic:false}]")
    x, y, z = first_checkpoint['lodestone']
    checkpoint_emoji = get_emoji(course["checkpoints"], first_checkpoint, 0)
    result.append("give @a compass[lodestone_tracker={target:{dimension:\"" + first_checkpoint['dimension'] + f"\",pos:[I; {x}, {y}, {z}]" + "}},custom_name={text:\"" + f"{checkpoint_emoji} " + first_checkpoint['name'] + f" {checkpoint_emoji}\",color:\"" + color + "\",italic:false}]")
    if len(course["initial_items"]) > 0:
        for item in course["initial_items"]:
            result.append(item)
    with open("data/race/function/start/firstcompass.mcfunction", "w") as file:
        file.write("\n".join(result))

def import_players(path="players.json5"):
    # Try to open players.json5 if it exists
    try:
        with open(path, "r") as file:
            players = json5.load(file)
    except FileNotFoundError: # if players.json5 doesn't exist, give up
        print("Error: players.json5 doesn't exist. Please create a players.json5 according to the README")
        return

    dirty = False # False = no changes

    if players is not None: # check players isn't empty
        for player in players:
            if "uuid" not in player or player["uuid"] is None: # Check if the UUID key is populated
                player_data = get_uuid(player["name"]) # Get player UUID
                dirty = True # True = file changes
                sections = convert_hex_to_decimal(player_data)
                player["uuid"] = sections
        if dirty:
            with open(path, "w") as file:
                json5.dump(players, file, indent=4)
        return players

def convert_hex_to_decimal(uuid):
    sections = []
    for x in range(0, 32, 8): # Iterate from 0 to 32 in steps of 8
        section = uuid[x:x+8] # Split the uuid into four 8 sized strings
        section = int(section, 16) # Convert Hexadecimal to Decimal
        if section >= 2 ** 31: # Sign integers
            section -= 2 ** 32
        sections.append(section) # Append results and return
    return sections

def compile_nautilus(players):
    spawn_lines = []
    teleport_lines = ["advancement revoke @s only race:mount/nautilus_teleport"]
    for player in players:
        armor = "copper"
        if "armor" in player:
            armor = player["armor"]
        spawn_lines.append(f"execute at {player['name']} run summon nautilus ~ ~ ~ " + "{CustomName:{text:\"" + player['name'] + "'s Nautilus\"},Invulnerable:1b,Owner:[I;" + ",".join(str(id) for id in player['uuid']) + "],equipment:{saddle:{id:\"minecraft:saddle\",count:1},body:{id:\"minecraft:" + armor + "_nautilus_armor\",count:1}},drop_chances:{body:0.000,saddle:0.000},attributes:[{id:\"minecraft:movement_speed\",base:10},{id:\"minecraft:max_health\",base:1024},{id:\"minecraft:water_movement_efficiency\",base:0}],Health:1024}")
        teleport_lines.append(f"execute if entity @s[name={player['name']}] run kill @e[type=nautilus,nbt=" + "{Owner:[I;" + ",".join(str(id) for id in player['uuid']) + "]}]")
        teleport_lines.append(f"execute if entity @s[name={player['name']}] run summon nautilus ~ ~ ~ " + "{CustomName:{text:\"" + player['name'] + "'s Nautilus\"},Invulnerable:1b,Owner:[I;" + ",".join(str(id) for id in player['uuid']) + "],equipment:{saddle:{id:\"minecraft:saddle\",count:1},body:{id:\"minecraft:" + armor + "_nautilus_armor\",count:1}},drop_chances:{body:0.000,saddle:0.000},attributes:[{id:\"minecraft:movement_speed\",base:10},{id:\"minecraft:max_health\",base:1024},{id:\"minecraft:water_movement_efficiency\",base:0}],Health:1024}")
    teleport_lines.append("\ngive @s nautilus_shell[custom_name={text:\"Teleport Nautilus\",italic:false,color:\"aqua\"},enchantment_glint_override=true,consumable={consume_seconds:0.05,animation:none,has_consume_particles:false},use_cooldown={seconds:1,cooldown_group:\"teleport_nautilus\"},max_stack_size=2,custom_data={teleporter:yes}]")
    teleport_lines.append("\nexecute as @s at @s run playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 100 0")
    with open("data/race/function/start/spawn_nautili.mcfunction", "w") as file:
        file.write("\n".join(spawn_lines))
    with open("data/race/function/mount/teleportnautilus.mcfunction", "w") as file:
        file.write("\n".join(teleport_lines))

#-------Constants-------
# Paths
ADVANCEMENTS_PATH = "data/race/advancement/checkpoints/"
CHECKPOINTS_PATH = "data/race/function/checkpoints/"

#-------Main-Routine-------
if __name__ == "__main__":
    # Get player UUIDs
    players = import_players()
    
    # Import course from json5
    course = import_course()
    
    # Generate Course
    if course is not None:
        compile_advancements(course)
        compile_setup_function(course)
        compile_checkpoints(course)
    
    # Generate Nautilus Functions
    if players is not None:
        compile_nautilus(players)

    print(f'Course {course["name"]} successfully generated.')