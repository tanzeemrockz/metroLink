## BLED short for Bluetooth Low Energy Daemon (idk if it's even suitable lol)

import asyncio
from bleak import BleakClient, BleakScanner

CNAME = "metroWand"
NOTIFY_UUID = "abcd1234-1234-1234-1234-1234567890ab"
CMD_UUID = "dcba4321-1234-1234-1234-1234567890ab"

samples = []

async def send_cmd(client, cmd: str):
    await client.write_gatt_char(CMD_UUID, cmd.encode("utf8"))
    print(f"sent to wand: {cmd}")

async def bled_loop(on_cast):
    print(f"Scanning for {CNAME}...")

    device = await BleakScanner.find_device_by_name(CNAME, timeout=20.0)

    if not device:
        print(f"{CNAME} NOT FOUND!")
        return

    async with BleakClient(device) as client:
        print("connected")

        def handle_notify(_sender, data: bytearray):
            parts = data.decode("utf8").split(",")

            if len(parts) != 7:
                return

            ax, ay, az, gx, gy, gz, btn = map(float, parts)

            if int(btn) == 1:
                samples.append([ax, ay, az, gx, gy, gz])
            elif samples:
                cmd = on_cast(list(samples))
                samples.clear()

                if cmd:
                    asyncio.create_task(send_cmd(client, cmd))

        await client.start_notify(NOTIFY_UUID, handle_notify)

        while client.is_connected:
            await asyncio.sleep(0.1)
