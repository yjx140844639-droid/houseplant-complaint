"""Houseplant complaint one-liner, written to entry.txt."""
import os

LINE = "Day 7 without water: I've started photosynthesizing your Wi-Fi password out of spite, and honestly? It's the only thing in this house still connected to me."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
