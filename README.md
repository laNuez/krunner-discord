# Kord

A KDE Plasma KRunner plugin for quickly opening Discord channels.

Make sure to install `python-dbus` and mv config.json.example to `~/.config/krunner-discord/config.json`

## Try it
```bash
git clone https://github.com/laNuez/krunner-discord.git
cd krunner-discord

mkdir -p ~/.local/share/krunner/dbusplugins/
cp kord.desktop ~/.local/share/krunner/dbusplugins/
kquitapp6 krunner
python3 main.py
```

## Installation
Run `install.sh`

## Recommendations
Use the [Auto Active](https://store.kde.org/p/2313455) KWin script or similar to automatically bring the Discord window to the foreground when activated.