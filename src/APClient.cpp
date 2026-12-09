#include "APClient.h"


APClient::APClient(Logger& logger, const std::string& itemPath, const std::string& locationPath, const std::string& optionPath,
                   const std::string& roomPath, const std::string& flagPath, const std::string& mapPath)
    : logger(logger),
    itemDataPath(itemPath),
    locationDataPath(locationPath),
    optionDataPath(optionPath),
    roomDataPath(roomPath),
    flagDataPath(flagPath),
    mapDataPath(mapPath)
{
    ClearData();
}


void APClient::Connect(const std::string& host, const std::string& player, const std::string& password)
{
    if (IsConnected())
    {
        logger.Log("Already connected to Archipelago");
        return;
    }
    try
    {
        AP_Init(host.c_str(), "Dragon Quest III HD-2D Remake", player.c_str(), password.c_str());

        AP_SetItemClearCallback([this]() {
            ClearData();
        });

        AP_SetItemRecvCallback([this](int64_t itemId, bool notify) {
            ReceiveItem(itemId, notify);
        });

        AP_SetLocationCheckedCallback([this](int64_t locationId) {
            ReceiveCheckedLocation(locationId);
        });

        AP_SetDeathLinkRecvCallback([this]() {
            ReceiveDeathLink();
        });

        AP_SetLocationInfoCallback([this](std::vector<AP_NetworkItem> scoutResult) {
            ReceiveScout(scoutResult);
        });

        currentHost = host;
        currentPlayer = player;
        currentPassword = password;
        RegisterAllOptionsCallbacks();
        AP_EnableQueueItemRecvMsgs(true);
        AP_SetDeathLinkSupported(true);
        AP_Start();
    }
    catch (const std::exception& e)
    {
        logger.LogError(std::string("Failed to connect to Archipelago: ") + e.what());
    }
}


void APClient::Update()
{
    // Manage newly received AP messages
    if (AP_IsMessagePending())
    {
        AP_Message* message = AP_GetLatestMessage();
        logger.Log(message->text);
        AP_ClearLatestMessage();
    }

    // Initialize options data upon receiving an option from client callback
    if (triggerEventOnOptionReceived)
    {
        WriteOptionData();
        triggerEventOnOptionReceived = false;
    }

    // Manage newly checked locations

    std::error_code errEx;
    bool tmpAlreadyExist = std::filesystem::exists(locationDataPath + ".tmp", errEx);
    if (errEx)
        return;

    std::error_code errCh;
    const std::filesystem::file_time_type lastCheck = std::filesystem::last_write_time(locationDataPath, errCh);

    if ((!errCh && lastCheck > locationDataLastCheckTime) || tmpAlreadyExist)
    {
        if (!tmpAlreadyExist && !RenameFile(locationDataPath, locationDataPath + ".tmp"))
            return;

        std::ifstream file(locationDataPath + ".tmp");
        std::string line;

        if (!file.is_open())
            return;

        while (std::getline(file, line))
        {
            if (line.empty()) continue;

            if (CheckVictoryLocation(line))
            {
                logger.LogInFile("Victory got for location: " + line);
                AP_StoryComplete();
                continue;
            }

            if (CheckHint(line))
            {
                logger.LogInFile("Hint triggered for location: " + line);
                continue;
            }

            if (CheckSignal(line))
            {
                continue;
            }

            int locationId = WorldData::GetLocationId(line);
            if (locationId != -1)
            {
                logger.LogInFile("Location checked: " + line);
                AP_SendItem(locationId);
            }
            else
            {
                logger.Log("Unknown location: " + line);
            }
        }

        if (file.bad())
            return;
        else if (!tmpAlreadyExist)
            locationDataLastCheckTime = lastCheck;

        file.close();
        DeleteFile(locationDataPath + ".tmp");
    }
}


void APClient::ReceiveCheckedLocation(int64_t locationId) { }


void APClient::ReceiveItem(int64_t itemId, bool notify)
{
    std::string itemName = WorldData::GetItemName(itemId);

    if (itemName.empty())
    {
        logger.Log("Unknown item Id: " + std::to_string(itemId));
        return;
    }

    // Insert every valid item in storedInventory (valid items= are not traps or none)
    if (itemId != 125 && itemId != 126 && itemId != 236 && itemId != 326)
    {
        storedInventory.push_back(itemName);
    }

    if (!notify)
    {
        return;
    }

    std::ofstream file;
    file.open(itemDataPath, std::ios::app);
    file << itemName << '\n';
    file.flush();
    file.close();
    logger.LogInFile("Item received: " + itemName);
}


