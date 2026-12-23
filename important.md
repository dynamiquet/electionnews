# Important: issues found in the Extracted transcripts

Generated from a full read-only scan of every `.txt` transcript under `Extracted` (251,281 files). Paths below are relative to each year's `YYYY Jul-Nov Txt News Transcripts` folder.

## Fixed so far

- **2020 station folders were labeled `16`.** All 15 station folders in `2020 Available Txt News Transcripts/2020 Jul-Nov Txt News Transcripts` were renamed from `X 16` to `X 20` (e.g. `ABC 16` -> `ABC 20`, `NBC News Now 16` -> `NBC News Now 20`). Likely cause: `Codes Used/add_year_to_folders.py` was run with `YEAR = "16"` on the 2020 set.
  - Side effect: `Desktop/2020 Available Txt News Transcripts_index.csv` still lists the old `... 16\` paths and is now stale.

## Section 1: Line 1 station code vs. the station folder

Line 1 of every transcript is a station/feed code (e.g. `KSTP`), padded with spaces. No file has an empty line 1. The table lists **every unique line-1 code** for every station folder, with how many files use it.

Classification:

- **exact**: same as the folder's station name (case-insensitive).
- **alias**: a different spelling of the same station (judgment call): `FOXNEWS` = `FNC`, `FOXN`; `ABC News` = `ABCN`; `CBS News` = `CBSN`; `NBC News Now` = `NBCNN`; `Kgan` = `KGAN`.
- **variant (word match)**: contains the station as its own word, e.g. `ABC-ENT`. The test script's matching rule already counts these.
- **variant (substring only)**: contains the station name glued to other letters, e.g. `NDSABC`, `ABCLAX`, `PBSOM2`, `CBSLAX-ENT`. The current word-boundary rule would say **no**.
- **DIFFERENT station**: names some other station/feed entirely (e.g. `BLOOMBERG` inside `CBS 04`). These files look misfiled or are a different feed.

### 2004

| Station folder | Files | Line 1 code | Count | Class | Example file |
|---|---|---|---|---|---|
| ABC 04 | 1809 | `ABC` | 1809 | exact | `ABC 04\August 04\080104\ABC 080104 0500PM  ABC World News Tonight.txt` |
| CBS 04 | 1404 | `CBS` | 1240 | exact | `CBS 04\August 04\080104\CBS 080104 0530PM  CBS Evening News.txt` |
|  |  | `BLOOMBERG` | 164 | **DIFFERENT station** | `CBS 04\August 04\080304\CBS 080304 0100PM  Marketline.txt` |
| CNN 04 | 3723 | `CNN` | 3418 | exact | `CNN 04\August 04\080104\CNN 080104 0100AM  Next.txt` |
|  |  | `CNBC` | 305 | **DIFFERENT station** | `CNN 04\August 04\081104\CNN 081104 0100AM  General Programming.txt` |
| FOX 04 | 119 | `FOX` | 119 | exact | `FOX 04\August 04\080104\FOX 080104 0900AM  FOX News Sunday.txt` |
| FOXNEWS 04 | 3787 | `FOXN` | 3573 | alias | `FOXNEWS 04\August 04\080104\FOXNEWS 080104 0100PM  Fox News Live Weekend.txt` |
|  |  | `FNC` | 214 | alias | `FOXNEWS 04\August 04\080104\FOXNEWS 080104 0400PM  The Fox Report.txt` |
| KARE 04 | 928 | `KARE` | 926 | exact | `KARE 04\August 04\080104\KARE 080104 1000PM  KARE 11 News.txt` |
|  |  | `WHBF` | 2 | **DIFFERENT station** | `KARE 04\September 04\090604\KARE 090604 0500PM  Early Eve News.txt` |
| KMSP 04 | 741 | `KMSP` | 665 | exact | `KMSP 04\August 04\080104\KMSP 080104 0900PM  Fox Nine News.txt` |
|  |  | `KARE` | 28 | **DIFFERENT station** | `KMSP 04\August 04\081904\KMSP 081904 0500AM  First Edition.txt` |
|  |  | `KSTP` | 26 | **DIFFERENT station** | `KMSP 04\August 04\081904\KMSP 081904 0500AM  Eyewitness News.txt` |
|  |  | `WCCO` | 18 | **DIFFERENT station** | `KMSP 04\August 04\081904\KMSP 081904 0500PM  Four News.txt` |
|  |  | `WFTC` | 4 | **DIFFERENT station** | `KMSP 04\August 04\081904\KMSP 081904 1000PM  Ten  10.txt` |
| KSTP 04 | 1197 | `KSTP` | 1093 | exact | `KSTP 04\August 04\080104\KSTP 080104 0530PM  Eyewitness News.txt` |
|  |  | `KARE` | 41 | **DIFFERENT station** | `KSTP 04\August 04\082104\KSTP 082104 0500PM  KARE11 News.txt` |
|  |  | `WCCO` | 31 | **DIFFERENT station** | `KSTP 04\August 04\082104\KSTP 082104 0500PM  Four News.txt` |
|  |  | `KMSP` | 26 | **DIFFERENT station** | `KSTP 04\August 04\082104\KSTP 082104 0900PM  Fox Nine News.txt` |
|  |  | `WFTC` | 6 | **DIFFERENT station** | `KSTP 04\August 04\082104\KSTP 082104 1000PM  Ten  10.txt` |
| MSNBC 04 | 3705 | `MSNBC` | 3182 | exact | `MSNBC 04\August 04\080104\MSNBC 080104 0100AM  MSNBC Investigates.txt` |
|  |  | `HLN` | 523 | **DIFFERENT station** | `MSNBC 04\August 04\081204\MSNBC 081204 0100AM  Headline News.txt` |
| NBC 04 | 2124 | `NBC` | 2013 | exact | `NBC 04\August 04\080104\NBC 080104 0530PM  Nightly News Weekend.txt` |
|  |  | `MSNBC` | 111 | **variant (substring only)** | `NBC 04\August 04\081104\NBC 081104 0100AM  Hardball with Chris Matthews.txt` |
| PBS 04 | 561 | `PBS` | 561 | exact | `PBS 04\August 04\080204\PBS 080204 0530PM  Nightly Business Report.txt` |
| TPT 04 | 156 | `KARE` | 49 | **DIFFERENT station** | `TPT 04\August 04\080704\TPT 080704 0500PM  KARE11 News.txt` |
|  |  | `KSTP` | 42 | **DIFFERENT station** | `TPT 04\August 04\080704\TPT 080704 0500PM  Eyewitness News.txt` |
|  |  | `WCCO` | 33 | **DIFFERENT station** | `TPT 04\August 04\080704\TPT 080704 0500PM  Four News.txt` |
|  |  | `KMSP` | 27 | **DIFFERENT station** | `TPT 04\August 04\080704\TPT 080704 0900PM  Fox Nine News.txt` |
|  |  | `WFTC` | 5 | **DIFFERENT station** | `TPT 04\October 04\100904\TPT 100904 1000PM  Ten  10.txt` |
| WCCO 04 | 781 | `WCCO` | 724 | exact | `WCCO 04\August 04\080104\WCCO 080104 0530PM  Four News.txt` |
|  |  | `KARE` | 22 | **DIFFERENT station** | `WCCO 04\August 04\080204\WCCO 080204 0500AM  First Edition.txt` |
|  |  | `KSTP` | 21 | **DIFFERENT station** | `WCCO 04\August 04\080204\WCCO 080204 0500AM  Eyewitness News.txt` |
|  |  | `KMSP` | 12 | **DIFFERENT station** | `WCCO 04\August 04\080204\WCCO 080204 0500AM  Nine News.txt` |
|  |  | `WFTC` | 2 | **DIFFERENT station** | `WCCO 04\October 04\102304\WCCO 102304 1000PM  Ten  10.txt` |

### 2008

| Station folder | Files | Line 1 code | Count | Class | Example file |
|---|---|---|---|---|---|
| ABC 08 | 3410 | `ABC` | 2185 | exact | `ABC 08\August 08\080108\ABC 080108 0135AM CT World News Now.txt` |
|  |  | `ABC-ENT` | 1225 | variant (word match) | `ABC 08\August 08\080108\ABC 080108 0100PM CT Daytime Programming.txt` |
| CBS 08 | 3524 | `CBS` | 2038 | exact | `CBS 08\August 08\080108\CBS 080108 0130AM CT Up to the Minute.txt` |
|  |  | `CBS-ENT` | 1486 | variant (word match) | `CBS 08\August 08\080108\CBS 080108 0100PM CT Daytime Programming.txt` |
| CNN 08 | 8135 | `CNN` | 8135 | exact | `CNN 08\August 08\080108\CNN 080108 0100PM CT CNN Newsroom.txt` |
| FOX 08 | 1131 | `FOX-ENT` | 1125 | variant (word match) | `FOX 08\August 08\080108\FOX 080108 0700PM CT FOX PRIMETIME 0700 PM.txt` |
|  |  | `FOX` | 6 | exact | `FOX 08\July 08\070508\FOX 070508 1000PM ET WGMENewsAt10.txt` |
| FOXNEWS 08 | 2953 | `FNC` | 2953 | alias | `FOXNEWS 08\August 08\080108\FOXNEWS 080108 0100PM CT DaySide.txt` |
| KARE 08 | 1171 | `KARE` | 1142 | exact | `KARE 08\August 08\080108\KARE 080108 0400PM CT KARE 11 at 4.txt` |
|  |  | `KSTP` | 11 | **DIFFERENT station** | `KARE 08\September 08\090908\KARE 090908 0300PM CT Twin Cities Live.txt` |
|  |  | `WCCO` | 8 | **DIFFERENT station** | `KARE 08\September 08\090908\KARE 090908 0500AM CT 4 News at 5am.txt` |
|  |  | `KMSP` | 8 | **DIFFERENT station** | `KARE 08\September 08\090908\KARE 090908 0500AM CT Fox 9 Morning 5am.txt` |
|  |  | `WHBF` | 2 | **DIFFERENT station** | `KARE 08\September 08\090808\KARE 090808 0500PM CT Early Eve News.txt` |
| KFXA 08 | 341 | `KFXA` | 341 | exact | `KFXA 08\August 08\080108\KFXA 080108 0700AM CT Good Day Iowa.txt` |
| KMSP 08 | 1108 | `KMSP` | 1080 | exact | `KMSP 08\August 08\080108\KMSP 080108 0500AM CT Fox 9 Morning 5am.txt` |
|  |  | `KSTP` | 11 | **DIFFERENT station** | `KMSP 08\September 08\091108\KMSP 091108 0300PM CT Twin Cities Live.txt` |
|  |  | `KARE` | 9 | **DIFFERENT station** | `KMSP 08\September 08\091108\KMSP 091108 0400PM CT KARE 11 at 4.txt` |
|  |  | `WCCO` | 8 | **DIFFERENT station** | `KMSP 08\September 08\091108\KMSP 091108 0500AM CT 4 News at 5am.txt` |
| KSTP 08 | 1536 | `KSTP` | 1536 | exact | `KSTP 08\August 08\080108\KSTP 080108 0300PM CT Twin Cities Live.txt` |
| Kgan 08 | 444 | `KGAN` | 444 | exact | `Kgan 08\August 08\080108\Kgan 080108 0600PM CT Evening News.txt` |
| MSNBC 08 | 6463 | `MSNBC` | 6463 | exact | `MSNBC 08\August 08\080108\MSNBC 080108 0100PM CT MSNBC Live.txt` |
| NBC 08 | 3350 | `NBC` | 1929 | exact | `NBC 08\August 08\080108\NBC 080108 0400AM CT Early Today.txt` |
|  |  | `NBC-ENT` | 1421 | variant (word match) | `NBC 08\August 08\080108\NBC 080108 0100PM CT Daytime Programming.txt` |
| PBS 08 | 1248 | `PBS` | 1248 | exact | `PBS 08\August 08\080108\PBS 080108 0530PM CT Newshour with Jim Lehrer.txt` |
| WCCO 08 | 1061 | `WCCO` | 1061 | exact | `WCCO 08\August 08\080108\WCCO 080108 0500AM CT 4 News at 5am.txt` |
| WISC 08 | 699 | `WISC` | 699 | exact | `WISC 08\August 08\081408\WISC 081408 0500PM CT News 3 at 5.txt` |
| WMSN 08 | 148 | `WMSN` | 133 | exact | `WMSN 08\August 08\081408\WMSN 081408 0900PM CT Fox 47 News at 9.txt` |
|  |  | `WKOW` | 15 | **DIFFERENT station** | `WMSN 08\July 08\070708\WMSN 070708 0500AM CT Wake Up Wisconsin 1.txt` |

### 2012

| Station folder | Files | Line 1 code | Count | Class | Example file |
|---|---|---|---|---|---|
| ABC 12 | 2244 | `ABC` | 1479 | exact | `ABC 12\August 12\080112\ABC 080112 0100PM CT Good Afternoon America.txt` |
|  |  | `ABC-ENT` | 765 | variant (word match) | `ABC 12\August 12\080112\ABC 080112 0200PM CT Daytime Programming.txt` |
| CBS 12 | 2796 | `CBS-ENT` | 1418 | variant (word match) | `CBS 12\August 12\080112\CBS 080112 0200PM CT Daytime Programming.txt` |
|  |  | `CBS` | 1378 | exact | `CBS 12\August 12\080112\CBS 080112 0100PM CT The Talk.txt` |
| CNN 12 | 5132 | `CNN` | 5132 | exact | `CNN 12\August 12\080112\CNN 080112 0100PM CT CNN Newsroom.txt` |
| FOX 12 | 562 | `FOX-ENT` | 562 | variant (word match) | `FOX 12\August 12\080112\FOX 080112 0700PM CT Primetime Programming.txt` |
| FOXNEWS 12 | 5329 | `FNC` | 5329 | alias | `FOXNEWS 12\August 12\080112\FOXNEWS 080112 0100PM CT America Live.txt` |
| KARE 12 | 1254 | `KARE` | 1212 | exact | `KARE 12\August 12\080112\KARE 080112 0400PM CT KARE AT 4.txt` |
|  |  | `KSTP` | 13 | **DIFFERENT station** | `KARE 12\August 12\081612\KARE 081612 0300PM CT Twin Cities Live.txt` |
|  |  | `KMSP` | 10 | **DIFFERENT station** | `KARE 12\August 12\081612\KARE 081612 0430AM CT Fox 9 Morning 430am.txt` |
|  |  | `WCCO` | 9 | **DIFFERENT station** | `KARE 12\August 12\081612\KARE 081612 0430AM CT 4 News at 430am.txt` |
|  |  | `WHBF` | 7 | **DIFFERENT station** | `KARE 12\August 12\081512\KARE 081512 0500AM CT CBS 4 This Morning.txt` |
|  |  | `KSTC` | 3 | **DIFFERENT station** | `KARE 12\August 12\081612\KARE 081612 0700AM CT 45 News Morning at 7.txt` |
| KMSP 12 | 1423 | `KMSP` | 1406 | exact | `KMSP 12\August 12\080112\KMSP 080112 0430AM CT Fox 9 Morning 430am.txt` |
|  |  | `KSTP` | 7 | **DIFFERENT station** | `KMSP 12\November 12\110412\KMSP 110412 0500PM CT 5 News at 5.txt` |
|  |  | `WCCO` | 6 | **DIFFERENT station** | `KMSP 12\November 12\110412\KMSP 110412 0500PM CT 4 News at 5.txt` |
|  |  | `KARE` | 3 | **DIFFERENT station** | `KMSP 12\November 12\110412\KMSP 110412 0500PM CT KARE AT 5.txt` |
|  |  | `KSTC` | 1 | **DIFFERENT station** | `KMSP 12\November 12\110412\KMSP 110412 0900PM CT 45 News at 9PM.txt` |
| KSTP 12 | 1680 | `KSTP` | 1680 | exact | `KSTP 12\August 12\080112\KSTP 080112 0300PM CT Twin Cities Live.txt` |
| MSNBC 12 | 7248 | `MSNBC` | 7248 | exact | `MSNBC 12\August 12\080112\MSNBC 080112 0100AM CT General Programming.txt` |
| NBC 12 | 1740 | `NBC-ENT` | 870 | variant (word match) | `NBC 12\August 12\080112\NBC 080112 0100PM CT Daytime Programming.txt` |
|  |  | `NBC` | 870 | exact | `NBC 12\August 12\080112\NBC 080112 0400AM CT Early Today.txt` |
| PBS 12 | 1168 | `PBS-CH` | 559 | variant (word match) | `PBS 12\August 12\080112\PBS 080112 0700PM MT PBS Primetime.txt` |
|  |  | `PBS-DA` | 306 | variant (word match) | `PBS 12\August 12\080112\PBS 080112 0530PM CT Newshour with Jim Lehrer.txt` |
|  |  | `PBS-RA` | 105 | variant (word match) | `PBS 12\August 12\080112\PBS 080112 0430PM CT Nightly Business Report.txt` |
|  |  | `PBS-OM` | 100 | variant (word match) | `PBS 12\August 12\080112\PBS 080112 0330AM CT Tavis Smiley.txt` |
|  |  | `PBS-MC` | 54 | variant (word match) | `PBS 12\November 12\110112\PBS 110112 0530PM CT Newshour.txt` |
|  |  | `PBS-DM` | 44 | variant (word match) | `PBS 12\August 12\080312\PBS 080312 0800PM CT Market to Market.txt` |
| WCCO 12 | 1221 | `WCCO` | 1221 | exact | `WCCO 12\August 12\080112\WCCO 080112 0430AM CT 4 News at 430am.txt` |

### 2016

| Station folder | Files | Line 1 code | Count | Class | Example file |
|---|---|---|---|---|---|
| ABC 16 | 5488 | `ABC-ENT` | 2810 | variant (word match) | `ABC 16\August 16\080116\ABC 080116 0100AM CT General Programming.txt` |
|  |  | `ABC` | 2288 | exact | `ABC 16\August 16\080116\ABC 080116 0130AM CT General Programming.txt` |
|  |  | `NDSABC` | 390 | **variant (substring only)** | `ABC 16\August 16\082716\ABC 082716 0800AM ET Good Morning America Weekend Sat.txt` |
| ABC News 16 | 14 | `ABC-ENT` | 14 | **DIFFERENT station** | `ABC News 16\July 16\072216\ABC News 072216 0100AM CT General Programming.txt` |
| CBS 16 | 5157 | `CBS-ENT` | 3428 | variant (word match) | `CBS 16\August 16\080116\CBS 080116 0100PM CT General Programming.txt` |
|  |  | `CBS` | 1352 | exact | `CBS 16\August 16\080116\CBS 080116 0530PM CT CBS Evening News.txt` |
|  |  | `NDSCBS` | 377 | **variant (substring only)** | `CBS 16\August 16\082716\CBS 082716 0700AM ET CBS This Morning Hour 1.txt` |
| CBS News 16 | 360 | `CBSN` | 302 | alias | `CBS News 16\November 16\110816\CBS News 110816 0300PM CT 3 PM DAILY.txt` |
|  |  | `CBS-ENT` | 58 | **DIFFERENT station** | `CBS News 16\August 16\081716\CBS News 081716 0100PM CT General Programming.txt` |
| CNN 16 | 9790 | `CNN` | 9790 | exact | `CNN 16\August 16\080116\CNN 080116 0100AM CT CNN Programming.txt` |
| FOX 16 | 1309 | `FOX-ENT` | 945 | variant (word match) | `FOX 16\August 16\080116\FOX 080116 0700PM CT Primetime Programming.txt` |
|  |  | `MSNBC` | 47 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100AM CT Hardball with Chris Matthews.txt` |
|  |  | `CNBC` | 44 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM CT Street Signs.txt` |
|  |  | `CNN` | 43 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM CT CNN Newsroom With Brooke Baldwin.txt` |
|  |  | `HLN` | 42 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100AM CT Nancy Grace.txt` |
|  |  | `FNC` | 21 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM CT The Real Story.txt` |
|  |  | `CNNI` | 20 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100AM ET CNN International 1AMET.txt` |
|  |  | `BBCA-ENT` | 18 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM CT BBCA 1PM.txt` |
|  |  | `FBN` | 18 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM CT Cavuto Coast to Coast.txt` |
|  |  | `CSPAN` | 16 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM ET CSPAN 1pm.txt` |
|  |  | `CNNE` | 15 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0200PM CT Showbiz.txt` |
|  |  | `CSPAN2` | 15 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0200PM ET General Programming 2pm.txt` |
|  |  | `ABC-ENT` | 13 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100AM CT General Programming.txt` |
|  |  | `CBS-ENT` | 10 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM CT General Programming.txt` |
|  |  | `NBC` | 8 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0105AM CT General Programming.txt` |
|  |  | `FOX` | 6 | exact | `FOX 16\July 16\070508\FOX 070508 1000PM ET WGMENewsAt10.txt` |
|  |  | `ABC` | 5 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0130AM CT General Programming.txt` |
|  |  | `NDSABC` | 5 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0230AM ET ABC World News Now.txt` |
|  |  | `NDSNBC` | 5 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0400AM ET Early Today.txt` |
|  |  | `NDSCBS` | 4 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0307AM ET CBS Overnight News.txt` |
|  |  | `CSPAN3` | 3 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0100PM ET General Programming 1pm.txt` |
|  |  | `CBS` | 3 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0530PM CT CBS Evening News.txt` |
|  |  | `NBC-ENT` | 2 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 1034PM CT General Programming.txt` |
|  |  | `BLOOMBERG` | 1 | **DIFFERENT station** | `FOX 16\September 16\090716\FOX 090716 0230AM ET On the Move.txt` |
| FOXNEWS 16 | 6070 | `FNC` | 6070 | alias | `FOXNEWS 16\August 16\080116\FOXNEWS 080116 0100AM CT Fox News Sunday with Chris Wallace.txt` |
| KARE 16 | 1582 | `KARE` | 1582 | exact | `KARE 16\August 16\080116\KARE 080116 0400PM CT KARE 4PM.txt` |
| KFXA 16 | 272 | `KFXA` | 272 | exact | `KFXA 16\August 16\080116\KFXA 080116 0700AM CT FOX 28 Morning Live.txt` |
| KMSP 16 | 2077 | `KMSP` | 2077 | exact | `KMSP 16\August 16\080116\KMSP 080116 0430AM CT KMSP 430AM.txt` |
| KSTP 16 | 2152 | `KSTP` | 2152 | exact | `KSTP 16\August 16\080116\KSTP 080116 0300PM CT KSTPTWIN CITIES LIVE.txt` |
| Kgan 16 | 699 | `KGAN` | 699 | exact | `Kgan 16\August 16\080116\Kgan 080116 0500AM CT CBS 2 This Morning Early Edition.txt` |
| MSNBC 16 | 9637 | `MSNBC` | 9637 | exact | `MSNBC 16\August 16\080116\MSNBC 080116 0100AM CT Meet the Press.txt` |
| NBC 16 | 5465 | `NBC` | 3006 | exact | `NBC 16\August 16\080116\NBC 080116 0105AM CT General Programming.txt` |
|  |  | `NBC-ENT` | 2044 | variant (word match) | `NBC 16\August 16\080116\NBC 080116 0700PM CT Primetime Programming.txt` |
|  |  | `NDSNBC` | 415 | **variant (substring only)** | `NBC 16\August 16\082716\NBC 082716 0700AM ET Today Weekend.txt` |
| NBC News Now 16 | 30 | `NBC-ENT` | 30 | **DIFFERENT station** | `NBC News Now 16\August 16\080416\NBC News Now 080416 0700PM CT Primetime Programming.txt` |
| PBS 16 | 1486 | `PBSOM2` | 797 | **variant (substring only)** | `PBS 16\August 16\080116\PBS 080116 0100AM CT PBSOM2 1AM Daily.txt` |
|  |  | `PBS` | 480 | exact | `PBS 16\August 16\080116\PBS 080116 0630PM CT Nightly Business Report.txt` |
|  |  | `PBS-WQPT` | 200 | variant (word match) | `PBS 16\August 16\080116\PBS 080116 0100PM CT Charlie Rose.txt` |
|  |  | `PBS-DM` | 9 | variant (word match) | `PBS 16\January 16\010116\PBS 010116 0800PM CT Market to Market.txt` |
| WCCO 16 | 1773 | `WCCO` | 1773 | exact | `WCCO 16\August 16\080116\WCCO 080116 0430AM CT WCCO 430AM.txt` |
| WISC 16 | 1440 | `WISC` | 1440 | exact | `WISC 16\August 16\080116\WISC 080116 0400PM CT News 3.txt` |
| WMSN 16 | 614 | `WERN-FM` | 170 | **DIFFERENT station** | `WMSN 16\August 16\081616\WMSN 081616 0300PM CT Radio Programming.txt` |
|  |  | `WMSN` | 144 | exact | `WMSN 16\August 16\080116\WMSN 080116 0900PM CT FOX 47 News at 9.txt` |
|  |  | `WKOW` | 93 | **DIFFERENT station** | `WMSN 16\August 16\081616\WMSN 081616 0430AM CT Wake Up Wisconsin 430 Edition.txt` |
|  |  | `WMTV` | 79 | **DIFFERENT station** | `WMSN 16\August 16\081616\WMSN 081616 0400PM CT 15 News at 4.txt` |
|  |  | `WISC` | 67 | **DIFFERENT station** | `WMSN 16\August 16\081616\WMSN 081616 0400PM CT News 3.txt` |
|  |  | `WBUW` | 41 | **DIFFERENT station** | `WMSN 16\August 16\081616\WMSN 081616 0400PM CT Wisconsin Family.txt` |
|  |  | `WWQM-FM` | 20 | **DIFFERENT station** | `WMSN 16\August 16\081616\WMSN 081616 0100PM CT 12pm.txt` |

