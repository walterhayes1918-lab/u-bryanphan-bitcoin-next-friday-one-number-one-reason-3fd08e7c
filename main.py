import os
line = "$49,240 next Friday: with fear at 7 after Q4 long liquidations topped $10B, crowded shorts — not fresh sellers — fuel the next leg up."
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w") as f:
    f.write(line + "\n")
