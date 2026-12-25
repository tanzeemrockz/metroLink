import json

def load_spells():
    with open("spells.json", "r") as f:
        return json.load(f)

import time 
from pynput.keyboard import Controller, Key

kb = Controller()
SPECIAL_KEYS = { "shift": Key.shift, "ctrl": Key.ctrl, "alt": Key.alt }

def press_shortcut(keys):
    resolved = [SPECIAL_KEYS.get(k.lower(), k) for k in keys]
    
    for k in resolved:
        kb.press(k)

    time.sleep(0.05)

    for k in reversed(resolved):
        kb.release(k)

def cast_spell(spells, spell_id):
    spell = spells.get(str(spell_id))

    if not spell:
        return None

    press_shortcut(spell["shortcut"])

    r, g, b = spell["led"]

    return f"{r},{g},{b},{spell['rumble']}"

def handle_cast(cast_samples, spells):
    print(f"cast finished. {len(cast_samples)} samples.")
    spell_id = 0
    return cast_spell(spells, spell_id)

