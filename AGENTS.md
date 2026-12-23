# Project context: News transcript station-header count

Read this first. It records where the work stands and what has been agreed, so a new agent
can continue without the user re-explaining.

## Goal

For the real news-transcript dataset, count **per year** how many transcript `.txt` files
have their station's name in the **first or second line** of the file, and which ones don't.
The station and year come from the station folder name (e.g. `KSTP 08` = station `KSTP`,
year 2008). Files are organized by station-and-year, not by year, so results from every
station folder of the same year are summed into one total per year (with a per-station
breakdown).

## Where things live (all on `c:\Users\admin\Desktop`)

| Path | What it is |
|---|---|
| `Test Folder\` (this workspace) | Sandbox with synthetic data and the prototype script |
| `Test Folder\test-data.py` | Generates `test_dataset\` (deletes and rebuilds it every run) |
| `Test Folder\count_station_headers.py` | Prototype counter, works on `test_dataset\` |
| `Test Folder\station_header_report.csv` | Per-file output of the prototype |
| `Extracted\` | **The real dataset** (unzipped) |
| `Extracted\important.md` | Full list of issues found in the real data. **Read it before writing the real script.** |
| `Codes Used\` | Earlier team scripts (folder renaming, month filtering, merging, manifest, txt->pdf) |
| `YYYY Available Txt News Transcripts.zip` / `_index.csv` | Original zips and manifests (2004-2024) |

Real dataset layout:

```
Extracted\
  2008 Available  Txt News Transcripts\        <- year group (note: double space in 2008 only)
    2008 Jul-Nov Txt News Transcripts\
      KSTP 08\                                 <- "STATION YY" (station names can be multi-word: "NBC News Now 20")
        October 08\                            <- "Month YY"
          101508\                              <- MMDDYY day folder
            KSTP 101508 0600PM CT 5 News at 6.txt
```

Years present in `Extracted`: 2004, 2008, 2012, 2016, 2020 (251,281 `.txt` files). No 2024 folder.

Real transcript header format:

```
KSTP                              <- line 1: station/feed code, padded with spaces
OCT 15 2008  5 NEWS AT 6          <- line 2: "MON D YYYY  PROGRAM NAME"
[**06:00:01 PM**] ...             <- transcript text
```

## Test dataset conventions (already built)

- Stations `abc, cbs, cnn, nbc, fox, msnbc`, years 08-12, folders `station YY\Month YY\MMDDYY\`.
- File names: `ABC 090408 0130AM CT Evening News.txt` (date is MMDDYY, 2-digit year).
- Station name is randomly on line 1, on line 2, or absent. Files without it on lines 1-2
  contain **no station name anywhere** in their content, so they're easy to spot.
- `count_station_headers.py`: station must appear as its own word, case-insensitive
  (`ABC-ENT` counts, `ABCD` and `MSNBC`-for-`nbc` don't). Prints a per-year/per-station table
  and writes the per-file CSV. It is read-only.

## Decisions made so far

1. **2020 station folders were mislabeled `16`; fixed.** All 15 folders in
   `Extracted\2020 ...\2020 Jul-Nov Txt News Transcripts\` renamed `X 16` -> `X 20`.
   (`Desktop\2020 Available Txt News Transcripts_index.csv` still has the old `16` paths.)
2. Same overall process as the prototype: station + year from the station folder, check
   lines 1-2, sum per year, per-station breakdown, per-file CSV, never modify transcripts.
3. Skip `__MACOSX`, `.DS_Store`, `._*` and non-`.txt` files (there are PDFs in `MSNBC 16`).

## Open decisions (ask the user before writing the real script)

See `Extracted\important.md` for the evidence behind each.

- **What counts as "has the station name"?** Line-1 codes often differ from folder names
  (`FOXNEWS` -> `FNC`/`FOXN`, `ABC News` -> `ABCN`, `NBC News Now` -> `NBCNN`, `CBS News` -> `CBSN`,
  `PBS` -> `PBSOM2`/`PBS-CH`/..., `ABC` -> `NDSABC`/`ABCLAX`, ...). Options discussed:
  literal match only; an alias table (assistant's recommendation); or line 1 only.
 Section 4 of `important.md` lists every alias/variant and look-alike with comments and a
 suggested yes/no for each. Two need the user's call: `WCCO-AM` (WCCO radio) and `CBSNMIN`
 (CBSN Minnesota, WCCO's streaming channel). `NBA-ENT` in `NBC 20` is NBA TV, not a typo.
- **Line 2 is unreliable as a station signal**: it's the program name, which often names the
  station or its network (`ABC WORLD NEWS TONIGHT`, `FOX 9 NEWS AT 6` in KMSP). Section 2 of
  `important.md` lists all 864 such unique program names, tagged own / same network / other.
- **Files whose line 1 is a different station** (e.g. `TPT 04` is entirely KARE/KSTP/WCCO/KMSP/WFTC;
  `FOX 16` contains 20+ other feeds): count as "no", or report separately as misfiled?
- **Structural problems** (Section 3 of `important.md`), not fixed yet:
  - `2016\<station> 16\July 16\` contains 6,596 July 2008 files (`070108`-`073108` day folders),
    all exact duplicates of files in the 2008 folder.
  - `2020\<station> 20\April 20\` contains April 2022 files (`040122`-`042822`).
  - 2016 has `January 16` folders and 2020 has all 12 months despite the `Jul-Nov` name.
  - Whether to count by station-folder year or by the date in each file.

## Suggested next steps

1. Get the user's answers on the open decisions above.
2. Write the real counter (e.g. adapt `count_station_headers.py` with a `DATASET_DIR` that walks
   `Extracted\*\*Jul-Nov*\`, the agreed matching rule, and skip/flag rules), run it, and
   report per-year totals plus the per-file CSV.
3. Keep scripts in the team's style (see `Codes Used\`): docstring at top explaining what it
   does and how to run it, a SETTINGS block, preview/read-only by default.
