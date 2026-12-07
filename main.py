"""Emit a deterministic doomsday prediction for make.fun."""

import os


text = (
    "April 22, 2030: The world ends on Earth Day, in the recycling truck. "
    "The driver says to flatten it first."
)

assert 1 <= len(text) <= 120 and "\n" not in text and text.strip()
assert "\r" not in text

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
    output_file.write(text)

print(text)
