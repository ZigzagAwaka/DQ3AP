from collections.abc import Mapping
from typing import Any, ClassVar
from settings import Group, FilePath

# Import base Archipelago modules
from worlds.AutoWorld import World

# Import local files
from . import items, locations, regions, rules, tracker
from . import options as dq3_options


# Main settings for DQ3World
class DQ3Settings(Group):

    class TrackerPackPath(FilePath):
        """
        Path to the user's DQ3 Maps Pack used by trackers.
        """
        required = False
        ut_dialog_name = "Select DQ3 Maps Pack zip file"

    tracker_pack_path: TrackerPackPath | str = TrackerPackPath()


# Main Apworld class
class DQ3World(World):
    """
    Dragon Quest III HD-2D Remake is the most recent release of the classic RPG Dragon Quest III,
    and the starting point of the Elric trilogy.
    """

    game = "Dragon Quest III HD-2D Remake"

    # Associate options and settings
    web = dq3_options.DQ3WebWorld()
    options_dataclass = dq3_options.DQ3Options
    options: dq3_options.DQ3Options
    settings: ClassVar[DQ3Settings]

    # Locations and items name to ID mappings
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID

    # The starting region of the game
    origin_region_name = "Aliahan"

    # The name of the "glitched logic" event item used by Trackers
    glitches_item_name = "Tracker_GlitchAccess"

    # The map of defined options for Trackers
    tracker_world: ClassVar[dict[str, Any]] = tracker.TRACKER_MAP

    # Called by the generator to create regions
    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    # Called by the generator to associate entrances/locations rules
    def set_rules(self) -> None:
        rules.set_all_rules(self)

    # Called by the generator to create all items
    def create_items(self) -> None:
        items.create_all_items(self)

    # Called by the generator to create a specific given item
    def create_item(self, name: str) -> items.DQ3Item:
        if name == "Tracker_GlitchAccess":
            return items.DQ3Item(name, items.ItemClassification.progression, None, self.player)
        return items.create_item_with_correct_classification(self, name)
    
    # Called by the generator to create a random filler item
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)
    
    # Define which options are going to be sent to the client
    def fill_slot_data(self) -> Mapping[str, Any]:
        return self.options.as_dict(
            "victory_goal", "aliahan_king_special_gifts", "ramia_settings",
            "shiny_spots_sanity", "rare_items_fast_animation", "shop_sanity",
            "required_medals_amount", "trials_edits", "death_link",
            "medal_rewards_sanity", "arena_rewards_sanity",
            "skip_personality_quiz",
        )