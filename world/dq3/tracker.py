from __future__ import annotations
from typing import Any

import re


# The latest overworld map tracker index
latest_overworld = 0

# Gets the map from the area prefix 'C', for big towns and castles
def get_map_castle(area_id, map_type, map_id, map_section):
    if area_id == "01": # Aliahan
        if map_type == "R":
            if map_id == "01": # Aliahan Castle
                if map_section == "02":
                    return 3
                if map_section in ("03", "04"):
                    return 5
                return 4
            if map_id in ("07", "08"): # Well
                return 2
        return 1
    if area_id == "02": # Romaria
        if map_type == "R":
            if map_id == "01": # Romaria Castle
                if map_section == "02":
                    return 26
                if map_section in ("03", "05"):
                    return 25
                if map_section in ("04", "06"):
                    return 24
                if map_section == "07":
                    return 28
                return 27
            if map_id == "05": # Monster Arena
                return 23
        return 22
    if area_id == "03": # Ibis
        if map_type == "R":
            if map_id == "01": # Palace of Ibis
                if map_section in ("02", "07"):
                    return 58
                if map_section == "03":
                    return 57
                if map_section == "04":
                    return 62
                if map_section == "05":
                    return 63
                if map_section == "06":
                    return 60
                if map_section == "08":
                    return 61
                return 59
            if map_id == "04": # Monster Arena
                return 56
        return 55
    if area_id == "04": # Portoga
        if map_type == "R":
            if map_id == "01": # Portoga Castle
                return 73
        return 72
    if area_id == "05": # Alltrades Abbey
        if map_type == "R":
            if map_id == "01":
                return 82
            if map_id == "02":
                return 84
        return 83
    if area_id == "06": # Jipang
        if map_type == "R":
            if map_id == "01": # Pimiko's Palace
                return 94
            if map_id == "06": # Well
                return 95
            if map_id == "07": # Monster Arena
                return 96
        return 93
    if area_id == "07": # Edina Castle
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 47
                if map_section == "03":
                    return 50
                if map_section == "04":
                    return 51
                return 48
        return 49
    if area_id == "08": # Manoza
        if map_type == "R":
            if map_id == "01": # Manoza Castle
                if map_section == "02":
                    return 163
                if map_section == "03":
                    return 162
                if map_section == "04":
                    return 165
                if map_section in ("05", "06", "07"):
                    return 166
                return 164
            if map_id == "07": # Monster Arena
                return 161
        return 160
    if area_id == "09": # Castle of the Dragon Queen
        if map_type == "R":
            if map_id == "01":
                if map_section in ("04", "05"):
                    return 99
                return 100
        return 101
    if area_id == "10": # Tantegel
        if map_type == "F":
            if map_id == "02": # Tantegel Castle
                return 197
        if map_type == "R":
            if map_id == "01": # Tantegel Castle (a lot of R## are also the Castle for some reasons)
                if map_section == "02":
                    return 194
                return 196
            if map_id == "02":
                return 195
            if map_id == "03":
                return 198
            if map_id == "04":
                return 199
        return 193
    if area_id == "11": # Cantlin
        if map_type == "R":
            if map_id == "04": # Monster Arena
                return 222
        return 221
    if area_id == "12": # Cloudsgate Citadel
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 114
        return 113
    return 0

# Gets the map from the area prefix 'T', for medium and small towns
def get_map_town(area_id, map_type, map_id, map_section):
    if area_id == "01": # Reeve
        return 6
    if area_id == "02": # Khoryv
        return 32
    if area_id == "03": # Norvik
        return 33
    if area_id == "04": # Asham
        return 53
    if area_id == "05": # Baharata
        return 79
    if area_id == "06": # Lanson
        return 175
    if area_id == "07": # Persistence
        return 122
    if area_id == "08": # Damdara
        return 219
    if area_id == "09": # Kol
        return 214
    if area_id == "10": # Rimuldar
        return 225
    if area_id == "11": # Faerie Village
        if map_type == "R":
            if map_id == "01":
                return 35
        return 34
    if area_id == "12": # Mur
        return 86
    if area_id == "13": # Theddon
        return 136
    if area_id == "14": # Lozamii
        return 174
    if area_id == "15": # Merchantburg
        return 134
    if area_id == "16": # Pirates' Den
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 131
                return 130
            if map_id == "02":
                return 133
        return 132
    return 0

