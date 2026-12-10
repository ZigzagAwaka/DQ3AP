from dataclasses import dataclass
from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle, DefaultOnToggle

# GAME OPTIONS

class VictoryGoal(Choice):
    """
    Choose the desired goal to mark the game as completed. Note that if you choose a goal that end the game before the postgame, then this will exclude every postgame locations. 
    - Zoma: Find a way to access Alefgard and defeat Zoma, the final boss of the game
    - Grand Dragon: Defeat Zoma to gain access to postgame areas then defeat the Grand Dragon, the final boss of the postgame
    - Medals: Find the specified amount of mini medals in the world to win
    - Medals postgame: Same as Medals but will also include postgame locations in the world
    - Baramos: Gain access to Baramos Castle then defeat Baramos, for shorter games
    - Zoma medals: Same as Zoma but you also need to find the specified amount of mini medals to obtain the Rainbow Drop
    - Grand Dragon medals: Same as Grand Dragon but you also need to find the specified amount of mini medals to complete the west trial of the Temple of Trials
    - Medals short: Same as Medals but it will exclude every area located after Baramos, for shorter games
    """
    display_name = "Victory Goal"
    option_zoma = 0
    option_grand_dragon = 1
    option_medals = 2
    option_medals_postgame = 3
    option_baramos = 4
    option_zoma_medals = 5
    option_grand_dragon_medals = 6
    option_medals_short = 7
    default = 0

class RequiredMedalsAmount(Range):
    """
    Choose the amount of mini medals required to be obtained in order to complete, or advance towards, the selected victory goal.
    This option will only work if playing with a medals related victory goal.
    """
    display_name = "Amount of required medals"
    range_start = 1
    range_end = 110
    default = 110

class DeathLink(Toggle):
    """
    Configure if Death Link is enabled or not, an experimental feature. With it enabled it will:
    - send a death to other games/players when you lose a battle (when the party is defeated)
    - disintegrate all party members, reducing their HP along with a dramatic sound effect and reload the current map when another player sends a death
    The "disintegrated" animation will not work everywhere and depending on where you get it, it may just play the sound.
    Note that, if enabled, the client has a '/deathlink' command that can be used anytime to toggle Death Link on or off.
    (You should probably leave it disable if you plan on playing with the Dracky Quest ingame difficulty)
    """
    display_name = "DeathLink"

class TrialsEdits(Choice):
    """
    To access the Grand Dragon, you need to enter the Temple of Trials at the end of the postgame and complete all 5 trials to open the door to the boss.
    However, some of these trials could be seen as not interesting to complete for a randomized game. This option is there to simplify some of the trials to open the door faster.
    Note that this option is only relevant if playing with a postgame related victory goal.
    Also note that if victory_goal is set to grand_dragon_medals it will replace the west trial requirement and thus it will be impossible for this trial to be completed automatically by this option, meaning the west trial will always be required.
    - None: No trials will be modified and all 5 must be completed to open the door
    - Fast: Completing the east trial will also complete the south and west trials automatically
    - Very fast: Completing the east trial will also complete the south, west, north-west and north-east trials automatically
    """
    display_name = "Trials Edits"
    option_none = 0
    option_fast = 1
    option_very_fast = 2
    default = 1

# LOCATIONS OPTIONS

class ContainerSanity(Choice):
    """
    Choose if all the containers in the game should be filled with random items (chests, barrels, pots, sacks, storages, ...).
    Note that story related items not in chests will always be randomized.
    - Enabled: Each container will contain a random item check that could be important for progression
    - Excluded: Only the chests will be important to check, and other containers will be excluded (forced to contain filler items). This usually excludes 668 checks
    """
    display_name = "Container Sanity"
    option_enabled = 0
    option_excluded = 1
    default = 0

class HiddenGroundSanity(Choice):
    """
    Choose if "Hidden Ground" items should be filled with random items, those are items placed in pretty hard to find locations and are invisible unless you use the spell "Snoop".
    If container_sanity is set to excluded, then this option will have no effect.
    - Enabled: Each "Hidden Ground" location will contain a random item check that could be important for progression
    - Excluded: Those locations will be excluded and forced to have a filler item. This usually excludes 158 checks
    """
    display_name = "Hidden Ground Sanity"
    option_enabled = 0
    option_excluded = 1
    default = 0

