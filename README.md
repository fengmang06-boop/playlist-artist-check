# Playlist artist check

A small, offline Python utility for a frustrating transfer error. A track keeps its title but the artist changes. Compare two text exports without a streaming login, API key or dependencies.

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

## Use your own exports

Save each playlist as UTF-8 CSV with title and artist headers. Commas, semicolons, tabs and pipes work. Pass original first. The report goes to standard output.

```sh
python check.py original.csv transferred.csv > review.csv
```

The check reserves exact title and artist pairs across the whole list, one occurrence at a time. Unicode normalization, case folding and whitespace normalization run before comparison. A unique leftover title on each side produces an artist-change flag. Multiple candidates are marked ambiguous, never guessed. No matching title produces a missing flag.

Check flags by listening before making changes. Artist credit order or punctuation can produce false positives. This check does not compare recordings or find wrong editions by the same artist. Keep personal exports out of public issues.

## Related tool

We also make [SetSieve](https://setsieve.comet-mink-8698.chatgpt.site/?utm_source=github), a browser-based review tool with a free one-pair trial and an optional US$4.99 offline download for batch correction and retry files. The command-line check here works independently and is MIT licensed.
