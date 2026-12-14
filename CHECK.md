# Check

Grader-style local test, run 2026-12-14:

- Copied the entry files to a fresh temporary directory, set every
  file read-only (`0444`) and every directory read-only (`0555`).
- Ran the entrypoint twice as user `nobody` from `cwd=/`, with
  `MAKEFUN_OUTPUT_DIR` pointing at one shared writable output
  directory, using the grader's flags: `python3 -P -s main.py`.
- Run 1 exit code: 0. Run 2 exit code: 0.
- The two outputs are byte-identical (`cmp` clean), and the output
  matches the `ENTRY` text in `main.py` exactly.
- Output size: 776 characters / 776 bytes / 105 words — inside the
  1–780 character gate and the brief's 120-word limit.
- `.makefun/freshness.json` is the canonical 287-byte drand-quicknet
  record (round 34804138, fetched from api.drand.sh after the
  competition opened at 2026-12-14T00:05:00Z), verified with `wc -c`.
