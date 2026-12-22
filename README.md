# Keteppy & Co.

Website and logo files for Keteppy & Co., an online shop for the Philippines selling perfumes, ready-to-wear clothes and other finds.

The shop is not open yet. The items on the page are samples, and ordering and payment are not set up.

GitHub Pages does not allow online shops ([its rules](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)), so ordering and payment must run on another service.

## What is here

- `index.html` is the store page. It stays in the main folder so GitHub Pages can show it at https://pssq-sport.github.io/keteppy-and-co/ once Pages is turned on.
- `.nojekyll` tells GitHub Pages to show the files exactly as they are.
- `website/build.py` makes that page. Change this file, not `index.html`.
- `logo/logo-aqua-black-pink.png` and `.svg` are the current logo, in aqua `#5CE1E0`, black `#111111` and pink `#FF3D94`.
- The other pictures in `logo/` are the earlier yellow and red version.
- `logo/Shrikhand-Regular.ttf` is the logo's font. Its licence is in `logo/OFL.txt`.

## Rebuild the page

Needs Python 3 only:

```sh
python3 website/build.py logo/logo-aqua-black-pink.svg index.html
```

## Redraw the logo

This makes the SVG files, not the PNG ones:

```sh
pip install fonttools uharfbuzz
python3 logo/make-aqua-pink.py logo/Shrikhand-Regular.ttf logo
python3 logo/make-flower-logo.py logo/Shrikhand-Regular.ttf logo
```