class SecretSpotsSanity(Choice):
    """
    Choose if containers in Secret Spots areas should be filled with random items, those are small hidden areas in the overworld.
    - Enabled: Each container in Secret Spots areas will contain a random item check that could be important for progression
    - Excluded: Those areas will be excluded and forced to contain filler items. This usually excludes 202 checks
    """
    display_name = "Secret Spots Sanity"
    option_enabled = 0
    option_excluded = 1
    default = 0

class OceanSecretSpotsSanity(Choice):
    """
    Choose if containers in Secret Spots areas located in the sea/ocean should be filled with random items, those are small hidden areas only accessible with the Ship.
    If secret_spots_sanity is set to excluded, then this option will have no effect.
    - Enabled: Each container in Secret Spots areas located in the sea/ocean will contain a random item check that could be important for progression
    - Excluded: Those areas will be excluded and forced to contain filler items. This usually excludes 39 checks
    """
    display_name = "Ocean Secret Spots Sanity"
    option_enabled = 0
    option_excluded = 1
    default = 0

class ShinySpotsSanity(Choice):
    """
    Allows to choose how Shiny Spots locations are randomized, those are small shiny places in the overworld giving a pack of items when checked.
    - Vanilla: Shiny Spots in the overworld will not be randomized and will instead be vanilla
    - One check: Shiny Spots will contain 1 random item check. This adds around 345 more checks in the game
    - Max checks: Shiny Spots will contain as many items checks as in vanilla (between 1 and 3). This adds around 867 more checks in the game
    """
    display_name = "Shiny Spots Sanity"
    option_vanilla = 0
    option_one_check = 1
    option_max_checks = 2
    default = 0

class ShopSanity(Choice):
    """
    Choose if items sold in shops are randomized or not.
    Note that if set to Enabled, there is a known issue where buying a new copy of an item you already have equiped will unequip it.
    - Vanilla: Items in shops will not be randomized and will instead be vanilla
    - Enabled: Buying items in the shops will count as a check and hints for those items will be sent upon speaking to the shop owner. This adds around 471 more checks in the game
    - Enabled and vanilla: Same as Enabled but buying items in the shops will also give you the vanilla item you bought, so it gives the vanilla item + a check
    """
    display_name = "Shop Sanity"
    option_vanilla = 0
    option_enabled = 1
    option_enabled_and_vanilla = 2
    default = 0

class MedalRewardsSanity(Choice):
    """
    Choose if items obtained from rewards by the Medal Trader in Aliahan's well are randomized or not.
    Note that if set to Enabled, there is a known issue where getting a new copy of an item you already have equiped will unequip it.
    Also note that when obtaining a reward from the Trader, the vanilla 'get item' animation will play just like if you got the vanilla item, but it's just the animation you will not get the actual item (unless you selected enabled_and_vanilla).
    - Vanilla: Mini Medals rewards items will not be randomized and will instead be vanilla
    - Enabled: Getting a Mini Medal reward will count as a check and hints for those items will be sent upon inspecting the bookshelf left of the Trader. This adds around 24 more checks in the game
    - Enabled and vanilla: Same as Enabled but getting items from the Trader will also give you the vanilla item you got, so it gives the vanilla item + a check
    """
    display_name = "Medals Rewards Sanity"
    option_vanilla = 0
    option_enabled = 1
    option_enabled_and_vanilla = 2
    default = 0

class ArenaRewardsSanity(Choice):
    """
    Choose if items obtained from rewards in Monster Arenas are randomized or not.
    Note that if set to Enabled, there is a known issue where getting a new copy of an item you already have equiped will unequip it.
    It is recommended, but not required, to have a Monster Wrangler in your party if you want to enable this option. If you don't, some monsters will be harder to recruit for the Arena and may require you to temporary bring a Monster Wrangler from Aliahan every time you want to recruit a monster.
    - Vanilla: Arena rewards items will not be randomized and will instead be vanilla
    - Enabled: Getting the rewards for beating a rank of an Arena will count as checks and hints for those items will be sent upon speaking with the Arena's host NPC. This adds around 35 more checks in the game
    - Enabled and vanilla: Same as Enabled but getting the rewards will also give you the vanilla items you got, so it gives the vanilla items + some checks
    - Enabled full: Same as Enabled but it will also give checks for when you receive rewards for recruiting monsters given by Monty (the Old Man listing your recruited monsters in the Arenas). This adds around 48 more checks in the game
    - Enabled full and vanilla: Same as Enabled full but with the effect of getting the vanilla items just like in Enabled and vanilla
    """
    display_name = "Monster Arena Rewards Sanity"
    option_vanilla = 0
    option_enabled = 1
    option_enabled_and_vanilla = 2
    option_enabled_full = 3
    option_enabled_full_and_vanilla = 4
    default = 0

