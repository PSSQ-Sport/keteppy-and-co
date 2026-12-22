# Keteppy & Co.

Website and logo files for Keteppy & Co., an online shop for the Philippines selling perfumes, ready-to-wear clothes and other finds.

**This is a preview.** The items, prices and delivery fee are samples. No order is sent and no payment is taken.

## What is here

- `site/index.html` is the page customers see, with ordering. Open it in any browser.
- `website/build.py` makes the store page, `website/store-page.html`.
- `website/add-ordering.py` adds the basket and ordering steps to it and makes `site/index.html`.
- `website/shop.json` has the shop's WhatsApp number (country code first, digits only), Messenger name and social media links. Empty ones show as not connected yet.
- `netlify.toml` tells Netlify, the web host, to show only the `site` folder.
- `logo/logo-aqua-black-pink.png` and `.svg` are the current logo, in aqua `#5CE1E0`, black `#111111` and pink `#FF3D94`.
- The other pictures in `logo/` are the earlier yellow and red version.
- `logo/Shrikhand-Regular.ttf` is the logo's font. Its licence is in `logo/OFL.txt`.

## Rebuild the page

Change the two scripts, not the `.html` files. Needs Python 3 only:

```sh
python3 website/build.py logo/logo-aqua-black-pink.svg website/store-page.html
python3 website/add-ordering.py website/store-page.html site/index.html
```

## Customer link

Once Netlify is connected to this repository, it updates the customer link whenever `main` changes. GitHub's own free pages are not used, because [their rules](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) don't allow online shops.

## Redraw the logo

This makes the SVG files, not the PNG ones:

```sh
pip install fonttools uharfbuzz
python3 logo/make-aqua-pink.py logo/Shrikhand-Regular.ttf logo
python3 logo/make-flower-logo.py logo/Shrikhand-Regular.ttf logo
```
