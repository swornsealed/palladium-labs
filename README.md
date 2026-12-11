# Palladium Labs: corporate website and brand system

The corporate brand system and website for **Palladium Labs Pty Ltd**.
Read [`BRAND.md`](BRAND.md) before any design or branding decision.

This directory is self-contained and separate from the Sworn & Sealed site in
`/docs` and from its automation. Nothing here affects swornandsealed.com.

```
palladium-labs/
  BRAND.md               permanent brand standards
  CLAUDE.md              instructions for future development sessions
  assets/
    brand/               supplied artwork + design tokens (see assets/brand/README.md)
      logo-dark|light|transparent-dark|transparent-light|mono-black|mono-white .svg/.png
      icon-dark|light|mono-black|mono-white .svg/.png
      icon-16 ... icon-1024.png   favicon.ico   windows-icon.ico
      brand-tokens.json  single source of truth for the design system
      brand-tokens.css   generated CSS variables (--pl-*)
    references/          owner's selected raster concepts (comparison only)
    brand-package/       original brand package docs, verbatim
    fonts/               self-hosted OFL fonts
    snippets/            snippets for product teams (endorsement)
  src/
    build.py             static site generator (Python 3 stdlib, no dependencies)
    check_contrast.py    WCAG contrast check for token pairings
    site.json            company facts (empty = unknown; never guess)
    products.json        product registry (add a product → page generated)
    pages/*.html         page bodies with JSON front matter
    styles/main.css      component styles (tokens only, no raw colours)
    scripts/nav.js       mobile nav (progressive enhancement)
  site/                  GENERATED deployable static site. Do not hand-edit.
```

## Build

```sh
python3 src/build.py          # regenerates brand-tokens.css and site/
python3 src/check_contrast.py # after any colour change
```

Preview: `cd site && python3 -m http.server 8000`.

The build prints every missing approved asset and every unconfirmed fact
(product status, contact email, ABN, domain) at the end of each run.

## Adding a page
Create `src/pages/<name>.html` beginning with
`<!-- {"path": "<name>/", "title": "...", "description": "..."} -->`, then add it to
`NAV` in `build.py` if it belongs in the main navigation. Placeholders:
`{{summary}} {{legal_name}} {{brand_name}} {{tagline}} {{product_grid}}
{{product_grid_grouped}} {{contact_block}} {{legal_notice}} {{endorsement}} {{prefix}}`.

## Adding a product
Add an entry to `src/products.json` with `status` set to `released`,
`in-development` or `future`. Put the product's own logo in
`src/product-assets/` and reference its filename in `logo`. Rebuild.

## Deployment
`site/` is a plain static site and can go on any static host (GitHub Pages,
Netlify, Cloudflare Pages, S3). Serve `404.html` as the not-found page. Set
`base_url` in `site.json` first, so canonical URLs, `sitemap.xml` and
`robots.txt` are generated.

## Publishing (GitHub Pages)

`.github/workflows/pages.yml` builds the site from `src/` on every push to `main`
and publishes `site/` with GitHub Pages. Nothing goes live until Pages is turned on:
**Settings → Pages → Build and deployment → Source: GitHub Actions**.

- Domain: **palladiumlabs.com.au** (`base_url` in `src/site.json`). Set the same domain under
  Settings → Pages → Custom domain, with DNS pointing to GitHub Pages.
- Without a custom domain the site is served at `https://swornsealed.github.io/palladium-labs/`.
  The workflow passes that address to the build (`PL_BASE_URL`), so links, the 404 page
  and the sitemap work from the sub-folder.
- With a custom domain: add it under Settings → Pages, then set `base_url` in
  `src/site.json` to the same address (it takes precedence over `PL_BASE_URL`).
- GitHub Pages for a **private** repository needs a paid GitHub plan; on a free plan
  the repository must be public.
- Before launch: owner approval of the logo redraw, a contact email in `site.json`,
  and adviser review of the draft Privacy Policy and Terms.
