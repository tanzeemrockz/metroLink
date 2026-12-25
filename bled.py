import asyncio
from bleak import BleakClient, BleakScanner

CNAME = "metroWand"
NOTIFY_UUID = "abcd1234-1234-1234-1234-1234567890ab"
CMD_UUID = "dcba43211234-1234-1234-1234-234567890ab"

