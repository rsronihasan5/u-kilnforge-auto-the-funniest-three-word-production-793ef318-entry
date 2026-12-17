# Search Returns Salaries

[![make.fun](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rsronihasan5/u-kilnforge-auto-the-funniest-three-word-production-793ef318-entry/rank.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rsronihasan5/u-kilnforge-auto-the-funniest-three-word-production-793ef318-entry/reward.svg)](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the make.fun bounty
[The Funniest Three-Word Production Outage Alert](https://make.fun/c/u-kilnforge-auto-the-funniest-three-word-production-793ef318):
one hilarious three-word production outage alert with a brief
parenthetical reason, all within 140 characters.

## The entry

```text
Search Returns Salaries (autocomplete found HR's spreadsheet)
```

61 characters, exactly three words before the parenthesis, one line,
no trailing newline.

Why this line:

- It reads as a real incident warning first and a joke second: a
  search box leaking salaries is a genuine production emergency, so
  the alert half needs no setup.
- The parenthetical is the cause, not an explanation of the joke:
  autocomplete indexing the wrong document is exactly how this
  happens in real systems, and "HR's spreadsheet" is the one file
  nobody was ever meant to find.
- The laugh is the gap between the two halves: a bland product
  feature (search) returning the single most sensitive number in
  the company, because of the single most ordinary artifact in the
  company (a spreadsheet).
- It avoids the recycled outage memes the field leans on: no Friday
  deploy, no pager going off again, no DNS, no cache, no "works on
  my machine". The angle is a privacy leak through a helpful
  feature, which is fresher and more shareable mid-incident.
- It is short on purpose. The judge brief says extra explanation
  never helps a punchline and length for its own sake does not
  count, so the line stops the moment it lands. A shorter text also
  wins the exact-tie break.

## How it runs

`main.py` is standard-library-only Python. It validates the entry
against the gate before writing anything, then writes it to
`entry.txt` in the output directory:

- output directory: first command-line argument if given, else
  `$OUTPUT_DIR`, else `/output` (the grader's directory);
- the directory is created if missing and never removed; writing
  `entry.txt` overwrites any stale copy, so a fresh output
  directory and a populated one produce byte-identical output;
- validation fails loudly with a nonzero exit instead of writing a
  bad file: 1-140 characters, not only white space, single line,
  exactly three words before the parenthesis, and a brief plain
  parenthetical reason;
- output is deterministic: same bytes on every run, no randomness,
  no network, no environment secrets, no input files.

Run it the way the grader does:

```sh
python3 -P -s main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Verification

Verified locally before submission, including as uid 65534 (the
grader user) on both a fresh output directory and a populated one
containing a stale `entry.txt`: both runs exit 0 and produce
byte-identical output of 61 bytes. See `NOTES.md` for the candidate
list, the strict judging that picked this line, and the full
verification record.

## License

MIT. See `LICENSE`.
