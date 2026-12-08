# Week 9: Read a filename from the command line and report on the file.
from pathlib import Path
import sys

if len(sys.argv) != 2:
    print("Usage: python text_file_report.py filename")
    sys.exit(2)

filename = sys.argv[1]
path = Path(filename)

try:
    text = path.read_text(encoding="utf-8")
except (OSError, UnicodeError) as error:
    print("Could not read", filename)
    print(error)
    sys.exit(1)

lines = text.splitlines()
words = text.split()
blank_lines = 0

for line in lines:
    if line.strip() == "":
        blank_lines += 1

print("Report for", path.name)
print("Lines:", len(lines))
print("Blank lines:", blank_lines)
print("Words:", len(words))
print("Characters:", len(text))

if lines:
    print("First line:", lines[0])
    longest_line = max(lines, key=len)
    print("Longest line:", len(longest_line), "characters")