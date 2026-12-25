import libs 
import bled

spells = libs.load_spells()

print(f"loaded {len(spells)} spell(s)")

cmd = libs.cast_spell(spells, 0)
print(f"BLE cmd: {cmd}")

bled.asyncio.run(bled.bled_loop(lambda s: libs.handle_cast(s, spells)))