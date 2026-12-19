# driveser.eu

The website at https://driveser.eu/, published with GitHub Pages.

- `dist/` is the live site. Every push to `main` publishes it (Actions › "Publish site"), usually within a minute.
- Quick text fix: edit the file in `dist/` on github.com and commit; that's all.

- `dist/CNAME` holds the domain; keep it.

## Guide pages

The pages under `dist/guides/` and `dist/de/` (one question each, with FAQ data for search engines and AI assistants), `sitemap.xml` and `robots.txt` are written by `python3 tools/build_guides.py`. Edit the texts in that script, run it, and commit `dist/`.
