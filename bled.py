## BLED short for Bluetooth Low Energy Daemon (idk if it's even suitable lol)

import asyncio
from bleak import BleakClient, BleakScanner

CNAME = "metroWand"
NOTIFY_UUID = "abcd1234-1234-1234-1234-1234567890ab"
CMD_UUID = "dcba4321-1234-1234-1234-1234-1234567890ab"

def on_notify(_sender, data: bytearray):
    print("Raw BLE: ", data.decode("utf8"))

async def bled_loop():
    print(f"Scanning for {CNAME}...")

    device = await BleakScanner.find_device_by_name(CNAME, timeout=20.0)

    if not device:
        print(f"{CNAME} NOT FOUND!")
        return

    async with BleakClient(device) as client:
        print("connected")
        await client.start_notify(NOTIFY_UUID, on_notify)

        while client.is_connected:
            await asyncio.sleep(0.1)
