# Palladium Labs Pty Ltd: brand standards

**Status: permanent source of truth for Palladium Labs corporate branding.**
Established 2026-12-08 on the owner's instruction. Do not change the
established identity without the owner's explicit approval.

**Scope.** These standards apply to Palladium Labs corporate work: the
corporate website (this repository), corporate components, interfaces,
marketing materials and corporate documents. They do **not** apply to
independently branded products, or to the **Sworn & Sealed** brand and site
that also live in this repository (`docs/`, `SWORN-AND-SEALED-IMAGE-STYLE.md`).
See §7.

Implementation: brand assets and tokens in `assets/brand/`
(`brand-tokens.json` → `brand-tokens.css`); fonts in `assets/fonts/`;
website source in `src/`.

---

## 1. Company identity

| | |
|---|---|
| Legal name | **Palladium Labs Pty Ltd** |
| Public brand | **Palladium Labs** |
| Industry | Software engineering, application development and digital technology solutions |

> Palladium Labs is an independent software development company creating
> intelligent, reliable and purpose-built software products across multiple
> industries.

The name Palladium stands for precision, durability, value and technological
sophistication.

**Palladium Labs is a software company.** Never present it visually as a
medical laboratory, healthcare provider, pharmaceutical company or scientific
research facility.

## 2. Official logo

The owner's supplied, approved artwork is the definitive reference.

Logo anatomy:
- The chemical symbol **Pd** in bold palladium silver.
- The atomic number **46** above Pd.
- **Thick electric-blue coding angle brackets** `< >` around the symbol, with **no forward slash** between them. The brackets are essential: they say "software engineering".
- A **deep navy rounded-square** background for the standalone icon.
- A **thin vertical divider** between the icon and the wordmark.
- **PALLADIUM** in bold, wide, geometric uppercase.
- **LABS** in electric blue beneath PALLADIUM.
- **PTY LTD** in smaller, widely spaced uppercase.

Rules:
- Do **not** redesign, distort, stretch, recolour, re-typeset, add effects to, or add elements to the logo.
- Do **not** substitute temporary, redrawn, traced or AI-generated logo variations for approved artwork without the owner's permission.
- If production-ready SVG artwork is unavailable, **identify the missing asset**. Never silently replace it. The current status is tracked in `assets/brand/README.md`.
- The logo has its own typography, independent of the website fonts.
- Use SVG wherever possible.

- Preserve proportions and clear space. Use flat colours only: no gradients, shadows or effects.
- Test small-size legibility. At 16px the "46" is lost, so favicon-scale use relies on the brackets and Pd.

> ⚠️ **Artwork status (2026-12-08):** the owner's brand package supplied vector
> SVGs that it describes as **newly drawn approximations** of the selected
> concepts (`assets/references/`), not exact traces. They are in use as
> **working artwork, pending owner approval**. The main difference is the
> wordmark typeface. See `assets/brand/README.md` for the full comparison.
> **Trademark clearance has not been checked.** Do not treat the redraw as final,
> or publish it as final, until the owner approves it.

## 3. Colour palette

### Official brand colours

| Token | Name | Hex |
|---|---|---|
| `--pl-color-brand-navy` | Deep navy | `#081426` |
| `--pl-color-brand-blue` | Electric blue | `#009EFF` |
| `--pl-color-brand-silver` | Palladium silver | `#E2E5EA` |
| `--pl-color-brand-white` | Pure white | `#FFFFFF` |

### Supporting interface colours (secondary to the four official colours)

| Token | Name | Hex |
|---|---|---|
| `--pl-color-support-bg` | Dark background | `#0B0F17` |
| `--pl-color-support-surface` | Elevated surface | `#111E30` |
| `--pl-color-support-border` | Subtle borders | `#26364A` |
| `--pl-color-support-muted` | Secondary text | `#94A3B8` |
| `--pl-color-support-blue-hover` | Hover blue | `#33B1FF` |

### Accessibility derivatives (light surfaces only)

| Token | Hex | Why |
|---|---|---|
| `--pl-color-derived-blue-text-on-light` (`--brand-blue-on-white`) | `#006CB5` | **Owner-supplied** (brand package). Electric blue on white is 2.86:1 and fails AA for text; this is 5.51:1. **Light documents only.** |
| `--pl-color-derived-muted-on-light` | `#475569` | *Proposed, pending approval.* Secondary grey on white is 2.56:1; this is 7.58:1. **Light documents only.** |

These are not brand colours and are not used on the dark website.

Per the brand package, the **supporting colours and website typography are
proposed defaults, not separately approved**. Only the four official colours
are approved brand colours.