bool APClient::CheckVictoryLocation(const std::string& locationName)
{
    int victoryId = WorldData::IsLocationVictory(locationName);

    if (victoryId == -1)
    {
        return false;
    }

    int victoryOption = Options::GetOption("victory_goal");

    if (victoryOption == -1)
    {
        return false;
    }

    return victoryId == victoryOption;
}


bool APClient::CheckHint(const std::string& locationName)
{
    if (Options::GetOption("shop_sanity") == 0 && Options::GetOption("medal_rewards_sanity") == 0
        && Options::GetOption("arena_rewards_sanity") == 0)
    {
        return false;
    }

    std::set<int64_t> hintIds = WorldData::GetHintIds(locationName);

    if (hintIds.empty())
    {
        return false;
    }

    AP_SendLocationScouts(hintIds, 1);  // 1 here is the create_as_hint parameter, this creates an AP hint to the server
    return true;
}


void APClient::SendMapData(const std::string& mapId)
{
    Json::FastWriter json;
    std::string value = json.write(Json::Value(mapId));
    std::string defaultValue = json.write(Json::Value(""));

    AP_SetServerDataRequest request{};
    request.key = "Slot:" + std::to_string(AP_GetPlayerID()) + ":Current Map";
    request.operations.push_back({"replace", &value});
    request.default_value = &defaultValue;
    request.type = AP_DataType::Raw;
    request.want_reply = false;

    AP_SetServerData(&request);
}


bool APClient::CheckSignal(const std::string& locationName)
{
    if (locationName == "STORED_INVENTORY_SIGNAL_0")
    {
        if (storedInventory.size() > 0)
        {
            std::stringstream stream;

            for (const std::string& itemName : storedInventory)
            {
                stream << itemName << '\n';
            }

            // force receive storedInventory
            std::ofstream file;
            file.open(itemDataPath, std::ios::trunc);
            file << stream.rdbuf();
            file.close();
            logger.LogInFile("Items received from a storedInventory signal");
        }
        return true;
    }
    if (locationName == "DEATHLINK_READY_SIGNAL_0")
    {
        // mark deathlink state to be ready for receiving
        if (deathlinkEnabled)
            deathlinkIsReady = true;
        return true;
    }
    if (locationName == "DEATHLINK_SEND_SIGNAL_1")
    {
        // send a deathlink to the server
        if (deathlinkEnabled)
        {
            logger.LogInConsole("Sending DeathLink...");
            AP_DeathLinkSend();
        }
        return true;
    }
    if (locationName.compare(0, 7, "MAPLIST") == 0)
    {
        // sends data to the server notifying a changing map (map auto tab)
        //logger.LogInConsole("Map tab: " + locationName);
        SendMapData(locationName);
        return true;
    }
    return false;
}


void APClient::ReceiveDeathLink()
{
    if (deathlinkEnabled && deathlinkIsReady)
    {
        deathlinkIsReady = false;
        std::ofstream file;
        file.open(itemDataPath, std::ios::app);
        file << "DEATH_LINK" << '\n';
        file.flush();
        file.close();
        logger.LogInFile("DeathLink received");
    }
}


std::string APClient::ToggleDeathLink()
{
    switch (Options::GetOption("death_link"))
    {
        case 0:
            deathlinkEnabled = false;
            deathlinkIsReady = false;
            return "DeathLink can't be enabled on this seed because the current death_link option is disabled. ";
        case 1:
            deathlinkEnabled = !deathlinkEnabled;
            deathlinkIsReady = true;
            return "DeathLink is now " + std::string(deathlinkEnabled ? "enabled" : "disabled") + " on this seed.";
        default:
            return "The current death_link option is not defined! Try to connect (or reconnect) first.";
    }
}


void APClient::ReceiveScout(std::vector<AP_NetworkItem> scoutResult) { }


std::unordered_map<std::string, int> APClient::Options::allOptions;

