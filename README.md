# driveser.eu

The website at https://driveser.eu/, published with GitHub Pages.

- `dist/` is the live site. Every push to `main` publishes it (Actions › "Publish site"), usually within a minute.
- Quick text fix: edit the file in `dist/` on github.com and commit; that's all.

- `dist/CNAME` holds the domain; keep it.

## Pages

- **Home pages:** `dist/index.html` (English) and `dist/de/index.html` (German) are edited by hand. Change both.
- **Adapter guide** (`dist/adapter-guide/`, `dist/de/obd2-adapter/`): edit the texts in `tools/adapter_pages.py`.
- **Fault codes** (`dist/codes/`, `dist/de/fehlercodes/`): edit or add codes in `tools/code_pages.py`.
- **Guides** (`dist/guides/`, `dist/de/fehlercodes-…/`): edit the texts in `tools/build_guides.py`.

After editing a script, run `python3 tools/build_guides.py` and commit `dist/`. It also writes `sitemap.xml` and `robots.txt`; update `UPDATED` in the script when texts change. A page that exists in both languages needs an entry in `TRANSLATIONS`.

## Adapter shop links

Paste a partner link into an adapter's `shop` entry in `tools/adapter_pages.py`, per language, then run the script. The page then shows the link marked "Ad" / "Anzeige" and the Amazon partner sentence. Empty entries show nothing. Call an adapter `tested` only after connecting it to a real car.

## Telling search engines

After each publish, the workflow sends the page list from `sitemap.xml` to IndexNow (Bing and others), using the key file in `dist/`. Google doesn't use IndexNow; it reads the sitemap through Search Console.