The package's variable names (`--brand-navy`, `--brand-blue`, ...,
`--brand-blue-on-white`) are generated as aliases of the `--pl-*` tokens in
`brand-tokens.css`. Use either set; never use raw hex.

### Rules
- Colours are defined **only** in `assets/brand/brand-tokens.json`. They are generated into `brand-tokens.css` as CSS variables (`--pl-*`). Components use variables and never raw hex values.
- Use colour with restraint. Electric blue is an accent, not a fill for large areas.
- **Check contrast rather than assuming it.** Run `python3 src/check_contrast.py` after any colour change. Measured results:

| Pairing | Ratio | Use |
|---|---|---|
| Silver on dark bg / surface / navy | 15.2 / 13.3 / 14.6 | ✅ body text |
| Secondary text on dark bg / surface / navy | 7.5 / 6.5 / 7.2 | ✅ secondary text |
| Electric blue on dark bg / surface / navy | 6.7 / 5.9 / 6.4 | ✅ links and small accent text |
| **Navy on electric blue** | 6.44 | ✅ **primary button labels** |
| White on electric blue | 2.86 | ❌ never use for text |
| Electric blue on white or silver | 2.86 / 2.27 | ❌ never use for small text; decorative or large display only |
| Subtle border on dark bg | 1.56 | ⚠️ decorative dividers only. Form controls and focus indicators use the secondary-text colour (≥3:1). |
| `#006CB5` on white / silver | 5.51 / 4.4 | ✅ on white; ❌ small text on silver (use navy text there) |

## 4. Visual direction

Premium **dark technology** aesthetic. The website uses **navy** (`#081426`) as its page background, with **light sections** (white or Palladium silver) to break up the page: the portfolio on silver, supporting content on white. On light sections, blue text uses `#006CB5`, secondary text `#475569`, and headings navy. Communicate: software engineering
excellence, technical precision, professional credibility, innovation,
reliability, intelligent problem-solving and enterprise-level capability. It
should feel like an **established, credible technology company**, not a
generic startup template.

**Do:** generous spacing; strong typography; restrained accents; clean
geometric layouts; flat surfaces with 1px borders; typographic and code-styled
motifs (monospace eyebrows, a restrained code panel).

**Avoid:** excessive gradients · neon glow · generic AI-generated tech imagery ·
excessive animation · medical imagery · DNA strands, molecules, test tubes or
lab equipment · generic circuit-board backgrounds · futuristic gaming
aesthetics · clutter · excessive glassmorphism.

## 5. Typography

*Website typefaces are proposed defaults (brand package), not separately approved brand fonts.*

| Role | Typeface | Token |
|---|---|---|
| Headings | **Space Grotesk** (variable, 300–700) | `--pl-font-heading` |
| Body | **Inter** (variable, 100–900) | `--pl-font-body` |
| Code and technical detail | **JetBrains Mono** (variable) | `--pl-font-mono` |

- Fonts are self-hosted WOFF2 files (`assets/fonts/`, SIL OFL 1.1) with no third-party font requests.
- Type scale: tokens `--pl-size-xs` to `--pl-size-3xl`; fluid sizes for display headings.
- Headings are tight (line-height 1.12, -0.02em tracking). Body text is 1.0625rem at 1.65 line-height, with measure capped at `--pl-layout-text-width` (42rem).
- Small uppercase **eyebrows** use JetBrains Mono, tracked +0.14em, in electric blue.
- The logo typography is separate and must never be recreated in website fonts.

## 6. Logo variations and usage

| Variation | File (`assets/brand/`) | Use |
|---|---|---|
| **Primary horizontal, dark** | `logo-dark.svg` (own navy panel) | Digital marketing, splash screens, software interfaces |
| **Horizontal, transparent for dark surfaces** (silver text) | `logo-transparent-dark.svg` | **Website header and footer**, app UI on dark surfaces |
| Secondary horizontal, light | `logo-light.svg` | Proposals, invoices, letterheads, email signatures, formal corporate documents |
| Horizontal, transparent for light surfaces (navy text) | `logo-transparent-light.svg` | Light surfaces you control |
| **Standalone dark navy Pd app icon** | `icon-dark.svg` | **Primary standalone brand symbol**: app icons, avatars, endorsements |
| Standalone light Pd icon | `icon-light.svg` | Where the navy icon is unsuitable |
| Raster icons | `icon-16` to `icon-1024.png` (`icon-180.png` = Apple touch) | App stores, web app manifest, home screens, PNG favicon |
| Favicon / Windows icon | `favicon.ico`, `windows-icon.ico` | Browser tabs; Windows applications and installers |
| Monochrome | `logo-mono-black/white.svg`, `icon-mono-black/white.svg` | Specialist printing only |
| PNG copies of each logo | `*.png` | Compatibility where SVG is unsupported |

