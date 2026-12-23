"""
WHAT THIS SCRIPT DOES
This script goes through every transcript .txt file inside the
dataset folder and checks whether the station name appears in the
first or second line of the file.

The station and year come from the top-level folder each file sits
in. For example, every file under "abc 08" belongs to station "abc"
in the year 2008. Since the folders are organized by station AND
year, the script adds up the results of every station that shares a
year, so you get one total per year (plus a per-station breakdown).

A file counts as "has station" if the station name shows up as its
own word in line 1 or line 2, ignoring upper/lower case. So for an
"abc 08" file, "ABC", "abc" and "ABC-ENT" all count, but a word like
"ABCD" does not.

This script is READ-ONLY. It never changes any transcript. It prints
a summary, and writes a CSV listing every file and whether it had
the station name, so you can look up exactly which files do and
don't.

HOW TO RUN THIS SCRIPT
1. Open a terminal.
2. Move into the folder that contains the dataset folder, for
   example: cd "path/to/Test Folder"
3. Check DATASET_DIR below matches the name of your dataset folder.
4. Run the script with: python count_station_headers.py
"""

import csv
import os
import re
from collections import defaultdict

# ---------- SETTINGS: change these before running ----------

# the folder that contains the station folders, like "abc 08"
DATASET_DIR = "test_dataset"

# how many lines from the top of each file to check
LINES_TO_CHECK = 2

# per-file results are written here
REPORT_CSV = "station_header_report.csv"

# matches station folder names like "abc 08" -> station "abc", year "08"
STATION_FOLDER = re.compile(r"^(.+?)\s+(\d{2})$")


def first_lines(path, n):
    lines = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            lines.append(line.rstrip("\n"))
            if len(lines) == n:
                break
    return lines


def has_station(lines, station):
    # station must be its own word, so "ABC-ENT" counts but "ABCD" does not
    pattern = re.compile(rf"(?<![A-Za-z0-9]){re.escape(station)}(?![A-Za-z0-9])", re.IGNORECASE)
    return any(pattern.search(line) for line in lines)


# year -> {"with": n, "without": n}, and (year, station) -> same
by_year = defaultdict(lambda: {"with": 0, "without": 0})
by_station = defaultdict(lambda: {"with": 0, "without": 0})
rows = []
skipped = []

for folder in sorted(os.listdir(DATASET_DIR)):
    folder_path = os.path.join(DATASET_DIR, folder)
    if not os.path.isdir(folder_path):
        continue
    match = STATION_FOLDER.match(folder)
    if not match:
        # not a "station YY" folder, leave it out of the counts
        skipped.append(folder)
        continue
    station, year = match.group(1), f"20{match.group(2)}"

    for root, _, files in os.walk(folder_path):
        for file in sorted(files):
            if not file.lower().endswith(".txt"):
                continue
            path = os.path.join(root, file)
            found = has_station(first_lines(path, LINES_TO_CHECK), station)
            key = "with" if found else "without"
            by_year[year][key] += 1
            by_station[(year, station)][key] += 1
            rows.append([year, station, os.path.relpath(path, DATASET_DIR), "yes" if found else "no"])

# ---------- summary ----------
print(f"Station name in the first {LINES_TO_CHECK} lines, per year\n")
print(f"{'Year':<6}{'Station':<10}{'With':>8}{'Without':>10}{'Total':>8}")
print("-" * 42)
grand = {"with": 0, "without": 0}
for year in sorted(by_year):
    for (y, station), counts in sorted(by_station.items()):
        if y == year:
            total = counts["with"] + counts["without"]
            print(f"{'':<6}{station:<10}{counts['with']:>8}{counts['without']:>10}{total:>8}")
    counts = by_year[year]
    total = counts["with"] + counts["without"]
    print(f"{year:<6}{'ALL':<10}{counts['with']:>8}{counts['without']:>10}{total:>8}")
    print("-" * 42)
    grand["with"] += counts["with"]
    grand["without"] += counts["without"]
print(f"{'TOTAL':<16}{grand['with']:>8}{grand['without']:>10}{grand['with'] + grand['without']:>8}")

if skipped:
    print(f"\nSkipped folders (not named like 'station YY'): {', '.join(skipped)}")

with open(REPORT_CSV, "w", newline="", encoding="utf-8") as out:
    writer = csv.writer(out)
    writer.writerow(["Year", "Station", "Relative Path", "Station In First Lines"])
    writer.writerows(rows)
print(f"\nPer-file results written to {REPORT_CSV}")
