# The Daniel Initiative

The Daniel Initiative is a 12-month leadership academy for Capitol Hill staff.

Live site: https://www.danielinitiative.org

The same site is also served at https://frost-slate-olive-dune.grok.me.

This repository is a snapshot of the live public site, captured on 5 December 2026. Page HTML, copy, design, metadata, and structured data are stored as they were served. Same-origin CSS, JavaScript, images, and favicons are saved at the paths the pages request.

The Google Fonts stylesheet was pointed at a local copy, `/fonts/google-fonts.css`, with the font files saved under `fonts/files/`. That is the only URL change. Canonical URLs, Open Graph URLs, and structured data still use the live site address.

## Preview locally

From the repository root:

```bash
python3 serve.py
```

Then open http://127.0.0.1:8080/

`serve.py` serves each captured route at its clean path (for example `/program` and `/blog/daniel-1-17-leading-in-public-life`).