# ITEMS OPTIONS

class RandomFillerItemPool(Toggle):
    """
    Choose how filler items are added to the game's item pool.
    By default, every filler items in this game are added with a specific quantity (except items in shiny spots) so the randomizer always generate a balanced game.
    If you prefer to have completely random filler items then you can activate this option. This will guarantee that the randomizer will use filler items at random without a set quantity, but this may generate a harder seed.
    """
    display_name = "Filler items Randomizer"

class ShipSettings(Choice):
    """
    Allows to configure how the Ship is randomized.
    - Vanilla: The Ship will be rewarded by the Portoga King after giving him the Black Pepper item
    - Anywhere: The Ship will be randomized anywhere in the multiworld (this may generate a shorter seed but with harder fights)
    - Start with: You will start the game with the Ship already unlocked near Portoga (or Aliahan if you don't have access to Portoga yet)
    """
    display_name = "Ship Settings"
    option_vanilla = 0
    option_anywhere = 1
    option_start_with = 2
    default = 0

class RamiaSettings(Choice):
    """
    Allows to configure how Ramia (the bird) is randomized.
    - Vanilla: Ramia will be obtained by offering the 6 Orbs to the altars in the Shrine of the Everbird
    - Anywhere: Ramia will be randomized anywhere in the multiworld (this may generate a shorter seed but with harder fights)
    - Start with: You will start the game with Ramia already unlocked near Alltrades Abbey (or Aliahan if you don't have access to Alltrades Abbey yet)
    """
    display_name = "Ramia Settings"
    option_vanilla = 0
    option_anywhere = 1
    option_start_with = 2
    default = 0

class RainbowDropShuffle(Toggle):
    """
    The Rainbow Drop is an important item that allows you to create the rainbow bridge to Zoma's Castle, where the final boss of the game resides.
    Enable this option to have it be randomized anywhere in the multiworld.
    If disabled, it will instead be placed in it's vanilla location, which is the reward from Sanctum's priest after giving him the Sacred Amulet, the Staff of Rain and the Sunstone.
    Note that this option will have no effect if victory_goal is set to zoma_medals.
    """
    display_name = "Shuffle Rainbow Drop"

class NoneItemsShuffle(DefaultOnToggle):
    """
    This game has some chests and pots that are empty, so the randomizer will generate a minimum of 6 'Nothing' items in the item pool, that will give you... nothing.
    Disabling this option will instead replace those with random filler items. Note that, rarely, a 'Nothing' item could still be generated as a filler.
    """
    display_name = "Shuffle None items"

class AdditionalSeedsChance(Range):
    """
    Select a percentage chance that any random filler items are replaced by a random seed item. This can be used to generate more seeds in the game to help at gaining stats faster.
    If you want to enable this but are not sure what to write, you should avoid overflowing the item pool with seeds and so you should use a small number like 10 or 20.
    This option will only work if one or more of those are enabled: random_filler_item_pool, shiny_spots_sanity or shop_sanity.
    """
    display_name = "Additional seeds chance"
    range_start = 0
    range_end = 100
    default = 0

# TRAPS OPTIONS

class ShuffleCanniboxTraps(DefaultOnToggle):
    """
    Enable this option to shuffle 7 Cannibox Traps in the item pool (you should probably disable traps if you plan on playing with the Dracky Quest ingame difficulty).
    If disabled, it will replace those with random filler items.
    """
    display_name = "Shuffle Cannibox Traps"

class ShuffleMimicTraps(DefaultOnToggle):
    """
    Enable this option to shuffle 19 Mimic Traps in the item pool (you should probably disable traps if you plan on playing with the Dracky Quest ingame difficulty).
    If disabled, it will replace those with random filler items.
    """
    display_name = "Shuffle Mimic Traps"