void APClient::RegisterAllOptionsCallbacks()
{
    // All options that will be registered needs to be added in this vector
    const std::vector<std::string> optionNames = {
        "victory_goal", "aliahan_king_special_gifts", "ramia_settings",
        "shiny_spots_sanity", "rare_items_fast_animation", "shop_sanity",
        "required_medals_amount", "trials_edits", "death_link",
        "medal_rewards_sanity", "arena_rewards_sanity", "skip_personality_quiz"
    };
    for (int i = 0; i < optionNames.size(); i++)
    {
        std::string name = optionNames[i];
        AP_RegisterSlotDataIntCallback(name, [this, name](int value) {
            logger.LogInFile("Receive option " + name + ": " + std::to_string(value));
            Options::SetOption(name, value);
            triggerEventOnOptionReceived = true;
            if (name == "death_link") deathlinkEnabled = value;
        });
    }
}


void APClient::WriteOptionData()
{
    CreateOrClearFile(optionDataPath);
    std::ofstream file;
    file.open(optionDataPath, std::ios::app);
    file << Options::PrintOptions();
    file.flush();
    file.close();
}


void APClient::ClearData()
{
    if (!currentHost.empty())
    {
        bool isHostKnown = IsKnownHost();
        // Only clear item data if connected to an unknown host or if the file does not exist
        CreateOrClearFile(itemDataPath, true, !isHostKnown);
        // Then set the latest room data to be the current room data
        SetLatestRoomData();
        // And finally, clear flags, map infos and deathlink state if connected to an unknown host
        if (!isHostKnown)
        {
            DeleteFile(flagDataPath);
            DeleteFile(mapDataPath);
            deathlinkIsReady = false;
        }
    }
    // Always clear location data
    CreateOrClearFile(locationDataPath);
    locationDataLastCheckTime = std::filesystem::last_write_time(locationDataPath);
    // Always clear storedInventory and deathlink
    storedInventory.clear();
    storedInventory.reserve(2500);
    deathlinkEnabled = false;
}


void APClient::CreateOrClearFile(const std::string& filePath, bool create, bool clear)
{
    if (create && !std::filesystem::exists(filePath))
    {
        std::ofstream(filePath).close();
    }
    else if (clear)
    {
        std::ofstream clearFile(filePath, std::ios::trunc);
        clearFile.close();
    }
}


bool APClient::DeleteFile(const std::string& filePath)
{
    std::error_code err;
    std::filesystem::remove(filePath, err);
    return err ? false : true;
}


bool APClient::RenameFile(const std::string& filePath, const std::string& newName)
{
    std::error_code errEx;
    std::error_code errRe;
    if (!std::filesystem::exists(newName, errEx) && !errEx)
    {
        std::filesystem::rename(filePath, newName, errRe);
        if (errRe)
            logger.LogError("Could not process the current new locations, retrying...");
        return errRe ? false : true;
    }
    return false;
}


std::tuple<std::string, std::string, std::string> APClient::GetLatestRoomData()
{
    if (!std::filesystem::exists(roomDataPath))
    {
        return std::make_tuple("", "", "");
    }
    std::ifstream file(roomDataPath);
    std::string line, host, player, password;
    if (std::getline(file, line) && !line.empty())
    {
        host = line;
    }
    if (std::getline(file, line) && !line.empty())
    {
        player = line;
    }
    if (std::getline(file, line) && !line.empty())
    {
        password = line;
    }
    file.close();
    return std::make_tuple(host, player, password);
}


std::string APClient::PrintGoal()
{
    int victoryOption = Options::GetOption("victory_goal");
    if (victoryOption == -1)
        return "The current victory option is not defined, this could lead to unexpected behavior in your game! Try to connect (or reconnect) first.";
    return "The current victory option is set to " + std::to_string(victoryOption) + ".";
}


void APClient::SetLatestRoomData()
{
    if (currentHost.empty() || currentPlayer.empty())
    {
        return;
    }
    CreateOrClearFile(roomDataPath);
    std::ofstream file;
    file.open(roomDataPath, std::ios::app);
    file << currentHost << '\n' << currentPlayer << '\n' << currentPassword << '\n';
    file.flush();
    file.close();
}


bool APClient::IsKnownHost()
{
    std::string lastHost = std::get<0>(GetLatestRoomData());
    if (lastHost.empty())
        return false;
    return lastHost == currentHost;
}


void APClient::Disconnect()
{
    AP_Shutdown();
    logger.Log("Disconnected from Archipelago");
}


bool APClient::IsConnected()
{
    return AP_GetConnectionStatus() == AP_ConnectionStatus::Authenticated;
}
