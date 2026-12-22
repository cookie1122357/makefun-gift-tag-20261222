import os

# v3: pointing word "that" sharpens the warning before the twist.
LINE = "To my favorite hostage: Don't eat the red baubles—Grandma's ashes are in that urn. Merry Christmas!"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
