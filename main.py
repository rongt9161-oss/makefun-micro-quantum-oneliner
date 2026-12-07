import os

# Entry for make.fun: Quantum One-Liner Sprint.
# Writes exactly one line — the entry — to /output/entry.txt.
# 156 characters — inside the 280-character gate.
LINE = "Schrödinger's cat filed a bug report: the feature is both shipped and not shipped, and the fix is in a superposition of 'done' and 'we never promised that.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
