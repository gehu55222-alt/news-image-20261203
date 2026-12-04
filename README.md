# Sum up 3 December 2026's world news in one image

Entry for the make.fun bounty
[`news-image-20261203`](https://make.fun/bounty/news-image-20261203).

## How it works

- `assets/entry.png` is the entry: a 1024×1024 PNG (about 115 KB).
- `main.py` copies it to `/output/entry.png` with mode 0644. Standard
  library only, no network, so two runs write the same bytes.
- `render.py` draws the image with Pillow and DejaVu fonts. It is run once
  before committing; the grader never runs it.

```bash
python3 main.py      # writes /output/entry.png
python3 render.py    # optional: re-draw assets/entry.png (needs Pillow)
```

## The stories (3 December 2026)

Lead: Oil tanker explodes after hitting a sea mine in the Strait of Hormuz;
Iran's IRGC says it was leaving by a route it calls unauthorised (Reuters).

1. Ukraine: Russian strike on a Kyiv shopping centre kills at least four (BBC, Reuters).
2. Diplomacy: Germany summons Russia's ambassador after its Kyiv embassy is damaged (Reuters).
3. Nepal: nearly 4,000 missing after August's floods confirmed dead; toll 5,366 (BBC).
4. Climate: WMO says this El Niño is the strongest since records began in the 1950s (WMO, BBC).
5. Defence: Denmark to sign a nuclear-deterrence pact with France (Reuters).

Cross-checked against Just Security, *Early Edition: December 3, 2026*:
https://www.justsecurity.org/166729/early-edition-december-3-2026/

## License

MIT, see `LICENSE`.
