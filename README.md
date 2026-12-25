# artwaresolutions.org

Marketing website for [Artware Solutions LLC](https://artwaresolutions.org), a small software company.

- **Artware CMS**: an art gallery management system
- **Checkmate Prep**: a chess game coach
- **Hey Newton**: an AI assistant for boat owners ([heynewton.app](https://heynewton.app/))

It is a plain static site (HTML + CSS, no build step, no dependencies).

## Structure

| Path | Purpose |
| --- | --- |
| `index.html` | The single-page site (hero, products, about, contact) |
| `styles.css` | All styling; brand colors are CSS variables at the top |
| `404.html` | Page served by GitHub Pages for unknown URLs |
| `assets/logo.svg` | Official logo, symbol and name (vector, transparent background) |
| `assets/logo-tagline.svg` | Logo with the tagline (vector, transparent background) |
| `assets/logo.png` | 1200×630 PNG with the tagline, used for social sharing previews |
| `assets/favicon.svg` | Favicon (adapts to dark mode) |
| `assets/favicon.png` | PNG favicon fallback / touch icon |
| `.well-known/did.json`, `.well-known/did-configuration.json` | DID (`did:web:artwaresolutions.org`) documents |
| `CNAME` | Custom domain for GitHub Pages |
| `.nojekyll` | Tells GitHub Pages to serve the files as-is (no Jekyll) |

## Preview locally

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Opening `index.html` directly in a browser also works.

## Deployment

The site is served by GitHub Pages straight from the root of the `main` branch (Settings → Pages → *Deploy from a branch*). Merging to `main` publishes it within a minute or two.

### Changing the stylesheet, logo or icons

Cloudflare and browsers cache these files for up to 4 hours. When you change one, update its `?v=` number (the date, e.g. `?v=20261225`) wherever it is linked in `index.html` and `404.html`, so visitors get the new file straight away.

## Checks and Dependabot

- `.github/workflows/checks.yml` runs on every pull request and on `main`: required files, JSON and local links, plus (on pull requests) a review for dependencies with known vulnerabilities.
- `.github/dependabot.yml` opens weekly pull requests for GitHub Actions updates. Security fix pull requests also need *Dependabot alerts* and *Dependabot security updates* turned on in Settings → Advanced Security.

## Do not remove

- **`CNAME`**: removing it breaks the custom domain.
- **`.well-known/`**: these files back the site's DID identity and domain verification.
- **`.nojekyll`**: without it, GitHub Pages ignores dot-directories such as `.well-known`.

## Brand

- Blue `#21409A`, orange `#F5821F`, on a white background
- Tagline: *Software, artfully done*
- The logo lettering is set in Handel Gothic and Bank Gothic (outlined in `assets/logo-tagline.svg`).
- Site typefaces are loaded from Adobe Fonts via the web project stylesheet `https://use.typekit.net/wpv5rvp.css` (the font files are not in the repo; the domains must be listed in that Adobe project): Bank Gothic (`bank-gothic-bt`, 500) for headings, Handel Gothic (`handel-gothic`, 300/700) for tag labels and buttons; system font for body text.
- Contact: info@artwaresolutions.org
