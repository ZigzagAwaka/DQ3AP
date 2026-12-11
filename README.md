# Dragon Quest III HD-2D Remake Archipelago

Dragon Quest III HD-2D Remake implementation for the [Archipelago multiworld randomizer](https://archipelago.gg/).

## Setup Guide

1. If you plan to host a room, make sure you have the latest release of [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) installed
2. Download the latest version of [DQ3AP](https://github.com/ZigzagAwaka/DQ3AP/releases)
3. Place `Game-WindowsNoEditor_P_DQ3AP.pak` in `Game/Content/Paks` in the game folder
4. Place `DQ3AP.asi`, `dsound.dll`, `libAPCpp.dll`, `libstdc++-6.dll`, `libgcc_s_seh-1.dll` and `libwinpthread-1.dll` in `Game/Binaries/Win64` in the game folder, next to the executable
5. If playing on a Linux computer, add `WINEDLLOVERRIDES="dsound.dll=n,b" %command%` in the game's launch options on Steam (no need to do that on Windows!)
6. For generating a world, place or install `dq3.apworld` in the `custom_worlds` folder of your Archipelago installation
7. For configuring your randomized game, select `Generate Template Options` in the Archipelago Launcher to create a `Dragon Quest III HD-2D Remake.yaml` that you can edit to your liking (make sure to have the apworld installed before doing this)
8. You can now [generate a world](https://archipelago.gg/tutorial/Archipelago/setup_en#on-your-local-installation) and play!

After playing the mod, if you later want to play in vanilla again you will need to at least uninstall/remove the following files: `DQ3AP.asi` and `Game-WindowsNoEditor_P_DQ3AP.pak`.

## Connecting to a hosted room

When the setup is finished, you can open the game on Steam to see a new separate DQ3AP console appearing alongside the game. Use it to connect to a room :

<img src="https://raw.githubusercontent.com/ZigzagAwaka/DQ3AP/main/Images/Console.PNG" width="600"/>

- Type `/connect <host> <player> [password]` into the console with valid parameters *(example: /connect archipelago.gg:12345 Player1)*
- You can connect anytime you want, before or after loading your game file. But make sure to be connected before checking a new location in the game !

*Tips:* If you have some spaces in your player name or password, use quotes! *(example: "Player name")*

*Tips 2:* If you stop the game and come back later, try `/reconnect` to try to reconnect faster! *(if the current room still has the same port)*

## Useful informations
### What does randomization do to this game ?

In Dragon Quest III HD-2D Remake, **all obtainable items** (usable items, equipment, gold, ...) **are shuffled into the multiworld**. From chests to barrels, pots, bookshelves and important NPC events, you'll have a great time figuring out a route to complete your goal !

Options to choose which locations are randomized, excluded or vanilla are available for those who want to configure some things before playing.

With the default options, *seeds will generate around 1038 checks* but as postgame locations are excluded by default the real number is more close to 978 mandatory checks. Seeds that excludes Alefgard will be around 823 mandatory checks. And seeds that excludes some containers will be even shorter, such as somewhere around 156 with every containers excluded except chests.
The checks amount will be bigger when enabling specific sanity options, for example with every possible options enabled it can go as high as 2448.

### What is the goal of the game when randomized ?

You have multiple options to set the goal of the game, among these:
- Defeat **Zoma**, the final boss of the game
- Defeat the **Grand Dragon**, the final boss of the postgame
- Find all **mini medals**
- Find all **mini medals**, with postgame locations included
- Defeat **Baramos**, for shorter games
- Find all **mini medals**, then defeat **Zoma**
- Find all **mini medals**, then defeat the **Grand Dragon**
- Find all **mini medals**, without Alefgard locations

### What versions of the game are supported ?

The only supported version is the Steam/PC release of `Dragon Quest III HD-2D Remake`.

### Which items can be in another player's world ?

All obtainable items (equipments, keys, usable items, ...) can be placed in other players' worlds. In short, items in containers, given by NPCs, found in shiny spots, sold in shops, obtained as rewards for trading mini medals and obtained as rewards in the Monster Arena are all randomized.

Some "in game events" are also treated as items for Archipelago such as getting the Ship, Ramia and traps, this means those can also be obtained like items if they are randomized.

Overworld maps, enemy drops and missable items are not randomized.

### What does another world's item look like in the game ?

Multiworld items appear as an **Archipelago medal** sprite when you collect them. The game will also display a message when you get it.

<img src="https://raw.githubusercontent.com/ZigzagAwaka/DQ3AP/main/Images/Archipelago_Item_Animated.gif" width="50"/>

Collecting this item will trigger the Archipelago server to send back the corresponding item to the correct player.

And if it was one of your own items, the server will then send it to you *[items are all remotely implemented for now, you will still find Archipelago medals for your own items then receive those as if someone else was giving it to you]*.

### When the player receives an item, what happens ?

The game will cache the received items then give them all to the player when one of the following events happens :

- The player enters or exits an area, house, dungeon, or village (that does not have any special events happening at the same time) by a scene transition
- The player successfully defeats an enemy (but not a Cannibox/Mimic/Pandora's Box as those are traps !)
- The player checks a container that gives an Archipelago check (chests, barrels, pots, ...)
- The player talks to the Inn keeper of any village with any dialogue options: Stay Overnight, Rest Awhile or Cancel
- The player talks to a Priest of any location by loading a save file from the title screen
- The player uses some specific field spells/abilities (such as Peep)

Once items are obtained, the game will display the item's sprite with a message to show what's been received.

*Tips:* When receiving multiple items, it's possible to hold the ingame speedup button in order to increase the speed of the animation!

### Archipelago is all about playing with multiple worlds/players, but can I play in singleplayer ?

You can play in singleplayer by generating a world with only this game, then connect and play as usual (you still need to be online for it to work).

### Can I go back to previously explored areas ?

If you don't want to walk back to previous areas, then you can use Zoom to warp to any previously explored areas. This is the same as in a regular non-randomized game.

Also, Zoom (among other field spells/abilities) is unlocked from the start of the game so you can use it right away.

### What about saving ?

**Make sure to always save the game before turning it off !**

If you check a location then turn off the game without saving (or reloading a previous save) then the location will be available to be checked again but actually checking it will have no effect since it was already registered by the Archipelago server.

If you receive an item then turn off the game without saving (or reloading a previous save) then the item will be lost (use Archipelago server admin commands to get it back).

Loading the latest auto save may also be used to prevent you from losing items as those are being performed automatically when you receive an item, so you can also reload the latest auto save if you ever need it. For example, if your party is wiped out in a battle you should reload the latest auto save (when being asked to do so) instead of respawning at the church.

### Is there a location tracker available ?

For this, you can use [Universal Tracker](https://github.com/FarisTheAncient/Archipelago/releases?q=Tracker). The maps pack is available to download here: [DQ3MapsPack.zip](https://drive.google.com/drive/folders/1kJISb2zBOb5htupYTI1IxMnmUiRMWeLQ?usp=sharing).

Universal Tracker installation and usage :

- Make sure you have correctly installed both `tracker.apworld` and `dq3.apworld`.
- Make sure your current `.yaml` file, used for the generated world, is correctly located in the `Players` folder of your Archipelago installation
- You can now open `Universal Tracker` on the Archipelago Launcher
- Connect to the hosted room by providing the room's port in the top input bar and click "Connect", then enter your current player name on the bottom input bar and press enter
- You will then be prompted to select the maps pack zip file, **it is optional**, you can cancel if you don't want or need to use the Map Page feature of this tracker. If so, you will be able to see a page listing all your currently available checks
- If instead you want to use the Map Page, select your downloaded `DQ3MapsPack.zip` file and you will also be able to see the map page (auto tab and track your current location and progression)

<p align="center">
    <img src="https://raw.githubusercontent.com/ZigzagAwaka/DQ3AP/main/Images/tracker.PNG" width="400"/>
</p>

If the Monster Arena sanity option is enabled, you may need a guide listing where every friendly monsters is located and what is needed to access them. In this case you can check [this](https://docs.google.com/spreadsheets/d/1Wl7z3DinbxkhSHKXUqvQIIYqq-rmdbgGIyLV3l5KEXQ/edit?usp=sharing).

### What about other mods compatibility ?

Most other mods should be compatible, but if you want to learn more about this please check [this document here](https://github.com/ZigzagAwaka/DQ3AP/blob/main/ModsCompatibility.md) describing mods compatibility in details. This document also lists some other mods you can install to have a better experience at playing the game with Archipelago.

### What other modifications are being made to the game ?

Other modifications were implemented to nicely integrate Archipelago, among these some important changes to scenes and items. Please check [this document here](https://github.com/ZigzagAwaka/DQ3AP/blob/main/GameModifications.md) if you want to learn about those edits.

## Feedbacks and issues

You can report anything in the `Dragon Quest III HD-2D Remake` post in the `custom-games` channel of the [Archipelago discord server](https://discord.gg/archipelago) or post a new issue on github.

## Useful ressources and special thanks

- [Guide and Walkthrough by FranckKnight](https://gamefaqs.gamespot.com/xbox-series-x/466974-dragon-quest-iii-hd-2d-remake/faqs/81601/introduction)
- [Game Interactive Maps by th3blackb3rry](https://gamefaqs.gamespot.com/pc/466975-dragon-quest-iii-hd-2d-remake/faqs)
- [APCpp Library: used by the client mod](https://github.com/N00byKing/APCpp)
- [@mike9k1: for useful modding advices](https://www.nexusmods.com/profile/mike9k1)
- [@xyphire: for making the Archipelago item texture](https://interweb.xyphire.tv)
- [@mastermarz: for helping at figuring out the logic in some locations](https://www.twitch.tv/mastermarz)
- [@seraphin_eveles: for good support and testing](https://www.twitch.tv/seraphin_eveles)