class ShufflePandoraBoxTraps(Toggle):
    """
    Enable this option to shuffle 10 Pandora's Box Traps in the item pool (you should probably disable traps if you plan on playing with the Dracky Quest ingame difficulty).
    If disabled, it will replace those with random filler items.
    """
    display_name = "Shuffle Pandora's Box Traps"

class AdditionalTrapsChance(Range):
    """
    Select a percentage chance that any random filler items are replaced by a random trap. This should only be used if you want an extremly hard game.
    This option will only work if one or more of those are enabled: random_filler_item_pool, shiny_spots_sanity or shop_sanity. It will work even if traps are disabled individually.
    """
    display_name = "Additional traps chance"
    range_start = 0
    range_end = 100
    default = 0

# MISC OPTIONS

class SkipPersonalityQuiz(Toggle):
    """
    The game usually starts with a dream sequence where you need to answer several questions to determine your personality.
    By enabling this option, it will instead skip this scene completely and teleport you near Aliahan Castle so you can start playing faster.
    Doing so will also select a random personality for your character.
    """
    display_name = "Skip Personality Quiz"

class AliahanKingSpecialGifts(DefaultOnToggle):
    """
    Allows the scene with the Aliahan King at the start of the game to give you additionnal gifts:
    - The main World Map if not already obtained
    - The story flag that will allow you to change the Hero's hair color in Alltrades Abbey
    """
    display_name = "Aliahan King's special gifts"

class RareItemsFastAnimation(Toggle):
    """
    By default, when receiving a rare/important item the game will play the rare item sound effect along with a pretty long animation (to show that the item is important).
    But if you enable this option, those items will then use the normal get item animation, which is faster but could be missinterpreted for a non important item if you don't know all items very well.
    """
    display_name = "Fast animation for rare items"


# Put all options in a dataclass
@dataclass
class DQ3Options(PerGameCommonOptions):
    victory_goal: VictoryGoal
    required_medals_amount: RequiredMedalsAmount
    death_link: DeathLink
    trials_edits: TrialsEdits
    container_sanity: ContainerSanity
    hidden_ground_sanity: HiddenGroundSanity
    secret_spots_sanity: SecretSpotsSanity
    ocean_secret_spots_sanity: OceanSecretSpotsSanity
    shiny_spots_sanity: ShinySpotsSanity
    shop_sanity: ShopSanity
    medal_rewards_sanity: MedalRewardsSanity
    arena_rewards_sanity: ArenaRewardsSanity
    random_filler_item_pool: RandomFillerItemPool
    ship_settings: ShipSettings
    ramia_settings: RamiaSettings
    shuffle_rainbow_drop: RainbowDropShuffle
    shuffle_none_items: NoneItemsShuffle
    additional_seeds_chance: AdditionalSeedsChance
    shuffle_cannibox: ShuffleCanniboxTraps
    shuffle_mimic: ShuffleMimicTraps
    shuffle_pandorabox: ShufflePandoraBoxTraps
    additional_traps_chance: AdditionalTrapsChance
    skip_personality_quiz: SkipPersonalityQuiz
    aliahan_king_special_gifts: AliahanKingSpecialGifts
    rare_items_fast_animation: RareItemsFastAnimation


# Group options by similar type (options not in a group will be displayed under the "Game Options" default group)
groups = [
    OptionGroup(
        "Locations Options",
        [ContainerSanity, HiddenGroundSanity, SecretSpotsSanity, OceanSecretSpotsSanity, ShinySpotsSanity, ShopSanity, MedalRewardsSanity, ArenaRewardsSanity],
    ),
    OptionGroup(
        "Items Options",
        [RandomFillerItemPool, ShipSettings, RamiaSettings, RainbowDropShuffle, NoneItemsShuffle, AdditionalSeedsChance],
    ),
    OptionGroup(
        "Traps Options",
        [ShuffleCanniboxTraps, ShuffleMimicTraps, ShufflePandoraBoxTraps, AdditionalTrapsChance],
    ),
    OptionGroup(
        "Misc Options",
        [SkipPersonalityQuiz, AliahanKingSpecialGifts, RareItemsFastAnimation],
    ),
]


# Class to display options on the website (not used for this game)
class DQ3WebWorld(WebWorld):
    game = "Dragon Quest III HD-2D Remake"
    theme = "grassFlowers"
    option_groups = groups
