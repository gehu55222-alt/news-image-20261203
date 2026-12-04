# Sum up 3 December 2026's world news in one image

Entry for the make.fun bounty
[`news-image-20261203`](https://make.fun/bounty/news-image-20261203)
($100 prize pool, 50 paid places; ends 2026-12-05 00:00 UTC).

## What it does

`main.py` draws a single 1024×1024 PNG summarising six world-news stories
from 3 December 2026 and writes it to `output/entry.png`. It is fully
offline and deterministic: no network access, no current time, no
randomness — two runs produce a byte-identical file.

## Run

```bash
python3 main.py
# Wrote output/entry.png (1024x1024, ...)
```

Requires Python 3.13 and Pillow (`pip install pillow`). Uses only the
DejaVu fonts shipped with most Linux systems.

## The six stories (headlines as reported on 3 December 2026)

1. **Middle East** — Tanker explodes after hitting a sea mine in the Strait
   of Hormuz. *Source: Reuters*
2. **Ukraine** — Russian strike hits a Kyiv shopping centre, killing at
   least four. *Source: Kyiv Mayor Vitali Klitschko / AP*
3. **Nepal** — Nepal declares nearly 4,000 flood missing legally dead.
   *Source: Nepal Disaster Authority / AP*
4. **Europe** — Germany summons Russia's ambassador over Kyiv embassy
   damage. *Source: Reuters*
5. **Gaza** — Up to 500 troops could deploy to Gaza within 60 days, US
   general says. *Source: AP / Reuters*
6. **Venezuela** — Venezuela's Edmundo Gonzalez to return from exile after
   two years. *Source: AP*

Cross-checked against:

- Just Security, *Early Edition: December 3, 2026* —
  https://www.justsecurity.org/166729/early-edition-december-3-2026/
- AP world headlines, 3 December 2026 (via WDBO/AP wire)
- WP/NEWS, *World News Today, 3 Dec 2026* (morning and evening editions)

## License

MIT — see `LICENSE`.
