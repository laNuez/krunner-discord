#!/usr/bin/python3

import dbus.service
from dbus.mainloop.glib import DBusGMainLoop
from gi.repository import GLib
import os
import json
import subprocess
from pathlib import Path

DBusGMainLoop(set_as_default=True)

objpath = "/runner" # Default value for X-Plasma-DBusRunner-Path metadata property
iface = "org.kde.krunner1"

xdg_config = Path(os.environ.get("XDG_CONFIG_HOME") or "~/.config").expanduser()
CONFIG = xdg_config / "krunner-discord" / "config.json"

def load_config():
    with open(CONFIG) as f:
        return json.load(f)

def find_alias(config, query: str):
    query_lower = query.lower()
    matches = []

    for dm in config["dms"]:
        if any(alias.lower().startswith(query_lower) for alias in dm.get("alias", [])):
            matches.append((
                f"discord:///channels/@me/{dm['id']}",
                f"{dm['alias'][0]} - Discord DM",
                "discord",
                100,
                1.0,
                {}
            ))

    for server in config["servers"]:
        server_name = server["alias"][0]

        # default channel
        if any(alias.lower().startswith(query_lower) for alias in server.get("alias", [])):
            matches.append((
                f"discord:///channels/{server['id']}/{server['default']}",
                f"{server_name} - Discord",
                "discord",
                100,
                1.0,
                {}
            ))

        for channel in server["channels"]:
            if any(alias.lower().startswith(query_lower) for alias in channel.get("alias", [])):
                matches.append((
                    f"discord:///channels/{server['id']}/{channel['id']}",
                    f"{channel['alias'][0]} {server_name} - Discord",
                    "discord",
                    100,
                    1.0,
                    {}
                ))

        # exact match show every channel
        if server_name.lower() == query_lower:
            for channel in server.get("channels", []):
                channel_name = channel["alias"][0]
                matches.append((
                    f"discord:///channels/{server['id']}/{channel['id']}",
                    f"{channel_name} | {server_name} - Discord",
                    "discord",
                    100,
                    1.0,
                    {}
                ))

    return matches

class Runner(dbus.service.Object):
    def __init__(self):
        dbus.service.Object.__init__(self, dbus.service.BusName("org.kde.kord", dbus.SessionBus()), objpath)

    @dbus.service.method(iface, in_signature='s', out_signature='a(sssida{sv})')
    def Match(self, query: str):        
        # if query == "hello":
            # data, text, icon, type (KRunner::QueryType), relevance (0-1), properties (subtext, category, multiline(bool) and urls)
            # return [("Hello", "Hello from kord!", "document-edit", 100, 1.0, {'subtext': 'Demo Subtext'})]
        config = load_config()
        return find_alias(config, query)

    @dbus.service.method(iface, out_signature='a(sss)')
    def Actions(self):
        # id, text, icon
        return [("id", "Tooltip", "planetkde")]

    @dbus.service.method(iface, in_signature='ss')
    def Run(self, data: str, action_id: str):
        subprocess.Popen(['xdg-open', data])


runner = Runner()
loop = GLib.MainLoop()
loop.run()
