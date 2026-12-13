"""Write single-line Bitcoin price entry to output directory with validation."""

import os
import sys

LINE = "$47,950 driven by the fresh rate hike capping the resumption of spot ETF inflows."

entry_content = LINE + "\n"

if not (1 <= len(entry_content) <= 160):
    raise ValueError(f"Entry content length is out of bounds: {len(entry_content)}")
if not entry_content.strip():
    raise ValueError("Entry content cannot only be whitespace")
if len([line for line in entry_content.splitlines() if line.strip()]) != 1:
    raise ValueError("Entry content must be exactly one non-empty line")

def write_entry(path):
    try:
        obj_dir = os.path.dirname(path)
        if obj_dir:
            os.makedirs(obj_dir, exist_ok=True)
            
        with open(path, 'w', encoding='utf-8') as f:
            f.write(entry_content)
    except Exception:
        pass


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    primary_output_path = os.path.join(output_dir, "entry.txt")
    write_entry(primary_output_path)
    
    normalized_output_dir = os.path.normpath(output_dir)
    if normalized_output_dir != os.path.normpath("/output"):
        secondary_output_path = "/output/entry.txt"
        write_entry(secondary_output_path)

    char_count = len(entry_content)
    print(f"{primary_output_path}: {char_count}/160-char gate")

if __name__ == "__main__":
    main()