#pragma once

#include "Logger.h"
#include "WorldData.h"
#include "Archipelago.h"

#include <string>
#include <sstream>
#include <filesystem>
#include <system_error>
#include <fstream>
#include <vector>
#include <unordered_map>
#include <tuple>
#include <json/json.h>


/// @brief Archipelago client wrapper using APCpp
class APClient
{
public:
    /// @brief Create APClient with logger reference, and AP data paths that will be created if it doesn't exist
    /// @param logger Logger instance
    /// @param itemPath Path to AP items data file
    /// @param locationPath Path to AP locations data file
    /// @param optionPath Path to AP options data file
    /// @param roomPath Path to AP current room informations data file
    /// @param flagPath Path to AP related flags data file
    /// @param mapPath Path to AP map infos data file
    APClient(
        Logger& logger,
        const std::string& itemPath,
        const std::string& locationPath,
        const std::string& optionPath,
        const std::string& roomPath,
        const std::string& flagPath,
        const std::string& mapPath
    );

    /// @brief Connect to Archipelago
    /// @param host Server host
    /// @param player Player name
    /// @param password Server password (optional)
    void Connect(const std::string& host, const std::string& player, const std::string& password = "");

    /// @brief Update the client (is called periodically) to process any new AP messages
    /// and recently checked ingame locations
    void Update();

    /// @brief Receive a location from Archipelago
    /// @param locationId The Id of the received location
    void ReceiveCheckedLocation(int64_t locationId);

    /// @brief Receive a death link from Archipelago
    void ReceiveDeathLink();

    /// @brief Receive a scout result from Archipelago
    /// @param scoutResult A vector of AP_NetworkItem, giving informations for the received scout
    void ReceiveScout(std::vector<AP_NetworkItem> scoutResult);

    /// @brief Receive an item from Archipelago
    /// @param itemId The Id of the received item
    /// @param notify False if the item has already been notified/collected
    void ReceiveItem(int64_t itemId, bool notify);

    /// @brief Checks if the given location name is a victory event
    /// @param locationName The name of the given location to check
    /// @return True if the location is the correct configured victory or else false
    bool CheckVictoryLocation(const std::string& locationName);

    /// @brief Checks if the given location name is a hint location, and if so then send the associated hints
    /// @param locationName The name of the given location to check
    /// @return True if the location is a hint or else false
    bool CheckHint(const std::string& locationName);

    /// @brief Sends the current map id to the server to manage map auto tabbing
    /// @param mapId The string id of the map to send
    void SendMapData(const std::string& mapId);

    /// @brief Checks if the given location name is a signal, and if so then execute the correct signal action
    /// @param locationName The name of the given location to check
    /// @return True if the location is a signal or else false
    bool CheckSignal(const std::string& locationName);

    /// @brief When connected, write options to AP options data file, overriding previous content
    void WriteOptionData();

    /// @brief Clear and reset AP related data files
    void ClearData();

    /// @brief Read AP room data file and gets the latest values in it
    /// @return A tuple for the saved host, player and password
    std::tuple<std::string, std::string, std::string> GetLatestRoomData();

    /// @brief Print the current goal option number
    /// @return String text containing the current goal option number
    std::string PrintGoal();

    /// @brief Enable/disable deathlink on the current seed, if possible
    /// @return String text containing some informations to print, optional
    std::string ToggleDeathLink();

    /// @brief Disconnect from Archipelago
    void Disconnect();

    /// @brief Check if client is connected
    /// @return True if connected
    bool IsConnected();

private:
    Logger& logger;

    const std::string itemDataPath;
    const std::string locationDataPath;
    const std::string optionDataPath;
    const std::string roomDataPath;
    const std::string flagDataPath;
    const std::string mapDataPath;

    std::string currentHost = "";
    std::string currentPlayer = "";
    std::string currentPassword = "";

    std::filesystem::file_time_type locationDataLastCheckTime;
    bool triggerEventOnOptionReceived = false;

    std::vector<std::string> storedInventory;

    bool deathlinkEnabled = false;
    bool deathlinkIsReady = false;

    /// @brief Register all AP client options callbacks
    void RegisterAllOptionsCallbacks();

    /// @brief Create the specified AP data file if it doesn't exist,
    /// or clear it completely if it already exist (depending on parameters)
    /// @param filePath Path to the AP data file
    /// @param create Set to true to create the file, default to true
    /// @param clear Set to true to clear the file, default to true
    void CreateOrClearFile(const std::string& filePath, bool create = true, bool clear = true);

    /// @brief Delete the specified AP data file
    /// @param filePath Path to the AP data file
    /// @return True if deleted or if it did not exist, of else false
    bool DeleteFile(const std::string& filePath);

    /// @brief Rename the specified AP data file to a given name
    /// @param filePath Path to the AP data file
    /// @param newName The new name to use
    /// @return True if renamed, or else false
    bool RenameFile(const std::string& filePath, const std::string& newName);

    /// @brief Write the current rooms values to AP room data file
    void SetLatestRoomData();

    /// @brief Checks if the latest host is also the current host
    /// @return True if the latest host is also the current host
    bool IsKnownHost();


    /// @brief Internal Options class to receive options from client callbacks
    class Options
    {
    public:
        Options() = delete;

        /// @brief Add or update the value for an option
        /// @param optionName Name of the option
        /// @param optionValue Int value of the option
        static void SetOption(const std::string& optionName, int optionValue)
        {
            auto it = allOptions.find(optionName);
            if (it != allOptions.end())
                allOptions[optionName] = optionValue;
            else
                allOptions.emplace(optionName, optionValue);
        }

        /// @brief Get the current option value
        /// @param optionName Name of the option
        /// @return Int value of the option, or -1 if the option was not set
        static int GetOption(const std::string& optionName)
        {
            auto it = allOptions.find(optionName);
            return it != allOptions.end() ? it->second : -1;
        }

        /// @brief Print all added options
        /// @return String text containing all options in the format "Name: Value"
        static std::string PrintOptions()
        {
            std::string result = "";
            for (const auto& [key, value] : allOptions)
            {
                result += key + ": " + std::to_string(value) + "\n";
            }
            return result;
        }

    private:
        static std::unordered_map<std::string, int> allOptions;
    };
};
