categories = {
    "photo editing":    ["Photoshop", "GIMP", "Krita", "Darktable", "RawTherapee", "Pinta"],
    "video editing":    ["Premiere", "Kdenlive", "Shotcut", "OpenShot", "Blender", "Pitivi"],
    "vector graphics":  ["Illustrator", "Inkscape", "Karbon", "Gravit Designer", "LibreOffice Draw"],
    "word processor":   ["Word", "LibreOffice Writer", "OnlyOffice", "AbiWord", "Calligra Words"],
    "spreadsheet":      ["Excel", "LibreOffice Calc", "Gnumeric", "OnlyOffice Spreadsheets", "Calligra Sheets"],
    "presentation":     ["PowerPoint", "LibreOffice Impress", "OnlyOffice Presentation", "Calligra Stage", "Reveal.js"],
    "code editor":      ["VSCode", "VSCodium", "Neovim", "Helix", "Kate", "Geany"],
    "audio editing":    ["Audition", "Audacity", "Ardour", "LMMS", "Tenacity", "Mixxx"],
    "ui design":        ["Figma", "Penpot", "Inkscape", "Pencil Project", "Quant-UX"],
    "note taking":      ["Notion", "Obsidian", "Joplin", "Logseq", "Standard Notes", "AppFlowy"],
    "browser":          ["Chrome", "Firefox", "LibreWolf", "Brave", "Ungoogled Chromium", "Falkon"],
    "video calls":      ["Zoom", "Jitsi Meet", "BigBlueButton", "Element", "Nextcloud Talk"],
    "messaging":        ["WhatsApp", "Signal", "Element", "Briar", "Session", "Threema"],
    "email":            ["Outlook", "Thunderbird", "Geary", "Evolution", "Claws Mail"],
    "cloud storage":    ["Google Drive", "Nextcloud", "Syncthing", "Seafile", "Owncloud"],
    "music player":     ["Spotify", "Rhythmbox", "Clementine", "Strawberry", "Lollypop"],
    "vpn":              ["NordVPN", "WireGuard", "OpenVPN", "ProtonVPN", "Mullvad"],
    "project management": ["Jira", "Taiga", "OpenProject", "Plane", "Wekan"],
    "password manager": ["1Password", "Bitwarden", "KeePassXC", "Passbolt", "Vaultwarden"],
    "3d modelling":     ["Maya", "Blender", "FreeCAD", "OpenSCAD", "Wings 3D"],
}

# build reverse lookup — any app name points to its category
reverse_lookup = {}
for cat in categories:
    for app in categories[cat]:
        reverse_lookup[app.lower()] = cat

print("=== FOSS Alternative Finder ===")
print("Type 'quit' anytime to exit.")
print()
print("Categories:")
for cat in categories:
    print("  - " + cat)

while True:
    print()
    user_input = input("Enter a category or app name: ").lower().strip()

    if user_input == "quit":
        print("Seems like the work is done . Byeee!")
        break

    elif user_input in categories:
        print()
        print("Apps in '" + user_input + "':")
        for app in categories[user_input]:
            print("  - " + app)

    elif user_input in reverse_lookup:
        cat = reverse_lookup[user_input]
        print()
        print("Other alternatives in the same category (" + cat + "):")
        for app in categories[cat]:
            if app.lower() != user_input:
                print("  - " + app)

    else:
        print("Not found. Please enter a valid category or app name.")