# Playlist artist check

A small, offline Python utility for a frustrating transfer error. A track keeps its title but the artist changes. Compare two text exports without a streaming login, API key or dependencies.

## Check four tracks before importing your own CSVs

Four songs can arrive with the right artists and still play in reverse. Try [mixed-before.csv](practice/mixed-before.csv) and [mixed-after.csv](practice/mixed-after.csv) from this repository. Keep the files as downloaded. A spreadsheet can drop leading zeros.

### Check locally with Python

Download and extract this repository, open a terminal in the extracted folder and run both commands with Python 3.10 or later.

```sh
python check.py practice/mixed-before.csv practice/mixed-after.csv
python check.py practice/mixed-before.csv practice/mixed-after.csv --order
```

The first command prints only the header and exits successfully. Every title and artist pair has a match, including both copies of `0007`. The second prints a header and `reversed,4,4,4,1`. Each file contains four tracks. All four slots differ, starting at position 1.

### Verify a rebuilt list in the browser

Open [our free SetSieve browser trial](https://setsieve.comet-mink-8698.chatgpt.site/demo?utm_source=github) and choose **Add playlists → Mixed CSV practice**. Extract the ZIP or use the same two repository files. Both pairs contain the same fictional records.

1. Choose **before** under **Original files** and **after** under **Destination files**. Leave both **Restore** boxes off. Click **Compare chosen files**. Expect four tracks per side and zero open decisions. Look for **Reversed order** alongside **4/4**. All four positions changed.
2. Choose **Export ZIP** and extract it. Compare the two position columns in `Order.csv` with the table below. The two copies of `0007` are interchangeable. The report pairs them in encounter order.
3. Choose **Add playlists** again. Keep the original **before** on the left. On the right, select the CSV inside **Rebuild** and **then** tick **Restore 1.1.1 export prefixes** on the right only. Compare again. Look for **Relative order preserved** and **4/4** together. The fraction alone counts comparable tracks.

| Original position | Title | Artist | Destination position | Rebuilt position |
| --- | --- | --- | --- | --- |
| 1 | `0007` | A; B | 2 | 1 |
| 2 | `One; "Hi"`<br>`Two` | 北岸 | 3 | 2 |
| 3 | `0007` | A; B | 4 | 3 |
| 4 | `'003` | Band | 1 | 4 |

**Checking by hand?** Read the original as UTF-8 with a BOM and semicolon separators. The destination uses commas, artist first and milliseconds. The line break before `Two` belongs to one title. Count records, not lines. In the raw Rebuild file, `'0007` and `''003` include one protective apostrophe each. Restore removes that extra prefix, leaving the real apostrophe in `'003`.

**Using your own files?** Save your session first. A successful import replaces it. Use one delimiter per file and clear title and artist headers. Only enable Restore for a side made entirely of unedited SetSieve 1.1.1 Retry or Rebuild CSVs. For 1.1 exports, start again from the original lists in the current version. Lost zeros cannot be inferred.

The CLI compares title and artist in two ordinary exports. It ignores timing, album and ISRC, and has no Restore or Rebuild feature. Use SetSieve to check additional metadata and export a rebuilt list. Both tools process files locally and cannot change your account or identify audio. The trial covers one pair of up to 50 tracks per side. The optional US$4.99 one-time offline edition handles up to 200 pairs, 100,000 rows and 25 MB per batch, with 50,000 rows and 8 MB per file.

## Moving a large library to TIDAL?

A count alone can hide substitutions. Keep your source account until you have checked a few playlists. Pick one with live versions, duplicate tracks and a non-English title. Export the same playlist on each service with a title and artist column. Read the flagged rows and listen to uncertain matches. This tool checks text only.

For hundreds of playlists, give each pair a shared base name like `Drive - before.csv` and `Drive - after.csv`. Use the [free SetSieve batch planner](https://setsieve.comet-mink-8698.chatgpt.site/tidal-transfer-check?utm_source=github#planner) to check format and file sizes locally, or replay the fictional example without any files. We maintain both tools.

* 900 lists × 300 songs × 2 sides = 540,000 rows. At 30 KB per file, a batch holds 166 pairs under the 100,000-row limit. Five full batches and one of 70 cover the example.
* The optional US$4.99 desktop edition also limits each batch to 200 pairs and 25 MB, with 8 MB and 50,000 rows per file. The free plan CSV groups file names for manual selection. Keep it private.
* Try one pair up to 50 rows per side in the free browser checker. This Python utility works independently. Neither tool moves songs between accounts or verifies audio.

## Run the example

Download this repository, extract it, then open a terminal in the folder. Use Python 3.10 or later.

```sh
python check.py before.csv after.csv
python -m unittest test_check
```

The example uses fictional data. The original first track, Quiet Harbor, is now credited to Loft Trio in position 2. Brass Kite is missing.

## Seven songs in, seven songs out. What changed?

Try the [original](practice/before.csv) and [transferred](practice/after.csv) lists. Both contain seven fictional entries and no audio.

```sh
python check.py practice/before.csv practice/after.csv --show-candidates
```

| Original position | What to look for |
| --- | --- |
| 1 and 2 | A live take adds 39 seconds. A remaster adds one. The titles changed, so this exact-title checker reports both as missing. Compare the versions manually. |
| 3 | Silver Grove now credits Glade House at position 4. Check the recording before replacing it. |
| 4 and 5 | Only one copy of Folding Map survived. Decide whether you want both. |
| 6 and 7 | Third Bell by Sleet Field already has a match at position 6. For Cedar Bench the remaining candidates are at 5 and 7. Neither is confirmed. |

The optional flag lists each unused candidate once after the ambiguous rows. Blank source positions on candidate rows mean no match was chosen. Keep the original playlist and try any corrections on a copy. If a particular substitution is welcome in one playlist and unwanted in another, review those lists separately.

### Five retries or seven tracks?

Try this for free in the [SetSieve browser trial](https://setsieve.comet-mink-8698.chatgpt.site/demo?utm_source=github). Save any existing session first. Choose **Add playlists**, select [practice/before.csv](practice/before.csv) as Original and [practice/after.csv](practice/after.csv) as Destination, leave Restore off and compare. The browser flags both version changes. For this fictional exercise, aim to reproduce the original list.

| Action | Check in Index.csv | What the ZIP contains |
| --- | --- | --- |
| Choose **Retry original** for Silver Grove only, then **Export ZIP**. | `retry=1`, `open=6`, `rebuild_ready=no` | Retry contains Silver Grove by Hill Quartet. Six decisions remain, so there is no Rebuild file yet. |
| Choose **Retry original** for the four remaining original tracks and **Exclude extra** for both extra Third Bell entries. Export again. | `retry=5`, `open=0`, `rebuild_ready=yes` | Retry contains just the five selected tracks. Rebuild contains all seven in source order, with Folding Map at positions 4 and 5. |

Use Retry to look up replacements **or** Rebuild to start a new test playlist. Combining them would duplicate songs. Check the actual Rebuild rows against the original. In this example, `Order.csv` compares the two initial exports and has only one comparable track. Zero reported differences cannot confirm the final order.

### When does the offline edition save time?

**Stay free** for one pair up to 50 tracks per side, including both exports above. You can run another pair separately. **US$4.99 once** adds offline batch review. We tested two copies of this pair named Blue and Green. One Silver Grove decision put a retry in each list. Selecting the ambiguous Cedar Bench entry in Blue raised its retry count to two while Green stayed at one. Each list gets its own files. Check the occurrence count before applying a shared choice. Run lists separately if you want different decisions for the same mismatch.

Both editions need text exports. Neither can listen to a recording, transfer a song or edit your music account.

## Did the transfer reverse your playlist?

Use stored playlist order for both exports. Six fictional entries, including a repeated track, are provided. The artist check finds no substitutions. Run the order check separately.

```sh
python check.py practice/order-before.csv practice/order-after.csv --order
```

Expect `reversed,6,6,6,1`. Six slots differ and the first difference is at position 1. Swapping identical copies cannot be observed. The CLI compares exact title and artist text after trimming. It ignores album, edition and duration. If the entries or counts differ, it reports `different_entries` and leaves position counts blank. Check your app's sort setting before making changes.

Our [free browser order checker](https://setsieve.comet-mink-8698.chatgpt.site/playlist-order?utm_source=github) also handles partial overlap, distinguishes repeated titles using extra metadata and exports a rebuild file. Keep the original until you have compared a fresh export of the rebuilt playlist. Neither tool changes your account or recovers original dates added.

## Read a two-playlist report

These two CSVs come from the [interactive batch example](https://setsieve.comet-mink-8698.chatgpt.site/playlist-order?utm_source=github). Both playlists use fictional metadata. No login or checkout is needed.

1. Open [Index.csv](practice/Index.csv). Lantern Run is reversed. Signal Hill has two changed slots out of four.
2. Open [Order.csv](practice/Order.csv) and filter the file column to 002-Signal Hill. Original positions 2 and 3 now appear at 3 and 2. Positions 1 and 4 stayed put.
3. Choose **Preview a two-playlist report** in the browser, then **Download example ZIP**. Compare the Rebuild files with the original positions. Identical copies are interchangeable. A partial report covers only comparable tracks.

Free browser users can export the same report for one pair of up to 50 tracks per side. The optional US$4.99 offline edition handles a batch of up to 200 pairs, 50,000 tracks per file and 100,000 rows in total. The CLI here checks one pair independently and does not generate the batch archive.

## Use your own exports

For the CLI, pass the original first. Use two nonempty UTF-8 files with an optional BOM. Each file may use a different separator. Choose one of comma, semicolon, tab or pipe per file.

* Start with one header line. Use distinct, nonempty column names. Remove any `sep=` line. Use exactly one title column (`title`, `track name`, `name`, `song name`) and one artist column (`artist`, `artists`, `artist name(s)`, `artist name`).
* Keep the same number of fields in each record. Wrap fields containing separators, double quotes or line breaks in double quotes. Double each internal quote. Blank lines outside records are skipped. CRLF and CR line endings become LF. Outer whitespace is trimmed.
* On an input error the CLI exits with code 2, explains which side failed on standard error and writes no report to standard output. Fix the export and retry. Save to a **new** path each time. Shell redirection can erase an existing file even when the command fails.

```sh
python check.py original.csv transferred.csv > new-review.csv
```

The default check reserves matching title and artist pairs across the whole list, one occurrence at a time. It normalizes Unicode, case and whitespace, so a line break can match a space. A unique leftover title on each side produces an artist-change flag. Multiple candidates are marked ambiguous. No matching title produces a missing flag. Destination-only additions are outside this report. Use `--order` separately to check counts and exact text after trimming and line-ending conversion.

Check flags by listening before making changes. Artist credit order or punctuation can produce false positives. This check does not compare recordings or find wrong editions by the same artist. Keep personal exports out of public issues.

## Related tool

We also make [SetSieve](https://setsieve.comet-mink-8698.chatgpt.site/?utm_source=github), a browser-based review tool with a free one-pair trial and an optional US$4.99 offline download for batch correction and retry files. The command-line check here works independently and is MIT licensed.
