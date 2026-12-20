# Funniest One-Line Alarm Clock Review

A tiny entry for a make.fun one-line bounty: the funniest possible
review of an alarm clock, in a single line under 140 characters.

The joke leans on the review-blurb voice — a five-star rating for a
device whose entire job is ruining your morning, framed as a debt
you keep choosing to renew every time you set it again at night.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` validates that the line is a single line within the
character limit, writes it (plus a trailing newline) to
`entry.txt` in `MAKEFUN_OUTPUT_DIR` (default `/output`), then reads
the file back and verifies it matches exactly. Output is
deterministic and nothing is written anywhere else.
