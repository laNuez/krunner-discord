#!/bin/bash

# Standalone install script for copying files

set -e

prefix="${XDG_DATA_HOME:-$HOME/.local/share}"
krunner_dbusdir="$prefix/krunner/dbusplugins"
services_dir="$prefix/dbus-1/services/"
app_dir="$prefix/krunner-discord"

mkdir -p $krunner_dbusdir
mkdir -p $services_dir
mkdir -p $app_dir

cp main.py uninstall.sh config.json.example "$app_dir/"
chmod +x "$app_dir/main.py"
chmod +x "$app_dir/uninstall.sh"

cp kord.desktop $krunner_dbusdir
printf "[D-BUS Service]\nName=org.kde.kord\nExec=\"$app_dir/main.py\"" > $services_dir/org.kde.kord.service

kquitapp6 krunner