# Gets the map from the area prefix 'H', for normal areas without enemies
def get_map_common(area_id, map_type, map_id, map_section):
    if area_id == "01": # Little Shrine
        return 14
    if area_id == "02": # Shrine of the Plains
        return 7
    if area_id == "03": # Shrine of Promise
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 21
        return 20
    if area_id == "04": # Romarian Outpost
        if map_type == "R":
            if map_id == "01":
                if map_section == "03":
                    return 31
        return 30
    if area_id == "05": # Portoga Lighthouse
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 76
                if map_section == "03":
                    return 75
                if map_section == "04":
                    return 74
        return 77
    if area_id == "06": # Desert Shrine
        return 54
    if area_id == "07": # Nordy's Grotto
        return 52
    if area_id == "08": # Wayfarer's Shrine
        return 135
    if area_id == "09": # Wayfarer's Inn
        return 85
    if area_id == "10": # Wayfarer's Chapel
        return 159
    if area_id == "11": # Teleportal Shrine
        return 121
    if area_id == "12": # Shallows Shrine
        return 180
    if area_id == "13": # Shrine of the Dwarf
        return 92
    if area_id == "14": # Olivia's Promontary
        return 78
    if area_id == "15": # Shrine of Shackles
        return 183
    if area_id == "16": # Shrine of the Everbird
        return 171
    if area_id == "17": # Grimland
        if map_type == "R":
            if map_id == "01":
                return 172
        return 173
    if area_id == "18": # Necrogond Shrine
        if map_type == "R":
            if map_id == "01":
                return 146
        return 147
    if area_id == "19": # Spirit Spring
        return 123
    if area_id == "20": # Pit of Giaga
        return 148
    if area_id == "21": # West Tantegel Harbour
        return 192
    if area_id == "22": # Galen's House
        if map_type == "R":
            if map_id == "01":
                return 200
            if map_id == "02":
                return 202
        return 201
    if area_id == "23": # Quagmire Cave
        return 215
    if area_id == "24": # Shrine of the Spirit
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 223
        return 224
    if area_id == "25": # Sanctum
        return 220
    if area_id == "26": # Mt. Necrogond
        return 137
    if area_id == "27": # Romarian Road
        return 29
    if area_id == "28": # Promontory Passage (first area)
        return 8
    return 0

