# Engineering portfolio — Jade Siley-Winditt

Static site (HTML, CSS, a little JavaScript). No build step.

Open `index.html` in a browser, or serve the folder as a GitHub Pages site (project pages under `/<repo>/` work because every asset path is relative).

Default theme is black and champagne gold. To switch to silver and black, add `data-theme="silver"` to the `<html>` tag in `index.html`.

CI (`.github/check_site.py`) checks that every local link, asset and in-page anchor resolves, and that the SVGs are well-formed.
