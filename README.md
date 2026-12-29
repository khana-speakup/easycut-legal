# EasyCutting site

Promo page and privacy policy (Thai + English) for the EasyCutting iPhone app. Plain static files, served by GitHub Pages.

- `index.html`: promo page. Built by `python3 scripts/make-index-page.py`.
- `privacy.html`, `terms.html`: built by `python3 scripts/make-legal-pages.py` from `source/LegalText.swift`, a copy of the app's own `LegalText.swift` (easycut repo, `Packages/EasyCutKit/Sources/EasyCutKit/`). Copy the file over again whenever the app's policy changes, then rebuild.
- The terms page also links to Apple's Standard EULA, https://www.apple.com/legal/internet-services/itunes/dev/stdeula/
- Contact: luckysnap.support@gmail.com (also in the contact section of source/LegalText.swift)
- `assets/`: `style.css` and `lang.js` for every page, `home.css` and `home.js` for the motion on the promo page, `screens/` (real app captures) and `clips/` (sample video stills cropped from them), icons.

Open `index.html` in a browser to preview. Needs Python 3 only to rebuild the pages.
