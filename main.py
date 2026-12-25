import asyncio
import json
import socket
import sys
from bleak import BleakClient, BleakScanner

WAND_NAME = "metroWand"
NOTIFY_UID = "abcd1234-1234-1234-1234-1234567890ab"
CMD_UID = "dcba4321-1234-1234-1234-1234-1234567890ab"

GODOT_IP = "127.0.0.1"
GODOT_PORT = 4242

