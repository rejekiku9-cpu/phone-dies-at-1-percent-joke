import os
import sys

ENTRY_LINE = "At 1%, my phone asked if I wanted to enable Low Power Mode — like a doctor suggesting a gym membership at the funeral."

def main():
    if not (1 <= len(ENTRY_LINE) <= 140):
        sys.stderr.write("Error: ENTRY_LINE length must be between 1 and 140 characters\n")
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)
    print("Done")

if __name__ == "__main__":
    main()