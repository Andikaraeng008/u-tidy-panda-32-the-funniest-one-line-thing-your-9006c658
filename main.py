import os

# One line, at most 120 characters, per the official gate.
TEXT = "I survived your thesis, 400 updates, and soup. It was the unplugged charger that got me."

assert 1 <= len(TEXT) <= 120
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