Raster and `.ico` files must be exported from the approved SVG icon, never redrawn. The rounded icons have transparent corners. App stores may need opaque square artwork.

- Keep the **dark navy icon** even on white backgrounds where appropriate. Its navy square is part of the symbol.
- Filenames and status: `assets/brand/README.md`.

## 7. Product brand architecture

**Palladium Labs is the parent company.** Products keep **their own names,
logos, colour schemes and identities**. Existing product brands:

- **LotWarden** and **EQAWarden**, which together form **The Warden Platform** (laboratory quality software). EQAWarden is a central part of the platform.
- **Breathe Strong** (health and fitness)
- **Stride & Stable** (equestrian; written with an ampersand)

Profile content on the corporate site comes only from each product's own
website or README (recorded per product in `src/products.json` under `source`).
Product logos drawn for light backgrounds are shown unchanged on a white plate,
never recoloured.

- **Never** force the Palladium Labs palette onto an independently branded product.
- Use a consistent parent-company endorsement where appropriate: **Developed by Palladium Labs**. Use it in application footers, splash screens, About pages, installers and product websites. The standalone Pd icon may accompany it. Snippet: `assets/snippets/endorsement.html`.
- On the corporate website, product pages show the product's **own** logo (or its name in text if no logo has been supplied) inside the corporate page frame.
- The site is data-driven (`src/products.json`), so new products need no redesign.

**Sworn & Sealed** (tarot and astrology readings; `docs/`, swornandsealed.com)
is a separate brand with its own standards (`SWORN-AND-SEALED-IMAGE-STYLE.md`).
It is not listed as a Palladium Labs product and must not be restyled with
these standards. Endorse it only if the owner says so.

## 8. Website structure and content integrity

Pages: Home · About Palladium Labs · Our Products · individual product pages ·
Software Development · Technology and Innovation · Contact · Privacy Policy ·
Terms of Use · 404.

- **Never invent** clients, partnerships, testimonials, accreditations, product capabilities, statistics or company achievements.
- Clearly distinguish **released products**, **products in development** and **future projects**: `status` in `products.json` = `released` | `in-development` | `future`. Unconfirmed products (`null`) are listed without a status label until the owner confirms one.
- Unknown facts (domain, contact email, ABN) stay empty in `site.json`. The site omits them and the build reports them. Never use placeholder values that look real.
- Privacy Policy and Terms of Use are **drafts** marked as not in effect. They need review by a qualified adviser before launch.

## 9. Development standards

- **Responsive** on desktop, tablet and mobile. Tested at 375, 768 and 1440px with no horizontal overflow.
- **Accessible, targeting WCAG 2.2 AA:** semantic landmarks; skip link; one `h1` per page with logical heading order; visible `:focus-visible` rings; minimum 44px touch targets on nav toggle and buttons; text alternatives; forced-colours support; measured contrast (§3).
- **Reduced motion:** honour `prefers-reduced-motion`. Use only subtle, purposeful transitions (`--pl-motion-duration` 160ms): colour, border and 3px arrow nudges. No parallax, autoplay, scroll-jacking or looping animation.
- **Performance:** static HTML; no framework; self-hosted subset variable fonts with `font-display: swap` and preload; a single small deferred script; no third-party requests.
- **SEO:** unique title and description per page; canonical, Open Graph and JSON-LD (`Organization`, `SoftwareApplication`); `sitemap.xml` and `robots.txt` once `base_url` is set.
- **Modular:** reusable components in `build.py` (logo, header, footer, product card, product grid, status label, endorsement, contact block, legal notice); styles reference tokens only.
- **Verify** with an axe-core accessibility scan, responsive screenshots and a link check before shipping visual changes.

## 10. Change control

Changes to the official colours, logo, logo usage, typefaces or brand
architecture need the owner's **explicit approval**. Supporting tokens, layout
and components may evolve, provided they stay consistent with this document.
Record approved changes below.

| Date | Change | Approved by |
|---|---|---|
| 2026-12-08 | Brand standards established | Owner |
| 2026-12-08 | Brand package received: vector artwork (redraw, **pending approval**); `--brand-blue-on-white` `#006CB5` | Owner (package) |
| 2026-12-08 | Horizontal logos: icon enlarged 1.3× relative to the wordmark (canvas 1276×392); originals kept in `assets/brand-package/original-redraw/` | Owner (request) |
| 2026-12-08 | Website eyebrow labels made larger and bolder, with a blue bar marker, for legibility (component style; colours unchanged) | Owner (request) |
| 2026-12-08 | Website background changed from near-black to navy, with light (white and silver) sections: option 2 of three mock-ups | Owner |