# Gets the map from the area prefix 'D', for dungeons/areas with enemies
def get_map_dungeon(area_id, map_type, map_id, map_section):
    if area_id == "01": # Promontory Passage
        return 8
    if area_id == "02": # Dreamer's Tower
        if map_type == "R":
            if map_id == "02":
                return 11
            if map_id == "03":
                return 10
            if map_id == "04":
                return 9
            if map_id == "05":
                if map_section == "01":
                    return 13
        return 12
    if area_id == "03": # Path of Promise
        if map_type == "R":
            if map_id == "02":
                return 16
            if map_id == "03":
                return 17
            if map_id == "04":
                if map_section == "02":
                    return 18
                return 19
        return 15
    if area_id == "04": # Skyfell Tower
        if map_type == "R":
            if map_id == "02":
                return 45
            if map_id == "03":
                return 44
            if map_id == "04":
                return 43
            if map_id == "05":
                return 42
            if map_id == "06":
                return 41
        return 46
    if area_id == "05": # Underground Lake
        if map_type == "R":
            if map_id == "02":
                if map_section == "02":
                    return 38
                return 37
            if map_id == "03":
                return 39
            if map_id == "04":
                return 40
        return 36
    if area_id == "06": # Pyramid
        if map_type == "R":
            if map_id == "01":
                return 68
            if map_id == "02":
                return 67
            if map_id == "03":
                return 66
            if map_id == "04":
                return 65
            if map_id == "05":
                return 64
            if map_id == "06":
                return 70
            if map_id == "07":
                return 71
        return 69
    if area_id == "07": # Kidnapper's Cave
        if map_type == "R":
            if map_id == "02":
                return 81
        return 80
    if area_id == "08": # Tower of Transcendence
        if map_type == "R":
            if map_id == "02":
                return 90
            if map_id == "03":
                return 89
            if map_id == "04":
                return 88
            if map_id == "05":
                return 87
        return 91
    if area_id == "09": # Gaia's Navel
        if map_type == "R":
            if map_id == "01":
                if map_section in ("02", "03"):
                    return 177
            if map_id == "02":
                return 177
            if map_id == "03":
                return 178
            if map_id == "04":
                return 179
        return 176
    if area_id == "10": # Orochi's Lair
        if map_type == "R":
            if map_id == "02":
                return 98
        return 97
    if area_id == "11": # Fifer's Spire
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 128
            if map_id == "02":
                return 127
            if map_id == "03":
                return 126
            if map_id == "04":
                return 125
            if map_id == "05":
                return 124
        return 129
    if area_id == "12": # Manoza Cave
        if map_type == "R":
            if map_id == "02":
                return 168
            if map_id == "03":
                return 169
            if map_id == "04":
                return 170
        return 167
    if area_id == "13": # Ghost Ship
        if map_type == "R":
            if map_id == "02":
                return 182
        return 181
    if area_id == "14": # Maw of the Necrogond
        if map_type == "R":
            if map_id == "02":
                return 144
            if map_id == "03":
                if map_section == "02":
                    return 142
                if map_section == "03":
                    return 141
                return 143
            if map_id == "04":
                return 140
            if map_id == "05":
                return 139
            if map_id == "06":
                return 138
        return 145
    if area_id == "15": # Baramos' Lair
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 151
                if map_section == "03":
                    return 152
                if map_section == "04":
                    return 153
                if map_section == "05":
                    return 150
                return 154
            if map_id == "02":
                if map_section == "02":
                    return 158
                if map_section == "03":
                    return 157
                return 156
            if map_id in ("03", "04"):
                return 149
        return 155
    if area_id == "16": # Talontear Tunnel
        if map_type == "R":
            if map_id == "02":
                return 204
            if map_id == "03":
                return 205
        return 203
    if area_id == "17": # Craggy Cave
        if map_type == "R":
            if map_id == "02":
                if map_section == "02":
                    return 218
                return 217
        return 216
    if area_id == "18": # Tower of Rubiss
        if map_type == "R":
            if map_id == "01":
                if map_section in ("07", "08"):
                    return 212
            if map_id == "02":
                return 211
            if map_id == "03":
                return 210
            if map_id == "04":
                if map_section == "02":
                    return 208
                return 209
            if map_id == "05":
                if map_section == "02":
                    return 206
                return 207
        return 213
    if area_id == "19": # Zoma's Citadel
        if map_type == "R":
            if map_id == "01":
                return 227
            if map_id == "02":
                return 228
            if map_id == "03":
                if map_section == "03":
                    return 229
                return 230
            if map_id == "04":
                return 231
            if map_id == "05":
                return 232
        return 226
    if area_id == "20": # ??? (postgame dungeon)
        if map_type == "R":
            if map_id == "01":
                return 103
            if map_id == "02":
                return 104
            if map_id == "03":
                return 105
            if map_id == "04":
                if map_section == "02":
                    return 111
                return 106
            if map_id == "05":
                if map_section == "02":
                    return 108
                if map_section == "03":
                    return 110
                if map_section == "04":
                    return 112
                return 107
            if map_id == "06":
                return 109
        global latest_overworld
        latest_overworld = 102
        return 102
    if area_id == "21": # Citadel Tower
        if map_type == "R":
            if map_id == "01":
                if map_section == "02":
                    return 119
            if map_id == "02":
                return 118
            if map_id == "03":
                return 117
            if map_id == "04":
                return 116
            if map_id == "05":
                return 115
        return 120
    if area_id == "22": # Temple of Trials
        if map_type == "R":
            if map_id == "02":
                return 185
            if map_id == "03":
                return 186
            if map_id == "04":
                return 187
            if map_id == "05":
                return 188
            if map_id == "06":
                return 189
            if map_id == "07":
                return 190
        return 184
    return 0

# Gets the map from the area prefix 'S', for special areas (personality dreams)
def get_map_special(area_id, map_type, map_id, map_section):
    return 1 # No map for those areas, defaults to Aliahan

# Gets the map from the area prefix 'Y', for secret spots in the overworld
def get_map_secret(area_id, map_type, map_id, map_section):
    return latest_overworld # The same overworld where this secret spot is


# Selects the correct get_map function based on the given area type
map_mapping: dict[str, function] = {
    "C": get_map_castle,
    "T": get_map_town,
    "H": get_map_common,
    "D": get_map_dungeon,
    "S": get_map_special,
    "Y": get_map_secret,
}


# Extracts the map id from the given data
# Gets in order: area type, area id, map type, map id, map section
def extract_id(data: Any) -> tuple[str, str, str, str, str] | None:
    map_id = data[8:] if len(data) > 8 else ""
    match = re.match(r"([A-Z])(\d{2})([A-Z])(\d{2})(\d{2})", map_id)
    return match.groups() if match else None


