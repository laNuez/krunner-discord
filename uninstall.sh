#!/bin/bash

# Exit if something fails
set -e

prefix="${XDG_DATA_HOME:-$HOME/.local/share}"
krunner_dbusdir="$prefix/krunner/dbusplugins"
app_dir="$prefix/krunner-discord"

rm $prefix/dbus-1/services/org.kde.kord.service
rm $krunner_dbusdir/kord.desktop
rm -rf $app_dir
kquitapp6 krunner

