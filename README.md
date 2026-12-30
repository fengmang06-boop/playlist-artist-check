# Playlist artist check

A small, offline Python utility for a frustrating transfer error. A track keeps its title but the artist changes. Compare two text exports without a streaming login, API key or dependencies.

## Run the example

Download this repository, extract it, then open a terminal in the folder. Use Python 3.10 or later.

```sh
python check.py before.csv after.csv
python -m unittest test_check
```

The example uses fictional data. The original first track, Quiet Harbor, is now credited to Loft Trio in position 2. Brass Kite is missing.

## Use your own exports

Save each playlist as UTF-8 CSV with title and artist headers. Commas, semicolons, tabs and pipes work. Pass original first. The report goes to standard output.

```sh
python check.py original.csv transferred.csv > review.csv
```

The check reserves exact title and artist pairs across the whole list, one occurrence at a time. Unicode normalization, case folding and whitespace normalization run before comparison. A unique leftover title on each side produces an artist-change flag. Multiple candidates are marked ambiguous, never guessed. No matching title produces a missing flag.

Check flags by listening before making changes. Artist credit order or punctuation can produce false positives. This check does not compare recordings or find wrong editions by the same artist. Keep personal exports out of public issues.

## Related tool

We also make [SetSieve](https://setsieve.comet-mink-8698.chatgpt.site/?utm_source=github), a browser-based review tool with a free one-pair trial and an optional US$4.99 offline download for batch correction and retry files. The command-line check here works independently and is MIT licensed.
