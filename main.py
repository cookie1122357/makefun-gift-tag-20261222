import os

# v1 draft gift tag.
LINE = "To: my favorite hostage. Do not eat the red baubles. Grandma is in the urn. Merry Christmas!"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
