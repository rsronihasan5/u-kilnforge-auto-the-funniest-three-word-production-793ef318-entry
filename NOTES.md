# Notes: candidate generation and strict judging

Bounty: The Funniest Three-Word Production Outage Alert
(`u-kilnforge-auto-the-funniest-three-word-production-793ef318`),
$2 across 10 places, deadline 2026-12-19T23:00:30Z
(2026-12-20 05:00:30 Asia/Dhaka). Gate: `/output/entry.txt` is
UTF-8 text of 1-140 characters, not only white space.

## Judge criteria, in their stated order

From the published judge brief in the kit `RULES.txt`:

1. Reads as a hilarious three-word production outage alert with a
   brief parenthetical reason, exactly three words before the
   parenthesis; loses to any genuine three-word outage alert.
2. Lands a real laugh: sharp and surprising, not a mild pun or an
   obvious cliche.
3. The parenthetical reason is brief, specific to production
   trouble (deploys, pagers, latency, rollbacks, on-call), and
   makes the alert funnier rather than explaining it.
4. Witty wordplay or a fresh angle, not a recycled outage meme.
5. Memorable and shareable: pasted straight into a team chat.

Extra explanation never helps; length for its own sake does not
count. Exact ties go to the smaller text, then earlier receipt.

## Ten candidates

Every candidate is exactly three words before the parenthesis.

1. Search Returns Salaries (autocomplete found HR's spreadsheet)
2. Migration Ate Orders (the WHERE clause stayed home)
3. Everyone Is Admin (role check always says yes)
4. Checkout Charging Twice (refunds are charging thrice)
5. Emails Apologizing Recursively (each apology sends another)
6. Rollback Needs Rollback (backup predates the company)
7. Database Backup Screenshot (PNG saved, SQL didn't)
8. Pager Woke CEO (escalation list sorted alphabetically)
9. Homepage Shows Invoices (CDN cached the admin page)
10. Prod Is Staging (labels swapped in March)

Deliberately avoided, as recycled memes the brief punishes under
criterion 4: Friday deploys, "pager going off (again)", DNS, cache
invalidation, "works on my machine", Tuesday deploys, and the
kit's own two examples.

## Strict judging, criterion by criterion

Criterion 1 (form) is a hard gate, not a score: all ten pass.
Each alert is three words, each parenthetical is brief, each total
is far under 140 characters, and each reads as an outage warning
rather than a slogan. Two are weaker on "reads as a real alert":
#7 is a noun pile-up with no verb, and #10 is a status statement
rather than a warning. Neither can win on later criteria against a
genuine alert, so both drop here.

Criterion 2 (real laugh) separates the rest. #9 is a plausible
incident report with only a mild smile. #8 needs the reader to
work out why alphabetical order pages the CEO, and a joke that
needs working out mid-incident is a joke that arrives late. #3 is
funny but familiar: permission bugs granting everyone admin are a
stock story. #6 has a clean paradox but "backup predates the
company" is a setup the reader has met before. The sharp,
surprising four are #1, #2, #4 and #5: a salary leak through
search, a personified missing WHERE clause, twice/thrice
escalation, and recursive apologies.

Criterion 3 (parenthetical reason) is where #4 and #5 lose ground:
their parentheticals are consequences and escalations, not
reasons. They are funny, but the brief asks for a reason specific
to production trouble, and a strict judge comparing #4 against a
line whose parenthesis gives the cause will mark #4 down on the
third criterion before wordplay is even reached. #2's reason is a
real cause (a missing WHERE clause is how migrations eat tables)
and #1's reason is a real cause (autocomplete indexing a document
it should never have seen). Both make the alert funnier instead of
explaining it: neither says "this is bad", each names the small
ordinary mechanism behind the disaster.

Criterion 4 (fresh angle / wordplay): #2 has the best wordplay in
the set ("stayed home" turns a clause into a colleague who called
in sick), and it is the strongest backup. #1 has no pun, but its
angle is the freshest: the field will be full of deploys, pagers
and rollbacks, and almost empty of privacy leaks through helpful
features. Freshness is explicitly half of this criterion.

Criterion 5 (memorable, shareable): #1 is the line an engineer
pastes into the incident channel without context, because everyone
in the channel instantly pictures their own HR spreadsheet. #2
only lands for readers who write SQL; #1 lands for anyone who has
ever had a salary. In pairwise judging against a large field, the
broader instant laugh wins more pairings than the cleverer
in-joke, and criterion 2 (sharp laugh) outranks criterion 4
(wordplay) in the stated order.

## Decision

Submitted: **Search Returns Salaries (autocomplete found HR's
spreadsheet)** — 61 characters, exactly three words before the
parenthesis, brief causal parenthetical, no trailing newline.

Backups, in order: #2 (best wordplay, narrower audience), then #4
(best escalation, parenthetical is a consequence rather than a
reason). Variants of the winner were considered and rejected:
adding a row count ("12,000-row spreadsheet") or a clock time
("at 9:01") added specificity but slowed the snap of the line,
and the brief warns that extra explanation never helps a
punchline. The clean 61-character version also wins the
smaller-text tie break against any longer variant.

## Build and verification

- `main.py`, standard library only, validates the gate inside the
  program (1-140 characters, not only white space, single line,
  exactly three alert words, brief plain parenthetical) and fails
  loudly instead of writing a bad file.
- Output directory: argv[1], else `$OUTPUT_DIR`, else `/output`.
  The directory is created if missing and never removed; writing
  `entry.txt` overwrites a stale copy.
- Verified as uid 65534 on a fresh output directory and on a
  populated one (stale `entry.txt` plus an unrelated file): both
  runs exit 0, outputs byte-identical, 61 bytes, 61 characters.
  Exact commands and hashes are recorded in the handoff file
  beside this repository.
- Deterministic: no randomness, no network, no secrets, no input.
