from __future__ import annotations
from typing import Any

import re


# String(ingame) to int(tracker) maps mapping
map_mapping: dict[str, int] = {
    "MAPLIST_FIELD1": 0,
    "MAPLIST_C01R0107": 4,
}


# Extracts the map id from the given data
# Gets in order: area type, area number, map type, map number, map section
def extract_id(data: Any) -> tuple[str, str, str, str, str] | None:
    map_id = data[8:] if len(data) > 8 else ""
    match = re.match(r"([A-Z])(\d{2})([A-Z])(\d{2})(\d{2})", map_id)
    return match.groups() if match else None


# Uses map_mapping to convert the map id
def map_page_index(data: Any) -> int:
    # map_id = map_mapping.get(data, -1)
    # if map_id == -1:
    #     if latest_map != -1:
    #         map_id = latest_map
    #     else:
    #         map_id = 0
    # latest_map = map_id
    # return map_id
    return 0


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
    "map_page_groups": [('Main Overworld', ['main_overworld']), ('Aliahan', [('Aliahan', ['aliahan_aliahan']), ('Well', ['aliahan_well']), ('Aliahan Castle', [('2F', ['aliahan_aliahan_castle_2f']), ('1F', ['aliahan_aliahan_castle_1f']), ('B1', ['aliahan_aliahan_castle_b1'])])])],
}
