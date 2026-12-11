"""Funniest one-line excuse for being late.

Writes a single line (<=200 chars) to /output/entry.txt.
"""
import os

EXCUSE = "My couch took me hostage this morning — it only let me go after I promised to come home early for once."

def main():
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars"
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
