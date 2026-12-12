line = 'Read the instructions twice, ask before deleting anything, and never trust a file named final_v2_REAL.'
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as out:
    out.write(line + "\n")
print(line)
