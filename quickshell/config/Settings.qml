// quickshell/config/Settings.qml
pragma Singleton

import QtQuick
import QtCore

QtObject {
    property string profileImage: "https://cdn.discordapp.com/avatars/196292133496422400/0b2bb604fc48587da279cb75c3f01d54.webp?size=64"
    property string weatherCity: "Zaporizhzhia"

    property string wallpaperFolder: "/home/dionisiy/Pictures/SFW"
    property string favoriteWallpaper: "/home/dionisiy/Pictures/Wallpapers/SFW/fav.png"
    property string currentWallpaper: "/home/dionisiy/Pictures/Wallpapers/SFW/wallhaven-lymr3r_1920x1080.png"  
    // wallhaven-jx769q_1920x1080.png
    // wallhaven-5gj8w9_1920x1080.png
    
    // wallhaven-o58k9m_1920x1080.png
    // wallhaven-gpe8d3_1920x1080.png
    // 131586079_p0.png - needs downscaling
    // wallhaven-6lqvql_1920x1080
    // wallhaven-43vgyn_1920x1080

    // function loadSettings() {
    //     let wc = settings.value("weatherCity", "Dinslaken");
    //     weatherCity = (wc !== undefined && wc !== null) ? wc : "Dinslaken";
    //     let pi = settings.value("profileImage", "https://cdn.discordapp.com/avatars/196292133496422400/0b2bb604fc48587da279cb75c3f01d54.webp?size=64");
    //     profileImage = (pi !== undefined && pi !== null) ? pi : "https://cdn.discordapp.com/avatars/196292133496422400/0b2bb604fc48587da279cb75c3f01d54.webp?size=64";
    //     let tempUnit = settings.value("weatherTempUnit", "celsius")
    //     useFahrenheit = (tempUnit === "fahrenheit")
    //     wallpaperFolder = settings.value("wallpaperFolder", "/home/lysec/nixos/assets/wallpapers")
    //     currentWallpaper = settings.value("currentWallpaper", "")
    //     videoPath = settings.value("videoPath", "/home/lysec/Videos")
    //     console.log("Loaded profileImage:", profileImage)
    // }

    // function saveSettings() {
    //     settings.setValue("weatherCity", weatherCity)
    //     settings.setValue("profileImage", profileImage)
    //     settings.setValue("weatherTempUnit", useFahrenheit ? "fahrenheit" : "celsius")
    //     settings.setValue("wallpaperFolder", wallpaperFolder)
    //     settings.setValue("currentWallpaper", currentWallpaper)
    //     settings.setValue("videoPath", videoPath)
    //     settings.sync()
    //     console.log("Saving profileImage:", profileImage)
    // }

    // Property change handlers to auto-save (all commented out for explicit save only)
    // onWeatherCityChanged: saveSettings()
    // onProfileImageChanged: saveSettings()
    // onUseFahrenheitChanged: saveSettings()
} 