# Converts the given data map id into the map index used by trackers
def map_page_index(data: Any) -> int:
    global latest_overworld
    if data == "MAPLIST_FIELD1":
        latest_overworld = 0
        return 0
    if data == "MAPLIST_FIELD2":
        latest_overworld = 191
        return 191
    extracted_map = extract_id(data)
    if extracted_map is None:
        return 0
    area_type, area_id, map_type, map_id, map_section = extracted_map
    get_map_function = map_mapping.get(area_type)
    if get_map_function is None:
        return 0
    return get_map_function(area_id, map_type, map_id, map_section)


# Defines the configurable options for the tracker_world field

TRACKER_MAP: dict[str, Any] = {
    # Settings key used to load the Map Pack, see world.DQ3Settings.TrackerPackPath
    "external_pack_key": "tracker_pack_path",
    # Path to maps.json in the pack
    "map_page_maps": "maps/maps.json",
    # Path to locations.json in the pack
    "map_page_locations": "locations/locations.json",
    # The data storage key used to track changing maps automatically
    "map_page_setting_key": "Slot:{player}:Current Map",
    # Gets the current map id with this function to change maps automatically
    "map_page_index": map_page_index,
    # Define maps groups when changing maps manually
    "map_page_groups": [
        ('Overworld Map', ['overworld_map']),
        ('Aliahan Continent', [
            ('Aliahan', [
                ('Town', ['aliahan_continent_aliahan_town']),
                ('Well', ['aliahan_continent_aliahan_well']),
                ('Aliahan Castle', [
                    ('2F', ['aliahan_continent_aliahan_aliahan_castle_2f']),
                    ('1F', ['aliahan_continent_aliahan_aliahan_castle_1f']),
                    ('B1', ['aliahan_continent_aliahan_aliahan_castle_b1'])])]),
            ('Reeve', ['aliahan_continent_reeve']),
            ('Shrine of the Plains', ['aliahan_continent_shrine_of_the_plains']),
            ('Promontory Passage', ['aliahan_continent_promontory_passage']),
            ("Dreamer's Tower", [
                ('4F', ['aliahan_continent_dreamer_s_tower_4f']),
                ('3F', ['aliahan_continent_dreamer_s_tower_3f']),
                ('2F', ['aliahan_continent_dreamer_s_tower_2f']),
                ('1F', ['aliahan_continent_dreamer_s_tower_1f']),
                ('B1', ['aliahan_continent_dreamer_s_tower_b1'])]),
            ('Little Shrine', ['aliahan_continent_little_shrine']),
            ('Path of Promise', [
                ('Exterior', ['aliahan_continent_path_of_promise_exterior']),
                ('B1', ['aliahan_continent_path_of_promise_b1']),
                ('B2', ['aliahan_continent_path_of_promise_b2']),
                ('B3 (Hole)', ['aliahan_continent_path_of_promise_b3_hole']),
                ('B3 (Exit)', ['aliahan_continent_path_of_promise_b3_exit'])])]),
        ('Northwest Region', [
            ('Shrine of Promise', [
                ('Exterior', ['northwest_region_shrine_of_promise_exterior']),
                ('B1', ['northwest_region_shrine_of_promise_b1'])]),
            ('Romaria', [
                ('Town', ['northwest_region_romaria_town']),
                ('Monster Arena', ['northwest_region_romaria_monster_arena']),
                ('Romaria Castle', [
                    ('West Tower', ['northwest_region_romaria_romaria_castle_west_tower']),
                    ('East Tower', ['northwest_region_romaria_romaria_castle_east_tower']),
                    ('2F', ['northwest_region_romaria_romaria_castle_2f']),
                    ('1F', ['northwest_region_romaria_romaria_castle_1f']),
                    ('B1', ['northwest_region_romaria_romaria_castle_b1'])])]),
            ('Romarian Road', ['northwest_region_romarian_road']),
            ('Romarian Outpost', [
                ('Exterior', ['northwest_region_romarian_outpost_exterior']),
                ('Passage', ['northwest_region_romarian_outpost_passage'])]),
            ('Khoryv', ['northwest_region_khoryv']),
            ('Norvik', ['northwest_region_norvik']),
            ('Faerie Village', [
                ('Village', ['northwest_region_faerie_village_village']),
                ('Faerie Queen House', ['northwest_region_faerie_village_faerie_queen_house'])]),
            ('Underground Lake', [
                ('B1', ['northwest_region_underground_lake_b1']),
                ('B2', ['northwest_region_underground_lake_b2']),
                ('B2 (Loop)', ['northwest_region_underground_lake_b2_loop']),
                ('B3', ['northwest_region_underground_lake_b3']),
                ('B4', ['northwest_region_underground_lake_b4'])]),
            ('Skyfell Tower', [
                ('6F', ['northwest_region_skyfell_tower_6f']),
                ('5F', ['northwest_region_skyfell_tower_5f']),
                ('4F', ['northwest_region_skyfell_tower_4f']),
                ('3F', ['northwest_region_skyfell_tower_3f']),
                ('2F', ['northwest_region_skyfell_tower_2f']),
                ('1F', ['northwest_region_skyfell_tower_1f'])]),
            ('Edina Castle', [
                ('2F', ['northwest_region_edina_castle_2f']),
                ('1F', ['northwest_region_edina_castle_1f']),
                ('Surroundings', ['northwest_region_edina_castle_surroundings']),
                ('B1', ['northwest_region_edina_castle_b1']),
                ('B1 (Secret Room)', ['northwest_region_edina_castle_b1_secret_room'])])]),
        ('Great Desert Region', [
            ("Nordy's Grotto", ['great_desert_region_nordy_s_grotto']),
            ('Asham', ['great_desert_region_asham']),
            ('Desert Shrine', ['great_desert_region_desert_shrine']),
            ('Ibis', [
                ('Town', ['great_desert_region_ibis_town']),
                ('Monster Arena', ['great_desert_region_ibis_monster_arena']),
                ('Palace of Ibis', [
                    ('3F', ['great_desert_region_ibis_palace_of_ibis_3f']),
                    ('2F', ['great_desert_region_ibis_palace_of_ibis_2f']),
                    ('1F', ['great_desert_region_ibis_palace_of_ibis_1f']),
                    ('Surroundings', ['great_desert_region_ibis_palace_of_ibis_surroundings']),
                    ('Secret Passage', ['great_desert_region_ibis_palace_of_ibis_secret_passage']),
                    ('B1', ['great_desert_region_ibis_palace_of_ibis_b1']),
                    ('B2', ['great_desert_region_ibis_palace_of_ibis_b2'])])]),
            ('Pyramid', [
                ('5F', ['great_desert_region_pyramid_5f']),
                ('4F', ['great_desert_region_pyramid_4f']),
                ('3F', ['great_desert_region_pyramid_3f']),
                ('2F', ['great_desert_region_pyramid_2f']),
                ('1F', ['great_desert_region_pyramid_1f']),
                ('Surroundings', ['great_desert_region_pyramid_surroundings']),
                ('B1', ['great_desert_region_pyramid_b1']),
                ('B2', ['great_desert_region_pyramid_b2'])])]),
        ('Portoga Region', [
            ('Portoga', [
                ('Town', ['portoga_region_portoga_town']),
                ('Portoga Castle', ['portoga_region_portoga_portoga_castle'])]),
            ('Portoga Lighthouse', [
                ('4F', ['portoga_region_portoga_lighthouse_4f']),
                ('3F', ['portoga_region_portoga_lighthouse_3f']),
                ('2F', ['portoga_region_portoga_lighthouse_2f']),
                ('1F', ['portoga_region_portoga_lighthouse_1f'])])]),
        ('Central Region', [
            ("Olivia's Promontary", ['central_region_olivia_s_promontary']),
            ('Baharata', ['central_region_baharata']),
            ("Kidnapper's Cave", [
                ('B1', ['central_region_kidnapper_s_cave_b1']),
                ('B2', ['central_region_kidnapper_s_cave_b2'])]),
            ('Alltrades Abbey', [
                ('1F', ['central_region_alltrades_abbey_1f']),
                ('Surroundings', ['central_region_alltrades_abbey_surroundings']),
                ('B1', ['central_region_alltrades_abbey_b1'])]),
            ("Wayfarer's Inn", ['central_region_wayfarer_s_inn']),
            ('Mur', ['central_region_mur']),
            ('Tower of Transcendence', [
                ('5F', ['central_region_tower_of_transcendence_5f']),
                ('4F', ['central_region_tower_of_transcendence_4f']),
                ('3F', ['central_region_tower_of_transcendence_3f']),
                ('2F', ['central_region_tower_of_transcendence_2f']),
                ('1F', ['central_region_tower_of_transcendence_1f'])]),
            ('Shrine of the Dwarf', ['central_region_shrine_of_the_dwarf']),
            ('Jipang', [
                ('Town', ['central_region_jipang_town']),
                ("Pimiko's Palace", ['central_region_jipang_pimiko_s_palace']),
                ('Well', [
                    ('Well', ['central_region_jipang_well_well']),
                    ('Monster Arena', ['central_region_jipang_well_monster_arena'])])]),
            ("Orochi's Lair", [
                ('B1', ['central_region_orochi_s_lair_b1']),
                ('B2', ['central_region_orochi_s_lair_b2'])]),
            ('Castle of the Dragon Queen', [
                ('Throne Room', ['central_region_castle_of_the_dragon_queen_throne_room']),
                ('Interior', ['central_region_castle_of_the_dragon_queen_interior']),
                ('Surroundings', ['central_region_castle_of_the_dragon_queen_surroundings']),
                ('???', [
                    ('Starting Area', ['central_region_castle_of_the_dragon_queen_starting_area']),
                    ('1st Area (Maw of the Necrogond Cave 1)', ['central_region_castle_of_the_dragon_queen_1st_area_maw_of_the_necrogond_cave_1']),
                    ('2nd Area (Maw of the Necrogond Cave 2)', ['central_region_castle_of_the_dragon_queen_2nd_area_maw_of_the_necrogond_cave_2']),
                    ("3rd Area (Orochi's Lair)", ['central_region_castle_of_the_dragon_queen_3rd_area_orochi_s_lair']),
                    ('4th Area (Pyramid)', ['central_region_castle_of_the_dragon_queen_4th_area_pyramid']),
                    ('Church Area (Tantegel Castle)', ['central_region_castle_of_the_dragon_queen_church_area_tantegel_castle']),
                    ('5th Area (Underground Lake)', ['central_region_castle_of_the_dragon_queen_5th_area_underground_lake']),
                    ('6th Area (Maw of the Necrogond Bridge)', ['central_region_castle_of_the_dragon_queen_6th_area_maw_of_the_necrogond_bridge']),
                    ('7th Area (Manoza Castle)', ['central_region_castle_of_the_dragon_queen_7th_area_manoza_castle']),
                    ('8th Area (Monster Arena)', ['central_region_castle_of_the_dragon_queen_8th_area_monster_arena']),
                    ('Final Area (Portoga Lighthouse)', ['central_region_castle_of_the_dragon_queen_final_area_portoga_lighthouse']),
                    ('Cloudsgate Citadel', [
                        ('Throne Room', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_throne_room']),
                        ('Lower Room', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_lower_room']),
                        ('Citadel Tower', [
                            ('6F', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_citadel_tower_6f']),
                            ('5F', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_citadel_tower_5f']),
                            ('4F', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_citadel_tower_4f']),
                            ('3F', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_citadel_tower_3f']),
                            ('2F', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_citadel_tower_2f']),
                            ('1F', ['central_region_castle_of_the_dragon_queen_cloudsgate_citadel_citadel_tower_1f'])])])])])]),
        ('Eastern Continent', [
            ('Teleportal Shrine', ['eastern_continent_teleportal_shrine']),
            ('Persistence', ['eastern_continent_persistence']),
            ('Spirit Spring', ['eastern_continent_spirit_spring']),
            ("Fifer's Spire", [
                ('5F', ['eastern_continent_fifer_s_spire_5f']),
                ('4F', ['eastern_continent_fifer_s_spire_4f']),
                ('3F', ['eastern_continent_fifer_s_spire_3f']),
                ('2F', ['eastern_continent_fifer_s_spire_2f']),
                ('1F', ['eastern_continent_fifer_s_spire_1f']),
                ('Entrance', ['eastern_continent_fifer_s_spire_entrance'])]),
            ("Pirates' Den", [
                ('1F', ['eastern_continent_pirates_den_1f']),
                ('B1', ['eastern_continent_pirates_den_b1']),
                ('Surroundings', ['eastern_continent_pirates_den_surroundings']),
                ('Secret Room', ['eastern_continent_pirates_den_secret_room'])]),
            ('Merchantburg', ['eastern_continent_merchantburg'])]),
        ('Southern Mountains Region', [
            ("Wayfarer's Shrine", ['southern_mountains_region_wayfarer_s_shrine']),
            ('Theddon', ['southern_mountains_region_theddon']),
            ('Mt. Necrogond', ['southern_mountains_region_mt_necrogond']),
            ('Maw of the Necrogond', [
                ('Exit', ['southern_mountains_region_maw_of_the_necrogond_exit']),
                ('L4', ['southern_mountains_region_maw_of_the_necrogond_l4']),
                ('L3', ['southern_mountains_region_maw_of_the_necrogond_l3']),
                ('L2 (Hole)', ['southern_mountains_region_maw_of_the_necrogond_l2_hole']),
                ('L2 (Loop)', ['southern_mountains_region_maw_of_the_necrogond_l2_loop']),
                ('L2', ['southern_mountains_region_maw_of_the_necrogond_l2']),
                ('L1', ['southern_mountains_region_maw_of_the_necrogond_l1']),
                ('Entrance', ['southern_mountains_region_maw_of_the_necrogond_entrance'])]),
            ('Necrogond Shrine', [
                ('Interior', ['southern_mountains_region_necrogond_shrine_interior']),
                ('Exterior', ['southern_mountains_region_necrogond_shrine_exterior'])]),
            ('Pit of Giaga', ['southern_mountains_region_pit_of_giaga']),
            ("Baramos' Lair", [
                ("Baramos' Den", ['southern_mountains_region_baramos_lair_baramos_den']),
                ('1F (Throne Room)', ['southern_mountains_region_baramos_lair_1f_throne_room']),
                ('1F (South-East Tower)', ['southern_mountains_region_baramos_lair_1f_south_east_tower']),
                ('1F (Central Tower)', ['southern_mountains_region_baramos_lair_1f_central_tower']),
                ('1F (East Tower)', ['southern_mountains_region_baramos_lair_1f_east_tower']),
                ('Entrance', ['southern_mountains_region_baramos_lair_entrance']),
                ('Surroundings', ['southern_mountains_region_baramos_lair_surroundings']),
                ('B1 (Passageway, jail)', ['southern_mountains_region_baramos_lair_b1_passageway_jail']),
                ('B1 (Passageway, path)', ['southern_mountains_region_baramos_lair_b1_passageway_path']),
                ('B1 (Passageway, underground)', ['southern_mountains_region_baramos_lair_b1_passageway_underground'])])]),
        ('Manoza Region', [
            ("Wayfarer's Chapel", ['manoza_region_wayfarer_s_chapel']),
            ('Manoza', [
                ('Town', ['manoza_region_manoza_town']),
                ('Monster Arena', ['manoza_region_manoza_monster_arena']),
                ('Manoza Castle', [
                    ('2F (Bedroom)', ['manoza_region_manoza_manoza_castle_2f_bedroom']),
                    ('East Tower', ['manoza_region_manoza_manoza_castle_east_tower']),
                    ('1F', ['manoza_region_manoza_manoza_castle_1f']),
                    ('B1', ['manoza_region_manoza_manoza_castle_b1']),
                    ('B2', ['manoza_region_manoza_manoza_castle_b2'])])]),
            ('Manoza Cave', [
                ('B1', ['manoza_region_manoza_cave_b1']),
                ('B2', ['manoza_region_manoza_cave_b2']),
                ('B3', ['manoza_region_manoza_cave_b3']),
                ('B4', ['manoza_region_manoza_cave_b4'])])]),
        ('Ocean Areas', [
            ('Shrine of the Everbird', ['ocean_areas_shrine_of_the_everbird']),
            ('Grimland', [
                ('Hermitage', ['ocean_areas_grimland_hermitage']),
                ('Exterior', ['ocean_areas_grimland_exterior'])]),
            ('Lozamii', ['ocean_areas_lozamii']),
            ('Lanson', [
                ('Town', ['ocean_areas_lanson_town']),
                ("Gaia's Navel", [
                    ('B1', ['ocean_areas_lanson_gaia_s_navel_b1']),
                    ('B2', ['ocean_areas_lanson_gaia_s_navel_b2']),
                    ('B3', ['ocean_areas_lanson_gaia_s_navel_b3']),
                    ('B4', ['ocean_areas_lanson_gaia_s_navel_b4'])])]),
            ('Shallows Shrine', ['ocean_areas_shallows_shrine']),
            ('Ghost Ship', [
                ('Deck', ['ocean_areas_ghost_ship_deck']),
                ('B1', ['ocean_areas_ghost_ship_b1'])]),
            ('Shrine of Shackles', ['ocean_areas_shrine_of_shackles']),
            ('Temple of Trials', [
                ('Entrance', ['ocean_areas_temple_of_trials_entrance']),
                ('West Trial', ['ocean_areas_temple_of_trials_west_trial']),
                ('South Trial', ['ocean_areas_temple_of_trials_south_trial']),
                ('East Trial', ['ocean_areas_temple_of_trials_east_trial']),
                ('North-West Trial', ['ocean_areas_temple_of_trials_north_west_trial']),
                ('North-East Trial', ['ocean_areas_temple_of_trials_north_east_trial']),
                ('Grand Dragon Room', ['ocean_areas_temple_of_trials_grand_dragon_room'])])]),
        ('Alefgard Map', ['alefgard_map']),
        ('Alefgard Areas', [
            ('West Tantegel Harbour', ['alefgard_areas_west_tantegel_harbour']),
            ('Tantegel', [
                ('Town', ['alefgard_areas_tantegel_town']),
                ('Tantegel Castle', [
                    ('2F (Tower)', ['alefgard_areas_tantegel_tantegel_castle_2f_tower']),
                    ('2F (Bedrooms)', ['alefgard_areas_tantegel_tantegel_castle_2f_bedrooms']),
                    ('2F (Throne)', ['alefgard_areas_tantegel_tantegel_castle_2f_throne']),
                    ('1F', ['alefgard_areas_tantegel_tantegel_castle_1f']),
                    ('Gardens', ['alefgard_areas_tantegel_tantegel_castle_gardens']),
                    ('B1', ['alefgard_areas_tantegel_tantegel_castle_b1'])])]),
            ("Galen's House", [
                ('Interior', ['alefgard_areas_galen_s_house_interior']),
                ('Exterior', ['alefgard_areas_galen_s_house_exterior']),
                ('Basement', ['alefgard_areas_galen_s_house_basement'])]),
            ('Talontear Tunnel', [
                ('B1', ['alefgard_areas_talontear_tunnel_b1']),
                ('B2', ['alefgard_areas_talontear_tunnel_b2']),
                ('B3', ['alefgard_areas_talontear_tunnel_b3'])]),
            ('Tower of Rubiss', [
                ('5F (Central)', ['alefgard_areas_tower_of_rubiss_5f_central']),
                ('5F', ['alefgard_areas_tower_of_rubiss_5f']),
                ('4F (Central)', ['alefgard_areas_tower_of_rubiss_4f_central']),
                ('4F', ['alefgard_areas_tower_of_rubiss_4f']),
                ('3F', ['alefgard_areas_tower_of_rubiss_3f']),
                ('2F', ['alefgard_areas_tower_of_rubiss_2f']),
                ('1F (Top)', ['alefgard_areas_tower_of_rubiss_1f_top']),
                ('1F', ['alefgard_areas_tower_of_rubiss_1f'])]),
            ('Kol', ['alefgard_areas_kol']),
            ('Quagmire Cave', ['alefgard_areas_quagmire_cave']),
            ('Craggy Cave', [
                ('B1', ['alefgard_areas_craggy_cave_b1']),
                ('B2', ['alefgard_areas_craggy_cave_b2']),
                ('B2 (Underground)', ['alefgard_areas_craggy_cave_b2_underground'])]),
            ('Damdara', ['alefgard_areas_damdara']),
            ('Sanctum', ['alefgard_areas_sanctum']),
            ('Cantlin', [
                ('Town', ['alefgard_areas_cantlin_town']),
                ('Monster Arena', ['alefgard_areas_cantlin_monster_arena'])]),
            ('Shrine of the Spirit', [
                ('2F', ['alefgard_areas_shrine_of_the_spirit_2f']),
                ('1F', ['alefgard_areas_shrine_of_the_spirit_1f'])]),
            ('Rimuldar', ['alefgard_areas_rimuldar']),
            ("Zoma's Citadel", [
                ('1F', ['alefgard_areas_zoma_s_citadel_1f']),
                ('B1', ['alefgard_areas_zoma_s_citadel_b1']),
                ('B2', ['alefgard_areas_zoma_s_citadel_b2']),
                ('B3 (Hole)', ['alefgard_areas_zoma_s_citadel_b3_hole']),
                ('B3', ['alefgard_areas_zoma_s_citadel_b3']),
                ('B4', ['alefgard_areas_zoma_s_citadel_b4']),
                ('Altar of Sacrifice', ['alefgard_areas_zoma_s_citadel_altar_of_sacrifice'])])])],
}
