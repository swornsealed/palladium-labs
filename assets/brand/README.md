# Palladium Labs brand assets

Brand assets for Palladium Labs Pty Ltd, from the owner's brand package
(`Palladium-Labs-Brand.zip`, received 2026-12-08). The standards are in
[`../../BRAND.md`](../../BRAND.md).

Never add redrawn, traced, approximated or AI-generated versions of the logo
here without the owner's permission. Never edit, recolour or regenerate these
files.

## ⚠️ Approval status: vector redraw, pending owner approval

The package states that these SVGs are **"newly drawn approximations"** of the
selected raster concepts in [`../references/`](../references/), **not exact
traces**, and that owner approval is needed before they are treated as final.
**Trademark clearance has not been checked.**

The website uses them as working artwork. `src/build.py` warns on every build
until `logo_artwork_status` in `src/site.json` is set to `"approved"`.

### Differences between the redraw and the references (checked 2026-12-08)

| # | Difference | Reference | Redraw |
|---|---|---|---|
| 1 | **Wordmark typeface** (most significant) | Very wide, extended geometric uppercase; the A's in PALLADIUM have no crossbar (Λ-style) | A standard bold grotesque, noticeably narrower, with conventional crossbarred A's |
| 2 | Pd rendering | Silver with a metallic sheen | Flat silver `#E2E5EA`. Flat colour is expected per the package brief. |
| 3 | Icon edge on dark | Navy square with a subtle lighter edge, so it separates from a near-black background | No edge. On `#0B0F17` and `#081426` the square blends into the background and only the brackets and Pd read. |
| 4 | Light horizontal logo | `light-logo-concept.png` uses a white, navy-outlined icon. `open-light-concept.png` has no container. | `logo-light.svg` uses the filled navy icon. This matches the brief ("use the dark icon on white where appropriate"). |
| 5 | Small sizes | (n/a) | At 16px the "46" is illegible. At 24 to 32px it is barely legible. Brackets and Pd remain recognisable. |

Owner decision needed: approve as is, or commission a corrected redraw
(especially #1) from the original concept.

## Change since the package

At the owner's request (2026-12-08), the icon in the six horizontal `logo-*` files is scaled 1.3× relative to the wordmark. The canvas is now 1276×392 (PNGs 2552×784), and the divider is lengthened to match. The package versions are kept unchanged in `../brand-package/original-redraw/`. The standalone `icon-*` files are unchanged.

## Files

| File | Purpose |
|---|---|
| `logo-dark.svg` / `.png` | Horizontal logo on its own navy panel: digital marketing, splash screens |
| `logo-light.svg` / `.png` | Horizontal logo on white: proposals, invoices, letterheads, email signatures, formal documents |
| `logo-transparent-dark.svg` / `.png` | Transparent, silver text: **dark surfaces** (used in the website header and footer) |
| `logo-transparent-light.svg` / `.png` | Transparent, navy text: light surfaces |
| `logo-mono-black.svg` / `.png`, `logo-mono-white.svg` / `.png` | Monochrome: specialist printing |
| `icon-dark.svg` / `.png` | **Primary standalone brand symbol**: Pd on a navy rounded square (transparent corners) |
| `icon-light.svg` / `.png` | Standalone icon for light backgrounds |
| `icon-mono-black.svg` / `.png`, `icon-mono-white.svg` / `.png` | Monochrome icons |
| `icon-16/32/48/64/128/180/192/256/512/1024.png` | Raster exports of the dark icon. `icon-512.png` is identical to `icon-dark.png`. |
| `favicon.ico` | Favicon (16, 32 and more) |
| `windows-icon.ico` | Windows application and installer icon (6 sizes) |
| `brand-tokens.json` | Design tokens: the **single source of truth** |
| `brand-tokens.css` | **Generated** from `brand-tokens.json`: `--pl-*` variables plus the package's `--brand-*` names as aliases. Do not hand-edit. |

The rounded app icons have transparent corners. App-store submission may need
opaque square artwork, exported from the approved source.

SVG audit (2026-12-08): all SVGs have a `viewBox` and use outlined paths. They
contain no live text, external fonts, scripts, links or embedded images.

## Related

| Path | Contents |
|---|---|
| `../references/` | The owner's selected raster concepts (`selected-dark-logo.png`, `selected-app-icon.png`, `light-logo-concept.png`, `open-light-concept.png`). Reference only; not for production use. |
| `../brand-package/` | The package's original `BRAND.md`, `CLAUDE.md`, `README.md` and `brand-tokens.css`, kept verbatim for traceability |
| `../fonts/` | Self-hosted WOFF2 fonts (SIL OFL 1.1) |
| `../snippets/endorsement.html` | "Developed by Palladium Labs" snippet for products |
