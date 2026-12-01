from __future__ import annotations
from typing import Any

# This simply defines the configurable options for the tracker_world field

TRACKER_MAP: dict[str, Any] = {
    "external_pack_key": "tracker_pack_path",
    "map_page_maps": "maps/maps.json",
    "map_page_locations": "locations/locations.json",
    "map_page_groups": [('Main Overworld', ['main_overworld']), ('Aliahan', [('Aliahan', ['aliahan_aliahan']), ('Well', ['aliahan_well']), ('Aliahan Castle', [('2F', ['aliahan_aliahan_castle_2f']), ('1F', ['aliahan_aliahan_castle_1f']), ('B1', ['aliahan_aliahan_castle_b1'])])])],
}