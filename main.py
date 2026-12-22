import os

# v2: tighter tag voice, twist lands on the urn.
LINE = "To my favorite hostage: Don't eat the red baubles—Grandma's ashes are in the urn. Merry Christmas!"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
