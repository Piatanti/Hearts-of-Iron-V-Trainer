#!/usr/bin/env python3
"""
Hearts of Iron V Save Editor – Edit resources, research, and factories.
Open source – no game memory modification.
"""

import os
import json
import shutil
from datetime import datetime

SAVE_FILE = os.path.expandvars(r"%USERPROFILE%\Documents\Paradox Interactive\Hearts of Iron V\save games\savegame.hoi5")
BACKUP_DIR = os.path.expanduser("~/HOIV_Backups")

def backup_save():
    if not os.path.exists(SAVE_FILE):
        print("❌ Save file not found. Play the game first.")
        return False
    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_path = os.path.join(BACKUP_DIR, f"save_{timestamp}.hoi5")
    shutil.copy2(SAVE_FILE, backup_path)
    print(f"✅ Backup created: {backup_path}")
    return True

def edit_resources():
    print("⚠️ This script is a placeholder. The full trainer is in Releases.")
    print("📦 The trainer supports editing manpower, resources, research, and more.")

if __name__ == "__main__":
    if backup_save():
        edit_resources()
        input("Press Enter to exit...")