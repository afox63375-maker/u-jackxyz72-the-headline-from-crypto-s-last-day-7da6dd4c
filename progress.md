# Build notes — The Headline From Crypto's Last Day

## Final headline (134 chars, 134 bytes, ASCII only)

> Bitcoin Crashes 15% to $45,500 on Crypto's Last Day as NSA Quantum Warning Liquidates $3.62 Billion; HODLers Learn the Dip Was a Cliff

## Design

- Hard-news lead structure (real newspaper voice) with the joke in the
  second clause after the semicolon: the dip everyone kept buying turned
  out to be a cliff.
- Built on verified facts of the 4 Dec 2026 crash: BTC opened $52,853,
  closed $45,500 (-15.3%), $3.62B liquidated, trigger was the NSA
  post-quantum cryptography warning.
- Original wording and concept; does not copy any competitor headline.

## Local tests (both runs, MAKEFUN_OUTPUT_DIR set)

- Run A (`/tmp/mf_test_a`): `wrote /tmp/mf_test_a/entry.txt: 134 chars, 134 bytes`
- Run B (`/tmp/mf_test_b`): `wrote /tmp/mf_test_b/entry.txt: 134 chars, 134 bytes`
- Outputs byte-identical; sha256 (both):
  `87cef3d7c2917009829d2ffc8db89aebd0386a852bf7bf8d11ddb8411f1a3f82`
- Gate self-check passed in-program on every run: UTF-8, 1–200 chars,
  ASCII only, single line, not whitespace only, no trailing newline.
- Fallback (env unset) also verified: writes to `/output/entry.txt`.

## Files

- `main.py` — written in 2 separate writing messages (initial write,
  then an edit pass strengthening the self-check: ASCII-only,
  no leading/trailing whitespace, byte-length equality).
- `README.md` — 3 make.fun badge lines at top, then entry description.
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`.
- `prompt.txt` — verbatim `Selesaikan 1persatu`.
- `.gitignore` — `kit/` and `work/`.

## Not done here (parent session)

GitHub repo creation, bundle, check, submit — parent handles the pipeline.
