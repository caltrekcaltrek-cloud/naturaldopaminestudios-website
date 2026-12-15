# NaturalDopamineStudios website

Static site for NaturalDopamineStudios, hosted on GitHub Pages. No build step: edit the files and push to `main`.

| Path | What it is |
| --- | --- |
| `index.html` | Landing page and the game cards |
| `support.html` | Support email and FAQ (use as the store support URL) |
| `privacy.html` | Privacy hub linking each game's policy |
| `<game>/privacy/` (laneguard, empirestreet, lanternjunction, beeline, groveblocks) | Each game's full privacy policy |
| `terms.html` | Terms of use |
| `app-ads.txt` | AdMob seller file. Must stay at the site root |
| `styles.css` | All styling |
| `assets/` | Studio logo and game icons |
| `CNAME` | Custom domain for GitHub Pages: naturaldopaminestudios.com |
| `tools/build.py` | Regenerates the main pages: `python3 tools/build.py .` from the repo root. Set `live=True` on a game once it is public on Google Play |
