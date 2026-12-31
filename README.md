# Playlist artist check

A small, offline Python utility for a frustrating transfer error. A track keeps its title but the artist changes. Compare two text exports without a streaming login, API key or dependencies.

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

To compare the same files in a browser, open the [free SetSieve trial](https://setsieve.comet-mink-8698.chatgpt.site/demo?utm_source=github) and import the two practice files. It flags the live and remastered titles for review. The unresolved Third Bell appears as one missing entry and two extras. Neither tool writes to your music account.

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

Save each playlist as UTF-8 CSV with title and artist headers. Commas, semicolons, tabs and pipes work. Pass original first. The report goes to standard output.

```sh
python check.py original.csv transferred.csv > review.csv
```

The check reserves exact title and artist pairs across the whole list, one occurrence at a time. Unicode normalization, case folding and whitespace normalization run before comparison. A unique leftover title on each side produces an artist-change flag. Multiple candidates are marked ambiguous, never guessed. No matching title produces a missing flag.

Check flags by listening before making changes. Artist credit order or punctuation can produce false positives. This check does not compare recordings or find wrong editions by the same artist. Keep personal exports out of public issues.

## Related tool

We also make [SetSieve](https://setsieve.comet-mink-8698.chatgpt.site/?utm_source=github), a browser-based review tool with a free one-pair trial and an optional US$4.99 offline download for batch correction and retry files. The command-line check here works independently and is MIT licensed.