### 2020

| Station folder | Files | Line 1 code | Count | Class | Example file |
|---|---|---|---|---|---|
| ABC 20 | 12711 | `ABCLAX` | 4353 | **variant (substring only)** | `ABC 20\April 20\040120\ABC 040120 0200AM PT ABC World News Now West Coast.txt` |
|  |  | `ABC` | 2987 | exact | `ABC 20\April 20\040120\ABC 040120 0100PM CT GMA3 Strahan Sara  Keke Central.txt` |
|  |  | `ABC-ENT` | 2464 | variant (word match) | `ABC 20\April 20\040120\ABC 040120 0700PM CT Primetime Programming.txt` |
|  |  | `NDSABC` | 2417 | **variant (substring only)** | `ABC 20\April 20\040120\ABC 040120 0100PM ET Pandemic What You Need To Know East.txt` |
|  |  | `NDSABC-ENT` | 490 | **variant (substring only)** | `ABC 20\April 20\040120\ABC 040120 1100AM ET The View East.txt` |
| ABC News 20 | 11854 | `ABCN` | 11822 | alias | `ABC News 20\April 20\040120\ABC News 040120 0130AM CT ABC News Live 0130 AM.txt` |
|  |  | `ABCLAX` | 16 | **DIFFERENT station** | `ABC News 20\September 20\090820\ABC News 090820 0200AM PT.txt` |
|  |  | `ABC-ENT` | 14 | **DIFFERENT station** | `ABC News 20\December 20\122720\ABC News 122720 0700PM CT.txt` |
|  |  | `NDSABC-ENT` | 2 | **DIFFERENT station** | `ABC News 20\September 20\090820\ABC News 090820 1100AM ET.txt` |
| CBS 20 | 11661 | `CBS-ENT` | 3239 | variant (word match) | `CBS 20\April 20\040120\CBS 040120 0100PM CT The Talk Central.txt` |
|  |  | `CBS` | 2713 | exact | `CBS 20\April 20\040120\CBS 040120 0128AM CT CBS Overnight News.txt` |
|  |  | `CBSLAX` | 2045 | **variant (substring only)** | `CBS 20\April 20\040120\CBS 040120 0400AM PT CBS Morning News West Coast.txt` |
|  |  | `NDSCBS` | 1250 | **variant (substring only)** | `CBS 20\April 20\040120\CBS 040120 0400AM ET CBS MORNING NEWS East.txt` |
|  |  | `CBSLAX-ENT` | 1231 | **variant (substring only)** | `CBS 20\April 20\040120\CBS 040120 0100PM PT The Talk West Coast.txt` |
|  |  | `NDSCBS-ENT` | 1183 | **variant (substring only)** | `CBS 20\April 20\040120\CBS 040120 0200PM ET The Talk.txt` |
| CBS News 20 | 6514 | `CBSN` | 6514 | alias | `CBS News 20\April 20\040120\CBS News 040120 0100AM CT CBSN 1 AM Daily.txt` |
| CNN 20 | 9804 | `CNN` | 9577 | exact | `CNN 20\April 20\040120\CNN 040120 0100AM CT General Programming.txt` |
|  |  | `CNBCWORLD` | 226 | **DIFFERENT station** | `CNN 20\April 20\040722\CNN 040722 0100AM CT.txt` |
|  |  | `NDSCNN` | 1 | **variant (substring only)** | `CNN 20\May 20\051820\CNN 051820 0700PM ET.txt` |
| FOX 20 | 3522 | `FOX-ENT` | 3478 | variant (word match) | `FOX 20\April 20\040120\FOX 040120 0600PM CT Primetime Programming.txt` |
|  |  | `NDSFOX` | 27 | **variant (substring only)** | `FOX 20\April 20\040322\FOX 040322 1000AM ET.txt` |
|  |  | `FBN` | 17 | **DIFFERENT station** | `FOX 20\November 20\112620\FOX 112620 0100PM CT.txt` |
| FOXNEWS 20 | 5754 | `FNC` | 5754 | alias | `FOXNEWS 20\April 20\040120\FOXNEWS 040120 0100PM CT The Daily Briefing with Dana Parino.txt` |
| KARE 20 | 2589 | `KARE` | 2581 | exact | `KARE 20\April 20\040120\KARE 040120 0400PM CT KARE 11 News at 4.txt` |
|  |  | `WHBF` | 8 | **DIFFERENT station** | `KARE 20\September 20\090120\KARE 090120 0400PM CT.txt` |
| KMSP 20 | 4253 | `KMSP` | 4253 | exact | `KMSP 20\April 20\040120\KMSP 040120 0430AM CT Fox 9 Morning.txt` |
| KSTP 20 | 2618 | `KSTP` | 2617 | exact | `KSTP 20\April 20\040120\KSTP 040120 0300PM CT Twin Cities Live.txt` |
|  |  | `KSTC` | 1 | **DIFFERENT station** | `KSTP 20\August 20\080920\KSTP 080920 0858PM CT.txt` |
| MSNBC 20 | 11296 | `MSNBC` | 11296 | exact | `MSNBC 20\April 20\040120\MSNBC 040120 0100PM CT MSNBC Live with Katy Tur.txt` |
| NBC 20 | 11314 | `NBCLAX` | 3236 | **variant (substring only)** | `NBC 20\April 20\040120\NBC 040120 0330AM PT Early Today West Coast.txt` |
|  |  | `NBC` | 2828 | exact | `NBC 20\April 20\040120\NBC 040120 0300AM CT Early Today.txt` |
|  |  | `NBC-ENT` | 2728 | variant (word match) | `NBC 20\April 20\040120\NBC 040120 0700PM CT Primetime Programming.txt` |
|  |  | `NDSNBC` | 1645 | **variant (substring only)** | `NBC 20\April 20\040120\NBC 040120 0330AM ET EARLY TODAY East.txt` |
|  |  | `NDSNBC-ENT` | 781 | **variant (substring only)** | `NBC 20\April 20\040120\NBC 040120 0137AM ET A Little Late With Lilly Singh Tues East.txt` |
|  |  | `NBA-ENT` | 96 | **DIFFERENT station** | `NBC 20\October 20\102620\NBC 102620 0100AM CT.txt` |
| NBC News Now 20 | 7386 | `NBCNN` | 7386 | alias | `NBC News Now 20\April 20\040120\NBC News Now 040120 0200PM CT NBC News Now 0200 PM.txt` |
| PBS 20 | 2550 | `PBSLAX` | 1046 | **variant (substring only)** | `PBS 20\April 20\040120\PBS 040120 0300PM PT The PBS NewsHour West Coast.txt` |
|  |  | `PBS` | 1039 | exact | `PBS 20\April 20\040120\PBS 040120 0600AM CT Newsroom Tokyo.txt` |
|  |  | `PBS-WQPT` | 465 | variant (word match) | `PBS 20\April 20\040120\PBS 040120 0100PM CT Chicago Tonight.txt` |
| WCCO 20 | 2486 | `WCCO` | 2336 | exact | `WCCO 20\April 20\040120\WCCO 040120 0430AM CT WCCO 4 NEWS THIS MORNING.txt` |
|  |  | `CBSNMIN` | 95 | **DIFFERENT station** | `WCCO 20\May 20\052020\WCCO 052020 0100AM CT.txt` |
|  |  | `WCCO-AM` | 23 | variant (word match) | `WCCO 20\May 20\052020\WCCO 052020 0600AM ET.txt` |
|  |  | `KNOW-FM` | 16 | **DIFFERENT station** | `WCCO 20\May 20\052020\WCCO 052020 1000AM ET.txt` |
|  |  | `KSTP-AM` | 11 | **DIFFERENT station** | `WCCO 20\May 20\052020\WCCO 052020 0615AM CT.txt` |
|  |  | `WFTC` | 2 | **DIFFERENT station** | `WCCO 20\May 20\052020\WCCO 052020 0658PM CT.txt` |
|  |  | `KSTC` | 2 | **DIFFERENT station** | `WCCO 20\May 20\052020\WCCO 052020 0858PM CT.txt` |
|  |  | `KTMY-FM` | 1 | **DIFFERENT station** | `WCCO 20\September 20\092820\WCCO 092820 0845AM CT.txt` |

