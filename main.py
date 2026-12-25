import libs 
import bled

spells = libs.load_spells()

print(spells)

cmd = libs.cast_spell(spells, 0)
print(f"BLE cmd: {cmd}")

bled.asyncio.run(bled.bled_loop())