### Notable patterns in Section 1

- **TPT 04 never says TPT.** All 156 files are `KARE`, `KSTP`, `WCCO`, `KMSP` or `WFTC`.
- **Local Twin Cities folders mix each other's files** in 2004, 2008 and 2012 (`KARE`, `KMSP`, `KSTP`, `WCCO`, `WFTC`, `KSTC`, `WHBF` show up in each other's folders).
- **Cable folders contain sister/other networks**: `CNN 04` has `CNBC`, `MSNBC 04` has `HLN`, `NBC 04` has `MSNBC`, `CBS 04` has `BLOOMBERG`, `CNN 20` has `CNBCWORLD`.
- **`FOX 16` is a grab bag**: only 951 of 1,309 files are FOX; the rest are 20+ other feeds (`MSNBC`, `CNBC`, `CNN`, `HLN`, `CSPAN`, `BBCA-ENT`, ...).
- **`WMSN 16`**: only 144 of 614 files are `WMSN`; the rest are radio/other Madison stations (`WERN-FM`, `WKOW`, `WMTV`, `WISC`, `WBUW`, `WWQM-FM`).
- **`WCCO 20`** has radio and other feeds: `WCCO-AM`, `KNOW-FM`, `KSTP-AM`, `KTMY-FM`, plus `CBSNMIN` (CBS News Minnesota, which is WCCO's streaming channel, so arguably an alias).
- **2016 `ABC News` / `NBC News Now` folders** (14 and 30 files) are all `ABC-ENT` / `NBC-ENT`, and the 2016 `CBS News` folder has 58 `CBS-ENT` files.
- **`NBC 20` has 96 `NBA-ENT` files.** Checked: these are **NBA TV** (line 2 is `NBA TV 01:00 AM` etc.), not a typo for `NBC-ENT`.
- **2020 national networks have regional/syndicated feeds**: `ABCLAX`, `CBSLAX`, `NBCLAX`, `PBSLAX` (Los Angeles), and `NDS...` prefixes (`NDSABC`, `NDSCBS`, `NDSNBC`, `NDSFOX`, `NDSCNN`).
- **PBS codes vary by year**: `PBS-CH`, `PBS-DA`, `PBS-RA`, `PBS-OM`, `PBS-MC`, `PBS-DM` (2012), `PBSOM2`, `PBS-WQPT` (2016/2020).
- **`Kgan` folders** are lowercase but the code is `KGAN`; a case-insensitive match handles this.

## Section 2: Line 2 program names that mention a station

Line 2 is always `MON D YYYY  PROGRAM NAME` (no exceptions found). The program name often contains a station or network name, so checking line 2 can say "yes" because of the show title rather than a station header. Below is **every unique program name** (per station folder) whose text contains a known station/feed name or code.

- **own**: mentions the folder's own station name or alias (would inflate "yes" counts if line 2 is checked).
- **same network**: mentions the station's parent network/affiliation, not its own name (e.g. `FOX 9 NEWS AT 6` inside `KMSP`, which is the Fox affiliate; `FOX NEWS LIVE` inside `FOXNEWS`). Affiliations used: `FOXNEWS` -> FOX; `ABC News` -> ABC; `CBS News` -> CBS; `NBC News Now` -> NBC; `MSNBC` -> NBC; `KMSP` -> FOX; `KSTP` -> ABC; `KARE` -> NBC; `WCCO` -> CBS; `KFXA` -> FOX; `Kgan` -> CBS; `WISC` -> CBS; `WMSN` -> FOX; `TPT` -> PBS.
- **OTHER**: mentions only an unrelated station/network.

### 2004

**ABC 04** (4 unique)

- `ABC NEWS` (26 files): own, mentions `ABC NEWS`
- `ABC WNT` (2 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIG` (123 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT` (23 files): own, mentions `ABC`

**CBS 04** (6 unique)

- `BLOOMBERG INTERNATIONAL` (11 files): **OTHER**, mentions `BLOOMBERG`
- `BLOOMBERG MORNING MARKETS` (12 files): **OTHER**, mentions `BLOOMBERG`
- `BLOOMBERG ON THE MARKETS` (36 files): **OTHER**, mentions `BLOOMBERG`
- `CBS EVENING NEWS` (231 files): own, mentions `CBS`
- `CBS MORNING NEWS` (1 files): own, mentions `CBS`
- `CBS NEWS` (96 files): own, mentions `CBS NEWS`

**CNN 04** (11 unique)

- `CNN DAYBREAK` (196 files): own, mentions `CNN`
- `CNN PRESENTS` (125 files): own, mentions `CNN`
- `CNN SATURDAY` (63 files): own, mentions `CNN`
- `CNN SATURDAY MORNING` (84 files): own, mentions `CNN`
- `CNN SATURDAY NIGHT` (41 files): own, mentions `CNN`
- `CNN SUNDAY` (42 files): own, mentions `CNN`
- `CNN SUNDAY MORNING` (100 files): own, mentions `CNN`
- `CNN SUNDAY NIGHT` (42 files): own, mentions `CNN`
- `CNN TODAY` (198 files): own, mentions `CNN`
- `NEWS FROM CNN` (100 files): own, mentions `CNN`
- `THE NEWS ON CNBC` (20 files): **OTHER**, mentions `CNBC`

**FOX 04** (2 unique)

- `FOX NEWS SUNDAY` (19 files): own, mentions `FOX`
- `FOX SPECIAL` (3 files): own, mentions `FOX`

**FOXNEWS 04** (13 unique)

- `FORBES ON FOX` (125 files): same network, mentions `FOX`
- `FOX & FRIENDS` (214 files): same network, mentions `FOX`
- `FOX & FRIENDS WEEKEND` (87 files): same network, mentions `FOX`
- `FOX & FRIENDS WEEKENDS` (21 files): same network, mentions `FOX`
- `FOX MAGAZINE` (43 files): same network, mentions `FOX`
- `FOX NEWS LIVE` (631 files): same network, mentions `FOX`
- `FOX NEWS LIVE WEEKEND` (213 files): same network, mentions `FOX`
- `FOX NEWS SUNDAY WITH TONY SNOW` (21 files): same network, mentions `FOX`
- `FOX NEWS WATCH` (84 files): same network, mentions `FOX`
- `FOX REPORT SATURDAY` (22 files): same network, mentions `FOX`
- `FOX REPORT SUNDAY` (21 files): same network, mentions `FOX`
- `FOX REPORT WITH SHEPARD SMITH` (105 files): same network, mentions `FOX`
- `THE FOX REPORT` (98 files): same network, mentions `FOX`

**KARE 04** (4 unique)

- `KARE 11 NEWS` (273 files): own, mentions `KARE`
- `KARE 11 SATURDAY` (74 files): own, mentions `KARE`
- `KARE 11 TODAY` (102 files): own, mentions `KARE`
- `KARE SUNRISE` (214 files): own, mentions `KARE`

**KMSP 04** (6 unique)

- `FOX NINE` (1 files): same network, mentions `FOX`
- `FOX NINE NEWS` (153 files): same network, mentions `FOX`
- `KARE 11 NEWS` (8 files): **OTHER**, mentions `KARE`
- `KARE 11 SATURDAY` (4 files): **OTHER**, mentions `KARE`
- `KARE 11 TODAY` (3 files): **OTHER**, mentions `KARE`
- `KARE SUNRISE` (6 files): **OTHER**, mentions `KARE`

**KSTP 04** (5 unique)

- `FOX NINE NEWS` (6 files): **OTHER**, mentions `FOX`
- `KARE 11 NEWS` (12 files): **OTHER**, mentions `KARE`
- `KARE 11 SATURDAY` (8 files): **OTHER**, mentions `KARE`
- `KARE 11 TODAY` (3 files): **OTHER**, mentions `KARE`
- `KARE SUNRISE` (8 files): **OTHER**, mentions `KARE`

**MSNBC 04** (4 unique)

- `MSNBC ADVENTURER` (6 files): own, mentions `MSNBC`
- `MSNBC INVESTIGATES` (165 files): own, mentions `MSNBC`
- `MSNBC LIVE` (922 files): own, mentions `MSNBC`
- `MSNBC PROGRAMMING` (21 files): own, mentions `MSNBC`

**NBC 04** (6 unique)

- `DATELINE NBC` (59 files): own, mentions `NBC`
- `MSNBC INVESTIGATES` (13 files): **OTHER**, mentions `MSNBC`
- `MSNBC LIVE` (30 files): **OTHER**, mentions `MSNBC`
- `NBC NEWS` (20 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS` (22 files): own, mentions `NBC`
- `NBC SPECIAL` (1 files): own, mentions `NBC`

**TPT 04** (5 unique)

- `FOX NINE NEWS` (7 files): **OTHER**, mentions `FOX`
- `KARE 11 NEWS` (12 files): **OTHER**, mentions `KARE`
- `KARE 11 SATURDAY` (12 files): **OTHER**, mentions `KARE`
- `KARE 11 TODAY` (4 files): **OTHER**, mentions `KARE`
- `KARE SUNRISE` (8 files): **OTHER**, mentions `KARE`

**WCCO 04** (5 unique)

- `FOX NINE NEWS` (2 files): **OTHER**, mentions `FOX`
- `KARE 11 NEWS` (6 files): **OTHER**, mentions `KARE`
- `KARE 11 SATURDAY` (4 files): **OTHER**, mentions `KARE`
- `KARE 11 TODAY` (2 files): **OTHER**, mentions `KARE`
- `KARE SUNRISE` (4 files): **OTHER**, mentions `KARE`

### 2008

**ABC 08** (8 unique)

- `ABC MORNING` (1 files): own, mentions `ABC`
- `ABC NIGHTLINE` (1 files): own, mentions `ABC`
- `ABC WORLD NEWS` (22 files): own, mentions `ABC`
- `ABC WORLD NEWS NOW` (34 files): own, mentions `ABC`
- `ABC WORLD NEWS NOW.` (2 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT` (124 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT WEST COAST` (1 files): own, mentions `ABC`
- `ABC WORLD NEWS WEST COAST` (14 files): own, mentions `ABC`

**CBS 08** (10 unique)

- `ABC WORLD NEWS TONIGHT` (1 files): **OTHER**, mentions `ABC`
- `CBS 2 NEWS AT 5` (1 files): own, mentions `CBS`
- `CBS 2 NEWS AT 6` (1 files): own, mentions `CBS`
- `CBS 2 NEWS AT NOON` (1 files): own, mentions `CBS`
- `CBS 2 NEWS SUNDAY MORNING` (2 files): own, mentions `CBS`
- `CBS EARLY SHOW` (24 files): own, mentions `CBS`
- `CBS EVENING NEWS` (228 files): own, mentions `CBS`
- `CBS EVENING NEWS WEST COAST` (152 files): own, mentions `CBS`
- `CBS MORNING NEWS` (13 files): own, mentions `CBS`
- `CBS NEWS` (174 files): own, mentions `CBS NEWS`

**CNN 08** (15 unique)

- `CNN AMERICAN MORNING.` (1 files): own, mentions `CNN`
- `CNN ELECTION CENTER` (200 files): own, mentions `CNN`
- `CNN NEWSROOM` (1099 files): own, mentions `CNN`
- `CNN PRESENTS` (44 files): own, mentions `CNN`
- `CNN SATURDAY` (44 files): own, mentions `CNN`
- `CNN SATURDAY MORNING` (110 files): own, mentions `CNN`
- `CNN SATURDAY NIGHT` (22 files): own, mentions `CNN`
- `CNN SUNDAY` (66 files): own, mentions `CNN`
- `CNN SUNDAY AFTERNOON` (44 files): own, mentions `CNN`
- `CNN SUNDAY EARLY MORNING` (22 files): own, mentions `CNN`
- `CNN SUNDAY EVENING` (22 files): own, mentions `CNN`
- `CNN SUNDAY MORNING` (66 files): own, mentions `CNN`
- `CNN SUNDAY NIGHT` (66 files): own, mentions `CNN`
- `CNN TODAY` (435 files): own, mentions `CNN`
- `NEWS FROM CNN` (216 files): own, mentions `CNN`

**FOX 08** (4 unique)

- `FOX PRIMETIME 07:00 PM` (151 files): own, mentions `FOX`
- `FOX PRIMETIME 07:30 PM` (150 files): own, mentions `FOX`
- `FOX PRIMETIME 08:00 PM` (150 files): own, mentions `FOX`
- `FOX PRIMETIME 08:30 PM` (149 files): own, mentions `FOX`

**FOXNEWS 08** (9 unique)

- `FORBES ON FOX` (22 files): same network, mentions `FOX`
- `FOX & FRIENDS` (456 files): same network, mentions `FOX`
- `FOX NEWS LIVE` (611 files): same network, mentions `FOX`
- `FOX NEWS LIVE WEEKEND` (44 files): same network, mentions `FOX`
- `FOX NEWS LIVE.` (1 files): same network, mentions `FOX`
- `FOX NEWS PRORGRAMMING` (22 files): same network, mentions `FOX`
- `FOX NEWS WATCHC` (22 files): same network, mentions `FOX`
- `FOX REPORT` (157 files): same network, mentions `FOX`
- `FOX REPORT WEEKEND` (44 files): same network, mentions `FOX`

**KARE 08** (13 unique)

- `FOX 9 MORNING 5AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING 6AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING 7AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING 8AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 10` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 5` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 530` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 9PM` (1 files): **OTHER**, mentions `FOX`
- `KARE 11 AT 4` (107 files): own, mentions `KARE`
- `KARE AT 5` (149 files): own, mentions `KARE`
- `KARE AT 6` (149 files): own, mentions `KARE`
- `KARE NEWS AT 10` (150 files): own, mentions `KARE`
- `KARE TODAY WE` (22 files): own, mentions `KARE`

**KFXA 08** (1 unique)

- `FOX NEWS AT 9` (147 files): same network, mentions `FOX`

**KMSP 08** (16 unique)

- `FOX 9 MORNING 5AM` (101 files): same network, mentions `FOX`
- `FOX 9 MORNING 6AM` (109 files): same network, mentions `FOX`
- `FOX 9 MORNING 7AM` (109 files): same network, mentions `FOX`
- `FOX 9 MORNING 8AM` (109 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 10` (130 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 5` (150 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 530` (84 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 9PM` (152 files): same network, mentions `FOX`
- `FOX 9 WE 7AM` (44 files): same network, mentions `FOX`
- `FOX 9 WE 8AM` (22 files): same network, mentions `FOX`
- `FOX 9 WE 9AM` (22 files): same network, mentions `FOX`
- `FOX 9 YOU DECIDE` (43 files): same network, mentions `FOX`
- `KARE 11 AT 4` (1 files): **OTHER**, mentions `KARE`
- `KARE AT 5` (1 files): **OTHER**, mentions `KARE`
- `KARE AT 6` (1 files): **OTHER**, mentions `KARE`
- `KARE NEWS AT 10` (1 files): **OTHER**, mentions `KARE`

**MSNBC 08** (1 unique)

- `MSNBC LIVE` (1708 files): own, mentions `MSNBC`

**NBC 08** (4 unique)

- `NBC NEWS` (22 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS` (291 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WEST COAST` (162 files): own, mentions `NBC`
- `NBC TODAY SHOW` (7 files): own, mentions `NBC`

**PBS 08** (2 unique)

- `PBS PRIMETIME` (362 files): own, mentions `PBS`
- `PBS WEEKEND PRIMETIME` (167 files): own, mentions `PBS`

**WMSN 08** (1 unique)

- `FOX 47 NEWS AT 9` (133 files): same network, mentions `FOX`

### 2012

**ABC 12** (4 unique)

- `ABC BROADCAST` (14 files): own, mentions `ABC`
- `ABC WORLD NEWS` (20 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT WEST COAST` (3 files): own, mentions `ABC`
- `COMMENTS: ABC BROADCAST` (1 files): own, mentions `ABC`

**CBS 12** (7 unique)

- `CBS BROADCAST` (13 files): own, mentions `CBS`
- `CBS EVENING NEWS` (144 files): own, mentions `CBS`
- `CBS EVENING NEWS WEST COAST` (148 files): own, mentions `CBS`
- `CBS NEWS` (9 files): own, mentions `CBS NEWS`
- `CBS THIS MORNING` (2 files): own, mentions `CBS`
- `CBS THIS MORNING - HOUR 1` (4 files): own, mentions `CBS`
- `CBS THIS MORNING - HOUR 2` (4 files): own, mentions `CBS`

**CNN 12** (11 unique)

- `CNN NEWSROOM` (1326 files): own, mentions `CNN`
- `CNN PRESENTS` (42 files): own, mentions `CNN`
- `CNN SATURDAY` (40 files): own, mentions `CNN`
- `CNN SATURDAY MORNING` (105 files): own, mentions `CNN`
- `CNN SATURDAY NIGHT` (20 files): own, mentions `CNN`
- `CNN SUNDAY` (40 files): own, mentions `CNN`
- `CNN SUNDAY AFTERNOON` (40 files): own, mentions `CNN`
- `CNN SUNDAY EARLY MORNING` (20 files): own, mentions `CNN`
- `CNN SUNDAY EVENING` (20 files): own, mentions `CNN`
- `CNN SUNDAY MORNING` (60 files): own, mentions `CNN`
- `CNN SUNDAY NIGHT` (59 files): own, mentions `CNN`

**FOX 12** (2 unique)

- `2012 FOX FALL PREVIEW SPECIAL` (1 files): own, mentions `FOX`
- `FOX NEWS SPECIAL: PRESIDENTIAL DEBATES` (2 files): own, mentions `FOX`

**FOXNEWS 12** (7 unique)

- `FORBES ON FOX` (21 files): same network, mentions `FOX`
- `FOX & FRIENDS` (1270 files): same network, mentions `FOX`
- `FOX NEWS LIVE` (246 files): same network, mentions `FOX`
- `FOX NEWS PRORGRAMMING` (20 files): same network, mentions `FOX`
- `FOX NEWS WATCHC` (20 files): same network, mentions `FOX`
- `FOX REPORT` (220 files): same network, mentions `FOX`
- `FOX REPORT WEEKEND` (41 files): same network, mentions `FOX`

**KARE 12** (18 unique)

- `CBS 4 THIS MORNING` (4 files): **OTHER**, mentions `CBS`
- `FOX 9 MORNING 430AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING 5AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING 6AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING 7AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING 8AM` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 MORNING BUZZ` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 10` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 5` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 530` (1 files): **OTHER**, mentions `FOX`
- `FOX 9 NEWS AT 9PM` (1 files): **OTHER**, mentions `FOX`
- `KARE 11 TODAY` (108 files): own, mentions `KARE`
- `KARE AT 4` (109 files): own, mentions `KARE`
- `KARE AT 5` (147 files): own, mentions `KARE`
- `KARE AT 6` (146 files): own, mentions `KARE`
- `KARE AT 630` (1 files): own, mentions `KARE`
- `KARE NEWS AT 10` (150 files): own, mentions `KARE`
- `KARE TODAY WE` (21 files): own, mentions `KARE`

**KMSP 12** (17 unique)

- `FOX 9 MORNING 430AM` (109 files): same network, mentions `FOX`
- `FOX 9 MORNING 5AM` (110 files): same network, mentions `FOX`
- `FOX 9 MORNING 6AM` (110 files): same network, mentions `FOX`
- `FOX 9 MORNING 7AM` (110 files): same network, mentions `FOX`
- `FOX 9 MORNING 8AM` (110 files): same network, mentions `FOX`
- `FOX 9 MORNING BUZZ` (110 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 10` (143 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 5` (153 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 530` (153 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 6` (40 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 9PM` (153 files): same network, mentions `FOX`
- `FOX 9 WE 7AM` (43 files): same network, mentions `FOX`
- `FOX 9 WE 8AM` (21 files): same network, mentions `FOX`
- `FOX 9 WE 9AM` (22 files): same network, mentions `FOX`
- `KARE AT 5` (1 files): **OTHER**, mentions `KARE`
- `KARE AT 6` (1 files): **OTHER**, mentions `KARE`
- `KARE NEWS AT 10` (1 files): **OTHER**, mentions `KARE`

**MSNBC 12** (1 unique)

- `MSNBC LIVE` (1146 files): own, mentions `MSNBC`

**NBC 12** (4 unique)

- `NBC BROADCAST` (17 files): own, mentions `NBC`
- `NBC NEWS` (20 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS` (131 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WEST COAST` (133 files): own, mentions `NBC`

**PBS 12** (1 unique)

- `PBS PRIMETIME` (559 files): own, mentions `PBS`

### 2016

**ABC 16** (13 unique)

- `ABC NIGHTLINE` (1 files): own, mentions `ABC`
- `ABC WORLD NEWS` (4 files): own, mentions `ABC`
- `ABC WORLD NEWS NOW` (109 files): own, mentions `ABC`
- `ABC WORLD NEWS NOW (EASTERN)` (28 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT` (27 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT (CENTRAL)` (13 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT (EASTERN)` (21 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT (WEST COAST)` (14 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT WEST COAST` (130 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT WEST COAST-SATURDAY` (11 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT WEST COAST-SUNDAY` (25 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT WITH DAVID MUIR (WEST COAST` (37 files): own, mentions `ABC`
- `ABC WORLD NEWS WEST COAST` (5 files): own, mentions `ABC`

**CBS 16** (31 unique)

- `CBS 2 NEWS AT 5` (1 files): own, mentions `CBS`
- `CBS 2 NEWS AT 6` (1 files): own, mentions `CBS`
- `CBS EARLY SHOW` (10 files): own, mentions `CBS`
- `CBS EVENING NEWS` (214 files): own, mentions `CBS`
- `CBS EVENING NEWS (CENTRAL)` (13 files): own, mentions `CBS`
- `CBS EVENING NEWS (EASTERN)` (18 files): own, mentions `CBS`
- `CBS EVENING NEWS WEST COAST` (195 files): own, mentions `CBS`
- `CBS EVENING NEWS WEST COAST-SATURDAY` (3 files): own, mentions `CBS`
- `CBS EVENING NEWS WEST COAST-SUNDAY` (5 files): own, mentions `CBS`
- `CBS EVENING NEWS WITH SCOTT PELLEY (WEST COAST)` (37 files): own, mentions `CBS`
- `CBS MORNING NEWS` (54 files): own, mentions `CBS`
- `CBS MORNING NEWS (EASTERN)` (14 files): own, mentions `CBS`
- `CBS NEWS` (35 files): own, mentions `CBS NEWS`
- `CBS NEWS SUNDAY MORNING` (2 files): own, mentions `CBS NEWS`
- `CBS NEWS SUNDAY MORNING (EASTERN)` (6 files): own, mentions `CBS NEWS`
- `CBS NEWS SUNDAY MORNING (WEST COAST)` (21 files): own, mentions `CBS NEWS`
- `CBS NEWS SUNDAY MORNING PART 1` (10 files): own, mentions `CBS NEWS`
- `CBS NEWS SUNDAY MORNING PART 2` (10 files): own, mentions `CBS NEWS`
- `CBS OVERNIGHT NEWS` (54 files): own, mentions `CBS`
- `CBS OVERNIGHT NEWS (EASTERN)` (14 files): own, mentions `CBS`
- `CBS SUNDAY MORNING` (33 files): own, mentions `CBS`
- `CBS SUNDAY MORNING (CENTRAL)` (6 files): own, mentions `CBS`
- `CBS THIS MORNING` (2 files): own, mentions `CBS`
- `CBS THIS MORNING (CENTRAL)` (27 files): own, mentions `CBS`
- `CBS THIS MORNING (EASTERN)` (34 files): own, mentions `CBS`
- `CBS THIS MORNING (WEST COAST)` (143 files): own, mentions `CBS`
- `CBS THIS MORNING HOUR 1` (65 files): own, mentions `CBS`
- `CBS THIS MORNING HOUR 2` (65 files): own, mentions `CBS`
- `CBS THIS MORNING: SATURDAY (WEST COAST)` (28 files): own, mentions `CBS`
- `CBS WEEKEND NEWS (EASTERN)` (3 files): own, mentions `CBS`
- `CBS WEEKEND NEWS (WEST COAST)` (14 files): own, mentions `CBS`

**CNN 16** (20 unique)

- `CNN ELECTION CENTER` (30 files): own, mentions `CNN`
- `CNN NEWSROOM` (155 files): own, mentions `CNN`
- `CNN NEWSROOM WITH BROOKE BALDWIN` (252 files): own, mentions `CNN`
- `CNN NEWSROOM WITH CAROL COSTELLO` (252 files): own, mentions `CNN`
- `CNN NEWSROOM WITH FREDRICKA WHITFIELD` (195 files): own, mentions `CNN`
- `CNN NEWSROOM WITH POPPY HARLOW` (156 files): own, mentions `CNN`
- `CNN PRESENTS` (8 files): own, mentions `CNN`
- `CNN PROGRAMMING` (3964 files): own, mentions `CNN`
- `CNN SATURDAY` (8 files): own, mentions `CNN`
- `CNN SATURDAY MORNING` (20 files): own, mentions `CNN`
- `CNN SATURDAY NIGHT` (4 files): own, mentions `CNN`
- `CNN SUNDAY` (12 files): own, mentions `CNN`
- `CNN SUNDAY AFTERNOON` (8 files): own, mentions `CNN`
- `CNN SUNDAY EARLY MORNING` (4 files): own, mentions `CNN`
- `CNN SUNDAY EVENING` (4 files): own, mentions `CNN`
- `CNN SUNDAY MORNING` (12 files): own, mentions `CNN`
- `CNN SUNDAY NIGHT` (12 files): own, mentions `CNN`
- `CNN TODAY` (91 files): own, mentions `CNN`
- `CNN TONIGHT WITH DON LEMON` (256 files): own, mentions `CNN`
- `NEWS FROM CNN` (46 files): own, mentions `CNN`

**FOX 16** (68 unique)

- `ABC WORLD NEWS NOW` (2 files): **OTHER**, mentions `ABC`
- `ABC WORLD NEWS TONIGHT WEST COAST` (1 files): **OTHER**, mentions `ABC`
- `CAFE CNN` (4 files): **OTHER**, mentions `CNN`
- `CBS EVENING NEWS` (1 files): **OTHER**, mentions `CBS`
- `CBS EVENING NEWS WEST COAST` (1 files): **OTHER**, mentions `CBS`
- `CBS MORNING NEWS` (1 files): **OTHER**, mentions `CBS`
- `CBS OVERNIGHT NEWS` (1 files): **OTHER**, mentions `CBS`
- `CBS THIS MORNING HOUR 1` (1 files): **OTHER**, mentions `CBS`
- `CBS THIS MORNING HOUR 2` (1 files): **OTHER**, mentions `CBS`
- `CNBC REPORTS` (2 files): **OTHER**, mentions `CNBC`
- `CNN DINERO` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 10AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 11AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 12AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 12PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 1AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 1PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 2AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 2PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 3PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 4AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 4PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 5AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 5PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 6AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 6PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 7AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 7PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 8AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 8PM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN INTERNATIONAL 9AM-ET` (1 files): **OTHER**, mentions `CNN`
- `CNN NEWSROOM WITH BROOKE BALDWIN` (4 files): **OTHER**, mentions `CNN`
- `CNN NEWSROOM WITH CAROL COSTELLO` (4 files): **OTHER**, mentions `CNN`
- `CNN TONIGHT WITH DON LEMON` (4 files): **OTHER**, mentions `CNN`
- `CSPAN 10AM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 10PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 11AM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 12PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 1PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 3PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 4PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 5PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 6AM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 6PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 7AM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 7PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 8AM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 8PM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 9AM` (1 files): **OTHER**, mentions `CSPAN`
- `CSPAN 9PM` (1 files): **OTHER**, mentions `CSPAN`
- `DEPORTES CNN` (1 files): **OTHER**, mentions `CNN`
- `FBN:AM` (1 files): **OTHER**, mentions `FBN`
- `FOX & FRIENDS` (3 files): own, mentions `FOX`
- `FOX AND FRIENDS FIRST` (1 files): own, mentions `FOX`
- `FOX COLLEGE HOOPS TIP-OFF` (1 files): own, mentions `FOX`
- `FOX NFL KICKOFF` (1 files): own, mentions `FOX`
- `FOX NFL SUNDAY` (3 files): own, mentions `FOX`
- `FOX PRIMETIME 07:00 PM` (30 files): own, mentions `FOX`
- `FOX PRIMETIME 07:30 PM` (30 files): own, mentions `FOX`
- `FOX PRIMETIME 08:00 PM` (30 files): own, mentions `FOX`
- `FOX PRIMETIME 08:30 PM` (29 files): own, mentions `FOX`
- `MSNBC LIVE` (2 files): **OTHER**, mentions `MSNBC`
- `MSNBC LIVE WITH JOS D AZ-BALART` (4 files): **OTHER**, mentions `MSNBC`
- `MSNBC LIVE WITH KATE SNOW` (4 files): **OTHER**, mentions `MSNBC`
- `MSNBC LIVE WITH TAMRON HALL` (2 files): **OTHER**, mentions `MSNBC`
- `MSNBC LIVE WITH THOMAS ROBERTS` (4 files): **OTHER**, mentions `MSNBC`
- `NBC NIGHTLY NEWS` (1 files): **OTHER**, mentions `NBC`
- `NBC NIGHTLY NEWS WEST COAST` (1 files): **OTHER**, mentions `NBC`

**FOXNEWS 16** (15 unique)

- `FORBES ON FOX` (31 files): same network, mentions `FOX`
- `FOX & FRIENDS` (578 files): same network, mentions `FOX`
- `FOX AND FRIENDS FIRST` (163 files): same network, mentions `FOX`
- `FOX AND FRIENDS SATURDAY` (140 files): same network, mentions `FOX`
- `FOX AND FRIENDS SUNDAY` (137 files): same network, mentions `FOX`
- `FOX NEWS LIVE` (124 files): same network, mentions `FOX`
- `FOX NEWS LIVE WEEKEND` (8 files): same network, mentions `FOX`
- `FOX NEWS PRORGRAMMING` (4 files): same network, mentions `FOX`
- `FOX NEWS REPORTING` (4 files): same network, mentions `FOX`
- `FOX NEWS SUNDAY WITH CHRIS WALLACE` (95 files): same network, mentions `FOX`
- `FOX NEWS WATCHC` (4 files): same network, mentions `FOX`
- `FOX REPORT` (28 files): same network, mentions `FOX`
- `FOX REPORT SATURDAY` (70 files): same network, mentions `FOX`
- `FOX REPORT SUNDAY` (68 files): same network, mentions `FOX`
- `FOX REPORT WEEKEND` (8 files): same network, mentions `FOX`

**KARE 16** (19 unique)

- `KARE 10PM` (183 files): own, mentions `KARE`
- `KARE 11 TODAY` (2 files): own, mentions `KARE`
- `KARE 430AM` (129 files): own, mentions `KARE`
- `KARE 4PM` (130 files): own, mentions `KARE`
- `KARE 530AM` (130 files): own, mentions `KARE`
- `KARE 5AM` (129 files): own, mentions `KARE`
- `KARE 5PM` (130 files): own, mentions `KARE`
- `KARE 5PM-SATURDAY` (27 files): own, mentions `KARE`
- `KARE 5PM-SUNDAY` (27 files): own, mentions `KARE`
- `KARE 630AM` (129 files): own, mentions `KARE`
- `KARE 630PM` (130 files): own, mentions `KARE`
- `KARE 6AM` (129 files): own, mentions `KARE`
- `KARE 6PM` (130 files): own, mentions `KARE`
- `KARE AT 4` (2 files): own, mentions `KARE`
- `KARE AT 5` (2 files): own, mentions `KARE`
- `KARE AT 6` (2 files): own, mentions `KARE`
- `KARE NEWS AT 10` (2 files): own, mentions `KARE`
- `KARE TODAY` (130 files): own, mentions `KARE`
- `KARE-SATURDAY` (27 files): own, mentions `KARE`

**KFXA 16** (2 unique)

- `FOX 28 MORNING LIVE` (105 files): same network, mentions `FOX`
- `FOX 28 NEWS AT 9` (158 files): same network, mentions `FOX`

**KMSP 16** (34 unique)

- `FOX 9 MORNING 430AM` (3 files): same network, mentions `FOX`
- `FOX 9 MORNING 5AM` (16 files): same network, mentions `FOX`
- `FOX 9 MORNING 6AM` (21 files): same network, mentions `FOX`
- `FOX 9 MORNING 7AM` (21 files): same network, mentions `FOX`
- `FOX 9 MORNING 8AM` (22 files): same network, mentions `FOX`
- `FOX 9 MORNING BUZZ` (2 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 10` (25 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 5` (27 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 530` (2 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 6` (2 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 9PM` (29 files): same network, mentions `FOX`
- `FOX 9 WE 7AM` (8 files): same network, mentions `FOX`
- `FOX 9 WE 8AM` (4 files): same network, mentions `FOX`
- `FOX 9 WE 9AM` (4 files): same network, mentions `FOX`
- `KMSP 10AM` (130 files): own, mentions `KMSP`
- `KMSP 10AM-SUNDAY` (27 files): own, mentions `KMSP`
- `KMSP 10PM` (183 files): own, mentions `KMSP`
- `KMSP 430AM` (129 files): own, mentions `KMSP`
- `KMSP 530-SUNDAY` (26 files): own, mentions `KMSP`
- `KMSP 530PM` (130 files): own, mentions `KMSP`
- `KMSP 5AM` (130 files): own, mentions `KMSP`
- `KMSP 5PM` (130 files): own, mentions `KMSP`
- `KMSP 5PM-SATURDAY` (27 files): own, mentions `KMSP`
- `KMSP 5PM-SUNDAY` (27 files): own, mentions `KMSP`
- `KMSP 6AM` (129 files): own, mentions `KMSP`
- `KMSP 6PM` (130 files): own, mentions `KMSP`
- `KMSP 6PM-SATURDAY` (27 files): own, mentions `KMSP`
- `KMSP 7AM` (129 files): own, mentions `KMSP`
- `KMSP 7AM-SUNDAY` (27 files): own, mentions `KMSP`
- `KMSP 8AM` (130 files): own, mentions `KMSP`
- `KMSP 9AM` (130 files): own, mentions `KMSP`
- `KMSP 9AM-SUNDAY` (27 files): own, mentions `KMSP`
- `KMSP 9PM` (182 files): own, mentions `KMSP`
- `KMSP-SATURDAY` (41 files): own, mentions `KMSP`

**KSTP 16** (22 unique)

- `KSTP 10PM` (127 files): own, mentions `KSTP`
- `KSTP 10PM-SATURDAY` (26 files): own, mentions `KSTP`
- `KSTP 10PM-SUNDAY` (27 files): own, mentions `KSTP`
- `KSTP 430AM` (129 files): own, mentions `KSTP`
- `KSTP 430PM` (128 files): own, mentions `KSTP`
- `KSTP 530AM` (130 files): own, mentions `KSTP`
- `KSTP 5AM` (129 files): own, mentions `KSTP`
- `KSTP 5PM` (128 files): own, mentions `KSTP`
- `KSTP 5PM-SATURDAY` (27 files): own, mentions `KSTP`
- `KSTP 5PM-SUNDAY` (27 files): own, mentions `KSTP`
- `KSTP 630AM` (126 files): own, mentions `KSTP`
- `KSTP 630PM` (128 files): own, mentions `KSTP`
- `KSTP 6AM` (127 files): own, mentions `KSTP`
- `KSTP 6AM-SATURDAY` (27 files): own, mentions `KSTP`
- `KSTP 6AM-SUNDAY` (26 files): own, mentions `KSTP`
- `KSTP 6PM` (128 files): own, mentions `KSTP`
- `KSTP 8AM-SATURDAY` (27 files): own, mentions `KSTP`
- `KSTP 8AM-SUNDAY` (27 files): own, mentions `KSTP`
- `KSTP MIDDAY` (128 files): own, mentions `KSTP`
- `KSTP-AT ISSUE` (27 files): own, mentions `KSTP`
- `KSTP-ON THE ROAD` (27 files): own, mentions `KSTP`
- `KSTP-TWIN CITIES LIVE` (128 files): own, mentions `KSTP`

**Kgan 16** (6 unique)

- `CBS 2 NEWS @ 10` (135 files): same network, mentions `CBS`
- `CBS 2 NEWS @ 6` (118 files): same network, mentions `CBS`
- `CBS 2 NEWS @ NOON` (100 files): same network, mentions `CBS`
- `CBS 2 NEWS LIVE AT 5` (99 files): same network, mentions `CBS`
- `CBS 2 THIS MORNING` (103 files): same network, mentions `CBS`
- `CBS 2 THIS MORNING EARLY EDITION` (103 files): same network, mentions `CBS`

**MSNBC 16** (9 unique)

- `MSNBC LIVE` (654 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH ANDREA MITCHELL` (24 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH CRAIG MELVIN` (24 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH JOS D AZ-BALART` (497 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH KATE SNOW` (496 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH STEPHANIE RUHLE` (24 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH STEVE KORNACKI` (24 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH TAMRON HALL` (312 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH THOMAS ROBERTS` (520 files): own, mentions `MSNBC`

**NBC 16** (9 unique)

- `NBC NEWS` (4 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS` (219 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS (CENTRAL)` (21 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS (EASTERN)` (21 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WEST COAST` (158 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WEST COAST-SATURDAY` (20 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WEST COAST-SUNDAY` (23 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WITH LESTER HOLT (WEST COAST)` (53 files): own, mentions `NBC`
- `NBC TODAY SHOW` (7 files): own, mentions `NBC`

**PBS 16** (10 unique)

- `PBS PRIMETIME` (74 files): own, mentions `PBS`
- `PBS WEEKEND PRIMETIME` (27 files): own, mentions `PBS`
- `PBSOM2 12AM DAILY` (142 files): **OTHER**, mentions `PBSOM2`
- `PBSOM2 1AM DAILY` (39 files): **OTHER**, mentions `PBSOM2`
- `PBSOM2 2AM DAILY` (20 files): **OTHER**, mentions `PBSOM2`
- `PBSOM2 3AM DAILY` (19 files): **OTHER**, mentions `PBSOM2`
- `PBSOM2 5PM DAILY` (146 files): **OTHER**, mentions `PBSOM2`
- `PBSOM2 6PM DAILY` (144 files): **OTHER**, mentions `PBSOM2`
- `PBSOM2 7PM DAILY` (144 files): **OTHER**, mentions `PBSOM2`
- `PBSOM2 8PM DAILY` (143 files): **OTHER**, mentions `PBSOM2`

**WCCO 16** (20 unique)

- `WCCO 10PM` (143 files): own, mentions `WCCO`
- `WCCO 10PM-ROSEN` (12 files): own, mentions `WCCO`
- `WCCO 10PM-SATURDAY` (26 files): own, mentions `WCCO`
- `WCCO 4 AT THE FAIR` (13 files): own, mentions `WCCO`
- `WCCO 430AM` (129 files): own, mentions `WCCO`
- `WCCO 530AM` (130 files): own, mentions `WCCO`
- `WCCO 5AM` (129 files): own, mentions `WCCO`
- `WCCO 5PM` (130 files): own, mentions `WCCO`
- `WCCO 5PM-SATURDAY` (27 files): own, mentions `WCCO`
- `WCCO 5PM-SUNDAY` (27 files): own, mentions `WCCO`
- `WCCO 630AM` (129 files): own, mentions `WCCO`
- `WCCO 6AM` (129 files): own, mentions `WCCO`
- `WCCO 6AM-SUNDAY` (26 files): own, mentions `WCCO`
- `WCCO 6PM` (130 files): own, mentions `WCCO`
- `WCCO 8AM-SATURDAY` (26 files): own, mentions `WCCO`
- `WCCO MID MORNING` (130 files): own, mentions `WCCO`
- `WCCO NOON` (130 files): own, mentions `WCCO`
- `WCCO SUNDAY` (26 files): own, mentions `WCCO`
- `WCCO-LIFE TO THE MAX` (26 files): own, mentions `WCCO`
- `WCCO-URBAN PERSPECTIVES` (15 files): own, mentions `WCCO`

**WMSN 16** (1 unique)

- `FOX 47 NEWS AT 9` (144 files): same network, mentions `FOX`

### 2020

**ABC 20** (6 unique)

- `ABC NEWS NOW` (240 files): own, mentions `ABC NEWS`
- `ABC WORLD NEWS NOW` (357 files): own, mentions `ABC`
- `ABC WORLD NEWS NOW (WEST COAST)` (732 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT (CENTRAL)` (324 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT (EAST)` (336 files): own, mentions `ABC`
- `ABC WORLD NEWS TONIGHT (WEST COAST)` (507 files): own, mentions `ABC`

**ABC News 20** (50 unique)

- `ABC NEWS LIVE 01:00 AM` (247 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 01:00 PM` (263 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 01:30 AM` (274 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 01:30 PM` (281 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 02:00 AM` (270 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 02:00 PM` (271 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 02:30 AM` (285 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 02:30 PM` (278 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 03:00 AM` (261 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 03:00 PM` (257 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 03:30 AM` (223 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 03:30 PM` (256 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 04:00 AM` (203 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 04:00 PM` (253 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 04:30 AM` (216 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 04:30 PM` (260 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 05:00 AM` (209 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 05:00 PM` (251 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 05:30 AM` (234 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 05:30 PM` (282 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 06:00 AM` (249 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 06:00 PM` (267 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 06:30 AM` (269 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 06:30 PM` (276 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 07:00 AM` (229 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 07:00 PM` (248 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 07:30 AM` (281 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 07:30 PM` (275 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 08:00 AM` (255 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 08:00 PM` (261 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 08:30 AM` (277 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 08:30 PM` (260 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 09:00 AM` (261 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 09:00 PM` (255 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 09:30 AM` (255 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 09:30 PM` (237 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 10:00 AM` (235 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 10:00 PM` (207 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 10:30 AM` (238 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 10:30 PM` (201 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 11:00 AM` (215 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 11:00 PM` (185 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 11:30 AM` (235 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 11:30 PM` (201 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 12:00 AM` (198 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 12:00 PM` (221 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 12:30 AM` (227 files): own, mentions `ABC NEWS`
- `ABC NEWS LIVE 12:30 PM` (230 files): own, mentions `ABC NEWS`
- `ABC WORLD NEWS NOW (WEST COAST)` (3 files): same network, mentions `ABC`
- `ABC WORLD NEWS TONIGHT (WEST COAST)` (2 files): same network, mentions `ABC`

**CBS 20** (17 unique)

- `CBS EVENING NEWS (CENTRAL)` (292 files): own, mentions `CBS`
- `CBS EVENING NEWS (EAST)` (300 files): own, mentions `CBS`
- `CBS EVENING NEWS (WEST COAST)` (250 files): own, mentions `CBS`
- `CBS MORNING NEWS` (149 files): own, mentions `CBS`
- `CBS MORNING NEWS (CENTRAL)` (65 files): own, mentions `CBS`
- `CBS MORNING NEWS (EAST)` (212 files): own, mentions `CBS`
- `CBS MORNING NEWS (WEST COAST)` (250 files): own, mentions `CBS`
- `CBS NEWS SUNDAY MORNING (WEST COAST)` (147 files): own, mentions `CBS NEWS`
- `CBS OVERNIGHT NEWS` (1111 files): own, mentions `CBS`
- `CBS SUNDAY MORNING (CENTRAL)` (82 files): own, mentions `CBS`
- `CBS SUNDAY MORNING (EAST)` (84 files): own, mentions `CBS`
- `CBS THIS MORNING (CENTRAL)` (932 files): own, mentions `CBS`
- `CBS THIS MORNING (EAST)` (428 files): own, mentions `CBS`
- `CBS THIS MORNING (WEST COAST)` (1000 files): own, mentions `CBS`
- `CBS THIS MORNING SATURDAY (EAST)` (84 files): own, mentions `CBS`
- `CBS THIS MORNING: SATURDAY (WEST COAST)` (200 files): own, mentions `CBS`
- `CBS WEEKEND NEWS (WEST COAST)` (100 files): own, mentions `CBS`

**CBS News 20** (23 unique)

- `CBSN 1 AM DAILY` (252 files): own, mentions `CBSN`
- `CBSN 1 PM DAILY` (303 files): own, mentions `CBSN`
- `CBSN 10 AM DAILY` (306 files): own, mentions `CBSN`
- `CBSN 10 PM DAILY` (263 files): own, mentions `CBSN`
- `CBSN 11 AM DAILY` (303 files): own, mentions `CBSN`
- `CBSN 11 PM DAILY` (260 files): own, mentions `CBSN`
- `CBSN 12 AM DAILY` (261 files): own, mentions `CBSN`
- `CBSN 12 PM DAILY` (305 files): own, mentions `CBSN`
- `CBSN 2 AM DAILY` (252 files): own, mentions `CBSN`
- `CBSN 2 PM DAILY` (303 files): own, mentions `CBSN`
- `CBSN 3 PM DAILY` (303 files): own, mentions `CBSN`
- `CBSN 4 AM DAILY` (256 files): own, mentions `CBSN`
- `CBSN 4 PM DAILY` (304 files): own, mentions `CBSN`
- `CBSN 5 AM DAILY` (250 files): own, mentions `CBSN`
- `CBSN 5 PM DAILY` (304 files): own, mentions `CBSN`
- `CBSN 6 AM DAILY` (249 files): own, mentions `CBSN`
- `CBSN 6 PM DAILY` (297 files): own, mentions `CBSN`
- `CBSN 7 AM DAILY` (283 files): own, mentions `CBSN`
- `CBSN 7 PM DAILY` (284 files): own, mentions `CBSN`
- `CBSN 8 AM DAILY` (310 files): own, mentions `CBSN`
- `CBSN 8 PM DAILY` (281 files): own, mentions `CBSN`
- `CBSN 9 AM DAILY` (306 files): own, mentions `CBSN`
- `CBSN 9 PM DAILY` (279 files): own, mentions `CBSN`

**CNN 20** (91 unique)

- `CNBC WORLD 01:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 01:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 01:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 01:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 02:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 02:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 02:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 02:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 03:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 03:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 03:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 03:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 04:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 04:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 04:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 04:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 05:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 05:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 05:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 05:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 06:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 06:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 06:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 06:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 07:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 07:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 07:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 07:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 08:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 08:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 08:30 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 08:30 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 09:00 AM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 09:00 PM` (5 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 09:30 AM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 09:30 PM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 10:00 AM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 10:00 PM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 10:30 AM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 10:30 PM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 11:00 AM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 11:00 PM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 11:30 AM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 11:30 PM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 12:00 AM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 12:00 PM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 12:30 AM` (4 files): **OTHER**, mentions `CNBC`
- `CNBC WORLD 12:30 PM` (4 files): **OTHER**, mentions `CNBC`
- `CNN 01:00 AM` (1 files): own, mentions `CNN`
- `CNN 01:00 PM` (1 files): own, mentions `CNN`
- `CNN 01:30 AM` (1 files): own, mentions `CNN`
- `CNN 01:30 PM` (1 files): own, mentions `CNN`
- `CNN 02:00 AM` (1 files): own, mentions `CNN`
- `CNN 02:00 PM` (1 files): own, mentions `CNN`
- `CNN 02:30 AM` (1 files): own, mentions `CNN`
- `CNN 02:30 PM` (1 files): own, mentions `CNN`
- `CNN 03:00 AM` (1 files): own, mentions `CNN`
- `CNN 03:30 AM` (1 files): own, mentions `CNN`
- `CNN 04:00 AM` (1 files): own, mentions `CNN`
- `CNN 04:30 AM` (1 files): own, mentions `CNN`
- `CNN 05:00 AM` (1 files): own, mentions `CNN`
- `CNN 05:30 AM` (1 files): own, mentions `CNN`
- `CNN 06:00 AM` (1 files): own, mentions `CNN`
- `CNN 06:30 AM` (1 files): own, mentions `CNN`
- `CNN 07:00 AM` (1 files): own, mentions `CNN`
- `CNN 07:30 AM` (1 files): own, mentions `CNN`
- `CNN 08:00 AM` (1 files): own, mentions `CNN`
- `CNN 08:30 AM` (1 files): own, mentions `CNN`
- `CNN 09:00 AM` (1 files): own, mentions `CNN`
- `CNN 09:30 AM` (1 files): own, mentions `CNN`
- `CNN 10:00 AM` (1 files): own, mentions `CNN`
- `CNN 10:30 AM` (1 files): own, mentions `CNN`
- `CNN 11:00 AM` (1 files): own, mentions `CNN`
- `CNN 11:30 AM` (1 files): own, mentions `CNN`
- `CNN 12:00 AM` (1 files): own, mentions `CNN`
- `CNN 12:00 PM` (1 files): own, mentions `CNN`
- `CNN 12:30 AM` (1 files): own, mentions `CNN`
- `CNN 12:30 PM` (1 files): own, mentions `CNN`
- `CNN NEWSROOM` (1011 files): own, mentions `CNN`
- `CNN NEWSROOM LIVE` (131 files): own, mentions `CNN`
- `CNN NEWSROOM LIVE (CNNI)` (312 files): own, mentions `CNN`, `CNNI`
- `CNN NEWSROOM WITH BROOKE BALDWIN` (352 files): own, mentions `CNN`
- `CNN NEWSROOM WITH CAROL COSTELLO` (355 files): own, mentions `CNN`
- `CNN NEWSROOM WITH FREDERICKA WHITFIELD` (15 files): own, mentions `CNN`
- `CNN NEWSROOM WITH FREDRICKA WHITFIELD` (253 files): own, mentions `CNN`
- `CNN NEWSROOM WITH POPPY HARLOW` (181 files): own, mentions `CNN`
- `CNN OVERNIGHT` (430 files): own, mentions `CNN`
- `CNN RIGHT NOW` (175 files): own, mentions `CNN`
- `CNN SPECIAL PROGRAMMING` (204 files): own, mentions `CNN`
- `CNN TONIGHT` (209 files): own, mentions `CNN`
- `CNN TONIGHT WITH DON LEMON` (175 files): own, mentions `CNN`

**FOX 20** (2 unique)

- `FBN:AM` (1 files): **OTHER**, mentions `FBN`
- `FOX NEWS SUNDAY` (27 files): own, mentions `FOX`

**FOXNEWS 20** (17 unique)

- `FOX & FRIENDS` (624 files): same network, mentions `FOX`
- `FOX & FRIENDS FIRST` (17 files): same network, mentions `FOX`
- `FOX & FRIENDS SUNDAY` (112 files): same network, mentions `FOX`
- `FOX AND FRIENDS` (108 files): same network, mentions `FOX`
- `FOX AND FRIENDS FIRST` (259 files): same network, mentions `FOX`
- `FOX AND FRIENDS SATURDAY` (33 files): same network, mentions `FOX`
- `FOX AND FRIENDS SUNDAY` (36 files): same network, mentions `FOX`
- `FOX AND FRIENDS WEEKEND` (23 files): same network, mentions `FOX`
- `FOX NATION'S FAVORITE THINGS` (14 files): same network, mentions `FOX`
- `FOX NEWS @ NIGHT` (214 files): same network, mentions `FOX`
- `FOX NEWS AT NIGHT` (4 files): same network, mentions `FOX`
- `FOX NEWS PRIMETIME` (12 files): same network, mentions `FOX`
- `FOX NEWS REPORTING` (151 files): same network, mentions `FOX`
- `FOX NEWS SUNDAY WITH CHRIS WALLACE` (32 files): same network, mentions `FOX`
- `FOX REPORT SATURDAY` (11 files): same network, mentions `FOX`
- `FOX REPORT WEEKEND` (50 files): same network, mentions `FOX`
- `FOX REPORT WITH JON SCOTT` (32 files): same network, mentions `FOX`

**KARE 20** (7 unique)

- `KARE 11 NEWS AT 10` (360 files): own, mentions `KARE`
- `KARE 11 NEWS AT 11` (176 files): own, mentions `KARE`
- `KARE 11 NEWS AT 4` (257 files): own, mentions `KARE`
- `KARE 11 NEWS AT 5` (357 files): own, mentions `KARE`
- `KARE 11 NEWS AT 6` (308 files): own, mentions `KARE`
- `KARE 11 NEWS SATURDAY` (103 files): own, mentions `KARE`
- `KARE 11 NEWS SUNRISE` (764 files): own, mentions `KARE`

**KMSP 20** (12 unique)

- `FOX 9 AT 9` (364 files): same network, mentions `FOX`
- `FOX 9 BUZZ` (260 files): same network, mentions `FOX`
- `FOX 9 MORNING` (1295 files): same network, mentions `FOX`
- `FOX 9 MORNING SATURDAY` (104 files): same network, mentions `FOX`
- `FOX 9 MORNING SUNDAY` (159 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 11` (259 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 5` (311 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 530` (258 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 6` (258 files): same network, mentions `FOX`
- `FOX 9 NEWS AT 630PM` (258 files): same network, mentions `FOX`
- `FOX 9 SPORTS NOW` (105 files): same network, mentions `FOX`
- `FOX 9: 10 AT 10` (311 files): same network, mentions `FOX`

**MSNBC 20** (15 unique)

- `MSNBC LIVE` (262 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH ALEX WITT` (92 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH ALI VELSHI` (321 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH AYMAN MOHYELDIN` (118 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH CRAIG MELVIN` (419 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH DAVID GURA` (68 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH HAILLIE JACKSON` (156 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH HALLIE JACKSON` (278 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH KATY TUR` (318 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH KATY TURA` (122 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH STEPHANIE RUHLE` (442 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH STEVE KORNACKI` (86 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH VELSHI & RUHLE` (323 files): own, mentions `MSNBC`
- `MSNBC LIVE WITH YASMIN VOSSOUGHIAN` (24 files): own, mentions `MSNBC`
- `MSNBC REPORTS` (6 files): own, mentions `MSNBC`

**NBC 20** (6 unique)

- `NBC NIGHTLY NEWS` (9 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS (CENTRAL)` (301 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS (EAST)` (408 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS (WEST COAST)` (371 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WITH LESTER HOLT` (49 files): own, mentions `NBC`
- `NBC NIGHTLY NEWS WITH LESTER HOLT (WEST COAST)` (98 files): own, mentions `NBC`

**NBC News Now 20** (48 unique)

- `NBC NEWS NOW 01:00 AM` (27 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 01:00 PM` (159 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 01:30 AM` (27 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 01:30 PM` (160 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 02:00 AM` (27 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 02:00 PM` (237 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 02:30 AM` (26 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 02:30 PM` (237 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 03:00 AM` (26 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 03:00 PM` (235 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 03:30 AM` (26 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 03:30 PM` (238 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 04:00 AM` (54 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 04:00 PM` (232 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 04:30 AM` (52 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 04:30 PM` (233 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 05:00 AM` (142 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 05:00 PM` (233 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 05:30 AM` (147 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 05:30 PM` (237 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 06:00 AM` (152 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 06:00 PM` (234 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 06:30 AM` (152 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 06:30 PM` (238 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 07:00 AM` (156 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 07:00 PM` (231 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 07:30 AM` (155 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 07:30 PM` (236 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 08:00 AM` (151 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 08:00 PM` (235 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 08:30 AM` (157 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 08:30 PM` (234 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 09:00 AM` (153 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 09:00 PM` (230 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 09:30 AM` (155 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 09:30 PM` (235 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 10:00 AM` (155 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 10:00 PM` (153 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 10:30 AM` (142 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 10:30 PM` (152 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 11:00 AM` (143 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 11:00 PM` (150 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 11:30 AM` (143 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 11:30 PM` (146 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 12:00 AM` (27 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 12:00 PM` (143 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 12:30 AM` (27 files): own, mentions `NBC NEWS NOW`
- `NBC NEWS NOW 12:30 PM` (146 files): own, mentions `NBC NEWS NOW`

**PBS 20** (6 unique)

- `PBS NEWSHOUR` (8 files): own, mentions `PBS`
- `PBS NEWSHOUR (CENTRAL TIME)` (16 files): own, mentions `PBS`
- `PBS NEWSHOUR WEEKEND` (77 files): own, mentions `PBS`
- `PBS NEWSHOUR WEEKEND (WEST COAST)` (96 files): own, mentions `PBS`
- `THE PBS NEWSHOUR` (297 files): own, mentions `PBS`
- `THE PBS NEWSHOUR (WEST COAST)` (950 files): own, mentions `PBS`

**WCCO 20** (58 unique)

- `CBSN MINNESOTA 01:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 01:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 01:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 01:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 02:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 02:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 02:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 02:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 03:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 03:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 03:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 03:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 04:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 04:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 04:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 04:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 05:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 05:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 05:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 05:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 06:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 06:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 06:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 06:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 07:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 07:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 07:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 07:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 08:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 08:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 08:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 08:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 09:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 09:00 PM` (1 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 09:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 09:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 10:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 10:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 10:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 10:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 11:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 11:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 11:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 11:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 12:00 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 12:00 PM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 12:30 AM` (2 files): **OTHER**, mentions `CBSN`
- `CBSN MINNESOTA 12:30 PM` (2 files): **OTHER**, mentions `CBSN`
- `FOX 9 PLUS NEWS AT 7PM` (2 files): **OTHER**, mentions `FOX`
- `WCCO 4 MID-MORNING` (249 files): own, mentions `WCCO`
- `WCCO 4 NEWS AT 5:30PM` (49 files): own, mentions `WCCO`
- `WCCO 4 NEWS AT FIVE` (298 files): own, mentions `WCCO`
- `WCCO 4 NEWS AT NOON` (249 files): own, mentions `WCCO`
- `WCCO 4 NEWS AT SIX` (253 files): own, mentions `WCCO`
- `WCCO 4 NEWS AT TEN` (347 files): own, mentions `WCCO`
- `WCCO 4 NEWS SATURDAY MORNING` (49 files): own, mentions `WCCO`
- `WCCO 4 NEWS SUNDAY MORNING` (98 files): own, mentions `WCCO`
- `WCCO 4 NEWS THIS MORNING` (744 files): own, mentions `WCCO`

Totals: 864 unique program names mention a station; 519 own, 128 same network, 217 other.

## Section 3: Other structural issues found

Not fixed yet; listed so we can decide what to do.

1. **`2016 ... /<station> 16/July 16/` contains July 2008 transcripts.** Day folders `070108`-`073108` sit next to the real `070116`-`073116` ones in 11 station folders (6,596 files). Their line 2 dates say 2008, and **all 6,596 are byte-for-byte duplicates** of files already in the 2008 folder. They would be double-counted (and counted as 2016) unless removed or skipped.
2. **`2020 ... /<station> 20/April 20/` contains April 2022 transcripts.** Day folders `040122`-`042822` in 15 station folders (7,604 files, line 2 dates say 2022). There is no 2022 dataset in `Extracted` to compare against.
3. **Months outside July-November** even though folders are named `Jul-Nov`: 2016 has `January 16` folders in 13 stations; 2020 has all 12 months (`January 20` ... `December 20`) in every station. `Codes Used/keep_july_november_months.py` was apparently not run on these two years.
4. **PDFs mixed in with transcripts**: 1,843 `.pdf` files in `2016/MSNBC 16` (1,423 in `August 16`, 420 in `January 16`), sitting next to `.txt` files with the same names.
5. **2004 file names have no timezone**: all 21,035 2004 files are named like `ABC 080104 0500PM  ABC World News Tonight.txt` (two spaces where `CT`/`ET` should be). Some program names are also cut off (`ABC WORLD NEWS TONIG`).
6. **Broken file names in `2020/ABC News 20/October 20`**: 11 files named `ABC News 10DD20 nan .txt` and 1 named `ABC News 100120 UnknownTime UnknownTZ.txt`.
7. **Missing months**: `TPT 04` has no `July 04` or `November 04`; `CNN 20` has no `September 20`; 2016 `ABC News 16` only has `July 16`, `CBS News 16` only `August/January/November 16`, `NBC News Now 16` only `August/November 16`.
8. **Stations not present every year**: `KFXA`, `Kgan`, `WISC`, `WMSN` only in 2008/2016; `TPT` only in 2004; `ABC News`, `CBS News`, `NBC News Now` only in 2016/2020.
9. **Folder name quirks**: `2008 Available  Txt News Transcripts` has a double space; `Kgan` is the only lowercase station folder.
10. **Mac clutter**: 25 `.DS_Store` files and a `__MACOSX` folder in the 2004 set (safe to ignore/skip).
11. **No 2024 folder** in `Extracted` (only `Desktop/2024 Available Txt News Transcripts.zip`).
12. **Checked and fine**: every `.txt` is readable and non-empty; for every file name that follows the normal pattern (all years except 2004), the station prefix matches its folder and the date matches its day folder; every day folder matches its month folder.

## Section 4: Every alias and variant, with comments

This lists every line-1 code from Section 1 that is **not an exact match** for its folder's station but is (or might be) the same station. It also lists the look-alikes: codes that share letters with a station name or come from the same company but are a different channel. File counts are summed over all years, and only include files in the station's own folder.

What each column means:

- **Obvious?** Would a reader see the link right away?
  - *Obvious*: the station name plus a suffix or prefix (`ABC-ENT`, `NDSABC`).
  - *Known abbrev.*: a different string, but a standard, publicly used abbreviation (`FNC` for Fox News Channel).
  - *Needs context*: you need outside knowledge or the file content to see the link.
- **Chance match?** Could the shared letters be a coincidence, so a substring rule would match the wrong thing?
  - *No*: the letters are really the station's name.
  - *Possible* / *Yes*: explained in the comment.
- **Well known?** Is the code recognized outside this dataset?
  - *Yes, public*: the network itself uses it.
  - *Vendor code*: looks like an internal code from the transcript/monitoring service. Nobody outside would recognize it, but it follows a clear pattern.
- **Current rule**: what `count_station_headers.py` does today (station name as its own word, case-insensitive).
- **Suggested**: my recommendation for an alias table.

What the recurring vendor patterns mean, based on the files:

- **`-ENT`** = the network's **entertainment** feed (`Daytime Programming`, `Primetime Programming`, soap operas, talk shows). Same network as the news feed, same channel.
- **`NDS` prefix** = **East Coast network feed**. Every `NDS...` file is stamped `ET` and its program names end in `(EAST)`, e.g. `GOOD MORNING AMERICA (EAST)`. The letters themselves aren't documented anywhere in the data.
- **`LAX` suffix** = **West Coast (Los Angeles) network feed**. Every `...LAX` file is stamped `PT` and its program names end in `(WEST COAST)`.
- These combine: `NDSABC-ENT` = ABC East Coast entertainment feed, `CBSLAX-ENT` = CBS West Coast entertainment feed.

### 4a. Broadcast networks: ABC, CBS, NBC, FOX

| Folder | Code | Years | Files | Obvious? | Chance match? | Well known? | Current rule | Suggested | Comment |
|---|---|---|---|---|---|---|---|---|---|
| ABC | `ABC-ENT` | 08-20 | 7,264 | Obvious | No | Vendor code | yes | **yes** | ABC entertainment feed. Same as the `ABC` / `ABC-02` kind of case: name plus a tag. |
| ABC | `NDSABC` | 16, 20 | 2,807 | Obvious | No | Vendor code | **no** | **yes** | ABC East feed (`GOOD MORNING AMERICA (EAST)`, `NIGHTLINE (EAST)`). Same programs as plain `ABC`. |
| ABC | `ABCLAX` | 20 | 4,353 | Obvious | No | Vendor code | **no** | **yes** | ABC West Coast feed (`ABC WORLD NEWS TONIGHT (WEST COAST)`). Largest single code in `ABC 20`, so the rule choice swings 2020 a lot. |
| ABC | `NDSABC-ENT` | 20 | 490 | Obvious | No | Vendor code | **no** | **yes** | ABC East entertainment feed (`The View East`). |
| CBS | `CBS-ENT` | 08-20 | 9,571 | Obvious | No | Vendor code | yes | **yes** | CBS entertainment feed. |
| CBS | `NDSCBS` | 16, 20 | 1,627 | Obvious | No | Vendor code | **no** | **yes** | CBS East feed. |
| CBS | `CBSLAX` | 20 | 2,045 | Obvious | No | Vendor code | **no** | **yes** | CBS West Coast feed. |
| CBS | `CBSLAX-ENT` | 20 | 1,231 | Obvious | No | Vendor code | **no** | **yes** | CBS West Coast entertainment (`The Talk West Coast`). |
| CBS | `NDSCBS-ENT` | 20 | 1,183 | Obvious | No | Vendor code | **no** | **yes** | CBS East entertainment. |
| NBC | `NBC-ENT` | 08-20 | 7,063 | Obvious | No | Vendor code | yes | **yes** | NBC entertainment feed. |
| NBC | `NDSNBC` | 16, 20 | 2,060 | Obvious | No | Vendor code | **no** | **yes** | NBC East feed (`EARLY TODAY East`). |
| NBC | `NBCLAX` | 20 | 3,236 | Obvious | No | Vendor code | **no** | **yes** | NBC West Coast feed. |
| NBC | `NDSNBC-ENT` | 20 | 781 | Obvious | No | Vendor code | **no** | **yes** | NBC East entertainment. |
| FOX | `FOX-ENT` | 08-20 | 6,110 | Obvious | No | Vendor code | yes | **yes** | FOX broadcast entertainment feed. In 2012 it is the **only** code in `FOX 12`, and in 2008/2016/2020 it's almost all of them, so treating `-ENT` as "no" would wipe out FOX. |
| FOX | `NDSFOX` | 20 | 27 | Obvious | No | Vendor code | **no** | **yes** | All 27 are `FOX NEWS SUNDAY`. That show airs on the FOX broadcast network (not Fox News Channel), so the code fits this folder. |

Takeaway: every code in this table is clearly the folder's own network, just a different feed (East, West or entertainment). None of these is a coincidence. The current word-boundary rule only catches the `-ENT` ones and misses about 19,800 `NDS...` / `...LAX` files, almost all of them in 2020.

### 4b. Cable / streaming news channels: FOXNEWS, ABC News, CBS News, NBC News Now, CNN

| Folder | Code | Years | Files | Obvious? | Chance match? | Well known? | Current rule | Suggested | Comment |
|---|---|---|---|---|---|---|---|---|---|
| FOXNEWS | `FNC` | 04-20 | 20,320 | Known abbrev. | No | **Yes, public** | **no** | **yes** | Fox News Channel's standard abbreviation, used by Fox itself and the press. The only code in `FOXNEWS 08`-`20`. Without an alias, FOXNEWS gets almost zero "yes" for every year. |
| FOXNEWS | `FOXN` | 04 | 3,573 | Obvious | No | Fairly (ticker-style) | **no** | **yes** | Shortened "FOX N(ews)". Only used in 2004, then replaced by `FNC`. Careful: it contains `FOX`, so a substring rule would also call it "FOX". It's the cable channel, not the broadcast network. |
| ABC News | `ABCN` | 20 | 11,822 | Obvious | Low | Vendor code | **no** | **yes** | ABC News Live (the streaming channel). Line 2 confirms it (`ABC NEWS LIVE 0130 AM`). Note that `ABCN` starts with `ABC`, so a substring rule for the `ABC` folder would also match it. Not a problem here because `ABCN` never shows up in `ABC` folders. |
| CBS News | `CBSN` | 16, 20 | 6,816 | Obvious | Low | **Yes, public** | **no** | **yes** | CBSN was the official brand name of CBS's streaming news channel (2014-2021). Clear alias. |
| NBC News Now | `NBCNN` | 20 | 7,386 | Obvious | Low | Vendor code | **no** | **yes** | Initials of "NBC News Now". |
| CNN | `NDSCNN` | 20 | 1 | Obvious | No | Vendor code | **no** | **yes** | One file (`OUTFRONT WITH ERIN BURNETT`, ET). Same `NDS` pattern. Too rare to matter. |

Takeaway: `FNC` and `CBSN` are the strongest aliases in the dataset because they're the networks' own public names. `ABCN`, `NBCNN` and `FOXN` are vendor shorthand, but there's no doubt what they mean. With a literal-only rule, `FOXNEWS`, `ABC News`, `CBS News` and `NBC News Now` would show close to **0%** "has station name", which doesn't reflect the files.

### 4c. PBS

The PBS folders hold feeds from several regional PBS member stations. The suffixes look like station or city tags, but none are documented in the data. The guesses below are based on the programs and time zones in the file names.

| Folder | Code | Years | Files | Obvious? | Chance match? | Well known? | Current rule | Suggested | Comment |
|---|---|---|---|---|---|---|---|---|---|
| PBS | `PBS-CH` | 12 | 559 | Obvious | No | Vendor code | yes | **yes** | All `PBS PRIMETIME`, all stamped `MT` (Mountain time). We don't know which station `CH` is. |
| PBS | `PBS-DA` | 12 | 306 | Obvious | No | Vendor code | yes | **yes** | National PBS shows (`CHARLIE ROSE`, `NEWSHOUR`, `WASHINGTON WEEK`), stamped CT. `DA` could be Dallas, but that's a guess. |
| PBS | `PBS-RA` | 12 | 105 | Obvious | No | Vendor code | yes | **yes** | All `NIGHTLY BUSINESS REPORT`. Unknown station. |
| PBS | `PBS-OM` | 12 | 100 | Obvious | No | Vendor code | yes | **yes** | All `TAVIS SMILEY`. `OM` could be Omaha (Nebraska), but that's a guess. |
| PBS | `PBS-MC` | 12 | 54 | Obvious | No | Vendor code | yes | **yes** | All `NEWSHOUR`. Unknown station. |
| PBS | `PBS-DM` | 12, 16 | 53 | Obvious | No | Vendor code | yes | **yes** | `MARKET TO MARKET` and `IOWA PRESS`, both Iowa PBS shows, so `DM` is almost certainly **Des Moines**. |
| PBS | `PBSOM2` | 16 | 797 | Obvious | No | Vendor code | **no** | **yes** | Program names are just time slots (`PBSOM2 5PM DAILY`). Probably the same `OM` station, second channel. Missed by the current rule because there's no separator. |
| PBS | `PBS-WQPT` | 16, 20 | 665 | Obvious | No | **Yes, public** | yes | **yes** | WQPT is a real PBS station's call sign (Quad Cities, Moline IL). It carries `CHICAGO TONIGHT` and `CHARLIE ROSE`. The best-documented PBS variant. |
| PBS | `PBSLAX` | 20 | 1,046 | Obvious | No | Vendor code | **no** | **yes** | `THE PBS NEWSHOUR (WEST COAST)`. Same `LAX` pattern as the networks. |

Takeaway: every PBS code obviously says "PBS". The question is only whether these regional member stations count as "PBS" for the study. Since the folder is just `PBS`, I'd say yes.

### 4d. Local stations

| Folder | Code | Years | Files | Obvious? | Chance match? | Well known? | Current rule | Suggested | Comment |
|---|---|---|---|---|---|---|---|---|---|
| Kgan | `KGAN` | 08, 16 | 1,143 | Obvious | No | Yes, public (call sign) | yes | **yes** | Only the capitalization differs from the folder. Case-insensitive matching already handles it. Not really an alias. |
| WCCO | `WCCO-AM` | 20 | 23 | Obvious | **Same name, different outlet** | Yes, public (call sign) | yes | **ask** | WCCO **radio** 830 AM (`MORNING NEWS WITH DAVE LEE`). Same call letters and shared history with WCCO-TV, but it's a radio station, and since 2017 it has a different owner (Entercom/Audacy) from the TV station (CBS). The current rule counts it as "yes" just because the letters match. |
| WCCO | `CBSNMIN` | 20 | 95 | **Needs context** | No | Fairly (brand) | no | **ask** | "CBSN Minnesota", WCCO-TV's own streaming news channel (line 2: `CBSN MINNESOTA 01:00 AM`). Shares no letters with `WCCO`, so no string rule will ever match it. Only an alias table could, and only if you want streaming spin-offs to count. Section 1 currently marks it **DIFFERENT station**. |

### 4e. Look-alikes: shared letters or same company, but a different channel

None of these should count as the folder's station. They matter because a looser rule (substring, or "same company") would wrongly count them as "yes".

| Code | Where it appears | Files | Looks like | Coincidence or related? | Comment |
|---|---|---|---|---|---|
| `MSNBC` | `NBC 04` | 111 | `NBC` | **Related, not coincidence** | MSNBC was started by Microsoft + NBC, so the letters really mean NBC. But it's a separate cable channel, not the NBC network. A substring rule would wrongly count these 111 files as "yes". The word rule correctly says no. |
| `CNBC`, `CNBCWORLD` | `CNN 04`, `FOX 16`, `CNN 20` | 305 / 44 / 226 | `NBC` (substring), `CNN` (looks similar) | **Partly coincidence** | CNBC is NBC-owned, so the `NBC` inside it isn't random. Next to `CNN` it's pure coincidence: they share only `CN`. A `CNN` substring rule does **not** match `CNBC`, and these never appear in NBC folders, so there's no effect on counts right now. |
| `KSTC` | `KARE 12`, `KMSP 12`, `KSTP 20`, `WCCO 20` | 7 | `KSTP` | **Related, not coincidence** | KSTC-TV (channel 45) is a sister station of KSTP, owned by the same company (Hubbard). The call letters are deliberately similar. It's a different station, and no rule here would match it to `KSTP` anyway (`KSTC` ≠ `KSTP`). |
| `KSTP-AM` | `WCCO 20` | 11 | `KSTP` | Same name, different outlet | KSTP radio. Not in a KSTP folder so it doesn't affect counts. If it were, the word rule would count it the same way it counts `WCCO-AM`. |
| `NBA-ENT` | `NBC 20` | 96 | `NBC-ENT` | **Coincidence** (one letter off) | Checked: it's **NBA TV**, not a typo. Just happens to look like `NBC-ENT`. Should be "no" / misfiled. |
| `WHBF` | `KARE 04/08/12/20` | 19 | (other KARE folders) | Unrelated | CBS 4 in the **Quad Cities** (Rock Island IL), not a Twin Cities station (`CBS 4 THIS MORNING`, `LOCAL 4 NEWS`). Clearly misfiled. |
| `FNC`, `FBN` | `FOX 16`, `FOX 20` | 21 / 35 | `FOX` | Related (same company) | Fox News Channel and Fox Business Network: same parent company as FOX broadcast, but different channels. Watch out: `FNC` is an alias for `FOXNEWS`, so the alias table has to be **per folder**. `FNC` = yes in `FOXNEWS`, no in `FOX`. |
| `CNNI`, `CNNE` | `FOX 16` | 20 / 15 | `CNN` | Related (CNN family) | CNN International and CNN en Español. Would be reasonable `CNN` variants if they turned up in a CNN folder, but they're only in the `FOX 16` grab bag. |
| `HLN` | `MSNBC 04` | 523 | none | Unrelated | CNN's Headline News. Shares no letters with MSNBC. Just misfiled. |
| `ABC-ENT`, `ABCLAX`, `NDSABC-ENT` | `ABC News 16`, `ABC News 20` | 14 / 16+14+2 | `ABC News` | Related (parent network) | The ABC broadcast network inside the ABC News streaming folder. Same company, different channel. With an alias table, `ABC-ENT` must not be an alias for `ABC News`. |
| `CBS-ENT` | `CBS News 16` | 58 | `CBS News` | Related (parent network) | Same situation for CBS. |
| `NBC-ENT` | `NBC News Now 16` | 30 | `NBC News Now` | Related (parent network) | Same situation for NBC. |

### 4f. Summary: what each matching rule would do

| Rule | Catches | Misses / gets wrong |
|---|---|---|
| **Exact only** | Plain codes (`ABC`, `KSTP`, ...) and `KGAN` | Every alias and variant above. FOXNEWS, ABC News, CBS News and NBC News Now drop to ~0%. FOX drops to ~0% in 2012. |
| **Word match** (current prototype) | Exact + all `-ENT` codes + `PBS-xx` + `PBS-WQPT` + `WCCO-AM` | `NDS...`, `...LAX`, `PBSOM2`, `FNC`, `FOXN`, `ABCN`, `CBSN`, `NBCNN`, `NDSCNN`: about **71,600 files** that clearly belong to their folder's station. |
| **Substring** | All of the above plus `NDS...`, `...LAX`, `PBSOM2`, `NDSFOX`, `NDSCNN` | Still misses `FNC`, `ABCN`, `CBSN`, `NBCNN`, which have no substring overlap with the multi-word folder names (`FOXN` contains neither `FOXNEWS` nor `NEWS`). Wrongly counts `MSNBC` in `NBC 04` (111). |
| **Per-folder alias table** (recommended) | Everything in 4a-4d marked **yes** | Needs a decision on the two **ask** rows (`WCCO-AM`, `CBSNMIN`). Must stay per folder so `FNC`/`ABC-ENT` don't leak into `FOX`/`ABC News`. |

Line 2 is not covered here: program names like `FOX 9 NEWS AT 6` (in `KMSP`) or `ABC WORLD NEWS TONIGHT` name a show or network affiliation, not a station header. See Section 2.
