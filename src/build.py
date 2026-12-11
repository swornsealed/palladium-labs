#!/usr/bin/env python3
"""Build the Palladium Labs corporate website.

    python3 src/build.py

Standard library only. Reads:
  assets/brand/brand-tokens.json  design tokens (single source of truth)
  assets/brand/*.svg|png|ico      approved logo artwork (see assets/brand/README.md)
  assets/fonts/                   self-hosted fonts
  src/site.json              company facts
  src/products.json          product registry
  src/pages/*.html           page bodies (JSON front matter in first comment)
  src/styles/main.css        component styles (uses tokens only)
Writes:
  assets/brand/brand-tokens.css   generated CSS custom properties
  site/                      deployable static site (generated; do not hand-edit)

The build never invents content or artwork. Missing facts and missing approved
logo files are reported at the end of every run.
"""
from __future__ import annotations

import datetime as _dt
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent          # repository root
BRAND = ROOT / "assets" / "brand"
FONTS = ROOT / "assets" / "fonts"
SRC = ROOT / "src"
OUT = ROOT / "site"

STATUS_LABELS = {
    "released": "Released",
    "in-development": "In development",
    "future": "Future project",
}

# Brand artwork, flat in assets/brand/, named as in the owner's brand package.
# The build uses these files when present and NEVER substitutes generated art.
REQUIRED_ASSETS = {
    "logo-dark.svg": "Horizontal logo on its own navy background (digital marketing, splash screens)",
    "logo-light.svg": "Horizontal logo on white (proposals, invoices, letterheads, email signatures)",
    "logo-transparent-dark.svg": "Horizontal logo, transparent, silver text: dark surfaces (website header/footer)",
    "logo-transparent-light.svg": "Horizontal logo, transparent, navy text: light surfaces",
    "logo-mono-black.svg": "Monochrome logo, black (specialist printing)",
    "logo-mono-white.svg": "Monochrome logo, white (specialist printing)",
    "icon-dark.svg": "Standalone Pd app icon, deep navy rounded square (primary brand symbol)",
    "icon-light.svg": "Standalone Pd icon for light backgrounds",
    "icon-mono-black.svg": "Monochrome Pd icon, black",
    "icon-mono-white.svg": "Monochrome Pd icon, white",
    "icon-1024.png": "1024x1024 app icon",
    "icon-512.png": "512x512 icon (web app manifest)",
    "icon-192.png": "192x192 icon (web app manifest, Android)",
    "icon-180.png": "180x180 Apple touch icon",
    "icon-32.png": "32x32 PNG favicon",
    "favicon.ico": "Multi-size favicon",
    "windows-icon.ico": "Windows application / installer icon",
}
OPTIONAL_ASSETS: dict[str, str] = {}

warnings: list[str] = []


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def load_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


# ── Tokens ──────────────────────────────────────────────────────────────────
def tokens_to_css(tokens: dict) -> str:
    lines = [
        "/* Palladium Labs brand tokens. GENERATED from brand-tokens.json by src/build.py. Do not edit by hand. */",
        ":root {",
    ]

    def walk(node: dict, prefix: list[str]):
        for key, val in node.items():
            if key.startswith("$"):
                continue
            if isinstance(val, dict) and "value" in val:
                name = "--pl-" + "-".join(prefix + [key])
                comment = f" /* {val.get('name')} ({val.get('role')}) */" if val.get("role") else ""
                lines.append(f"  {name}: {val['value']};{comment}")
            elif isinstance(val, dict):
                walk(val, prefix + [key])

    walk(tokens, [])
    c = tokens["color"]
    aliases = {  # names used by the owner's brand package (assets/brand-package/brand-tokens.package.css)
        "navy": ("brand", "navy"), "blue": ("brand", "blue"), "silver": ("brand", "silver"), "white": ("brand", "white"),
        "background": ("support", "bg"), "surface": ("support", "surface"), "border": ("support", "border"),
        "muted": ("support", "muted"), "hover": ("support", "blue-hover"), "blue-on-white": ("derived", "blue-text-on-light"),
    }
    lines.append("  /* Brand package aliases */")
    for alias, (g, k) in aliases.items():
        lines.append(f"  --brand-{alias}: var(--pl-color-{g}-{k});")
    lines.append("}")
    return "\n".join(lines) + "\n"


# ── Asset helpers ───────────────────────────────────────────────────────────
def asset(rel: str) -> bool:
    return (BRAND / rel).is_file()


def missing_assets() -> list[str]:
    return [rel for rel in REQUIRED_ASSETS if not asset(rel)]


# ── Components ──────────────────────────────────────────────────────────────
def c_logo(site: dict, prefix: str) -> str:
    """Primary horizontal dark logo. Falls back to the plain company name in
    text (not a logo substitute) until the approved SVG is supplied."""
    name = esc(site["brand_name"])
    if asset("logo-transparent-dark.svg"):
        return (f'<img class="logo__img" src="{prefix}assets/brand/logo-transparent-dark.svg" '
                f'alt="{name}" width="156" height="48">')
    return f'<span class="logo__text" data-missing-asset="logo-transparent-dark.svg">{name}</span>'


def c_icon(prefix: str, size: int = 32) -> str:
    """Standalone dark navy Pd icon, or nothing when it has not been supplied."""
    if asset("icon-dark.svg"):
        return (f'<img class="pd-icon" src="{prefix}assets/brand/icon-dark.svg" alt="" '
                f'width="{size}" height="{size}">')
    return ""


def c_endorsement(prefix: str) -> str:
    """'Developed by Palladium Labs' parent-company endorsement."""
    return (f'<p class="endorsement">{c_icon(prefix, 24)}'
            f'<span>Developed by <strong>Palladium Labs</strong></span></p>')


NAV = [
    ("about/", "About"),
    ("products/", "Products"),
    ("software-development/", "Software Development"),
    ("technology/", "Technology"),
    ("contact/", "Contact"),
]


def c_header(site: dict, prefix: str, current: str) -> str:
    items = []
    for path, label in NAV:
        active = current == path or (path == "products/" and current.startswith("products/"))
        aria = ' aria-current="page"' if current == path else ""
        cls = ' class="is-active"' if active else ""
        items.append(f'<li><a href="{prefix}{path}"{cls}{aria}>{label}</a></li>')
    return f"""<header class="site-header">
  <div class="container site-header__inner">
    <a class="logo" href="{prefix}" aria-label="{esc(site['brand_name'])}: home">{c_logo(site, prefix)}</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" hidden>
      <span class="nav-toggle__bars" aria-hidden="true"></span><span class="nav-toggle__label">Menu</span>
    </button>
    <nav id="site-nav" class="site-nav" aria-label="Main">
      <ul>{''.join(items)}</ul>
    </nav>
  </div>
</header>"""


def c_footer(site: dict, prefix: str) -> str:
    year = _dt.date.today().year
    reg = []
    if site.get("acn"):
        reg.append(f"ACN {esc(site['acn'])}")
    if site.get("abn"):
        reg.append(f"ABN {esc(site['abn'])}")
    reg_html = f'<p class="footer__reg">{" · ".join(reg)}</p>' if reg else ""
    nav = "".join(f'<li><a href="{prefix}{p}">{l}</a></li>' for p, l in NAV)
    return f"""<footer class="site-footer">
  <div class="container site-footer__inner">
    <div class="footer__brand">
      <a class="logo" href="{prefix}" aria-label="{esc(site['brand_name'])}: home">{c_logo(site, prefix)}</a>
      <p class="footer__summary">{esc(site['summary'])}</p>
    </div>
    <nav aria-label="Footer"><ul class="footer__nav">{nav}</ul></nav>
    <div class="footer__legal">
      <p>&copy; {year} {esc(site['legal_name'])}. All rights reserved.</p>
      {reg_html}
      <ul class="footer__legal-links">
        <li><a href="{prefix}privacy/">Privacy Policy</a></li>
        <li><a href="{prefix}terms/">Terms of Use</a></li>
      </ul>
    </div>
  </div>
</footer>"""


def c_status(status: str | None) -> str:
    if status in STATUS_LABELS:
        return f'<span class="status status--{status}">{STATUS_LABELS[status]}</span>'
    return ""


def c_product_mark(p: dict, prefix: str) -> str:
    """The product's OWN logo, never restyled. Name in text when no logo."""
    if p.get("logo"):
        img = f'<img class="product-mark__img" src="{prefix}assets/products/{esc(p["logo"])}" alt="{esc(p["name"])}">'
        # Logos drawn for light backgrounds sit, unchanged, on a white plate.
        return f'<span class="product-mark__plate">{img}</span>' if p.get("logo_plate") else img
    return f'<span class="product-mark__name">{esc(p["name"])}</span>'


def c_product_card(p: dict, prefix: str) -> str:
    tagline = esc(p["tagline"]) if p.get("tagline") else "Profile coming soon."
    label = p.get("family") or p.get("sector")
    sector = f'<span class="product-card__sector">{esc(label)}</span>' if label else ""
    status = c_status(p.get("status"))
    head = f'<div class="product-card__head">{sector}{status}</div>' if (sector or status) else ""
    return f"""<li class="card product-card">
  {head}
  <h3 class="product-card__title"><a href="{prefix}products/{p['slug']}/">{esc(p['name'])}</a></h3>
  <p class="product-card__summary">{tagline}</p>
  <span class="product-card__more" aria-hidden="true">View {esc(p['name'])} <span class="arrow">&rarr;</span></span>
</li>"""


def c_product_grid(products: list[dict], prefix: str, grouped: bool) -> str:
    if not grouped:
        return f'<ul class="grid grid--2 product-grid" role="list">{"".join(c_product_card(p, prefix) for p in products)}</ul>'
    out = []
    groups = [("released", "Released products"), ("in-development", "In development"), ("future", "Future projects")]
    for key, title in groups:
        items = [p for p in products if p.get("status") == key]
        if items:
            out.append(f'<section class="product-group" aria-labelledby="g-{key}"><h2 id="g-{key}" class="h3">{title}</h2>'
                       f'<ul class="grid grid--2 product-grid" role="list">{"".join(c_product_card(p, prefix) for p in items)}</ul></section>')
    unconfirmed = [p for p in products if p.get("status") not in STATUS_LABELS]
    if unconfirmed:
        heading = "Product portfolio" if len(unconfirmed) == len(products) else "Other products"
        out.append(f'<section class="product-group" aria-labelledby="g-other"><h2 id="g-other" class="h3">{heading}</h2>'
                   f'<ul class="grid grid--2 product-grid" role="list">{"".join(c_product_card(p, prefix) for p in unconfirmed)}</ul></section>')
    return "\n".join(out)


def c_contact(site: dict) -> str:
    if site.get("contact_email"):
        e = esc(site["contact_email"])
        return (f'<div class="card contact-card"><h2 class="h3">Email</h2>'
                f'<p><a class="link-large" href="mailto:{e}">{e}</a></p></div>')
    return ('<div class="card contact-card"><h2 class="h3">Contact details</h2>'
            '<p>Contact details for Palladium Labs will be published here shortly.</p></div>')


def c_company_details(site: dict) -> str:
    """Registered company facts. Only fields the owner has supplied are shown."""
    rows = [("Company", site["legal_name"])]
    if site.get("company_type"):
        rows.append(("Type", site["company_type"]))
    if site.get("acn"):
        rows.append(("ACN", site["acn"]))
    if site.get("abn"):
        rows.append(("ABN", site["abn"]))
    if site.get("trading_names"):
        rows.append(("Trading as", ", ".join(site["trading_names"])))
    return '<dl class="facts facts--stacked">' + "".join(
        f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in rows) + "</dl>"


def c_legal_notice(site: dict) -> str:
    parts = []
    if site.get("legal_documents_status") == "draft":
        parts.append('<div class="notice" role="note"><strong>Draft.</strong> This document is being finalised '
                     'and is not yet in effect.</div>')
    if site.get("legal_documents_last_updated"):
        parts.append(f'<p class="meta">Last updated: {esc(site["legal_documents_last_updated"])}</p>')
    return "\n".join(parts)


# ── Page shell ──────────────────────────────────────────────────────────────
def page(site: dict, *, path: str, title: str, description: str, body: str,
         schema: dict | None = None, prefix: str | None = None, indexable: bool = True) -> str:
    if prefix is None:
        prefix = "../" * path.count("/")
    full_title = f"{title} | {site['brand_name']}" if title != site["brand_name"] else f"{site['brand_name']}: {site['tagline']}"
    base = site.get("base_url", "").rstrip("/")
    canonical = f'<link rel="canonical" href="{esc(base)}/{path}">' if base and indexable else ""
    if not indexable:
        canonical = '<meta name="robots" content="noindex">'
    og_url = f'<meta property="og:url" content="{esc(base)}/{path}">' if base else ""
    icons = ""
    if asset("icon-dark.svg"):
        icons += f'<link rel="icon" href="{prefix}assets/brand/icon-dark.svg" type="image/svg+xml">'
    if asset("favicon.ico"):
        icons += f'<link rel="icon" href="{prefix}favicon.ico" sizes="any">'
    elif asset("icon-32.png"):
        icons += f'<link rel="icon" href="{prefix}assets/brand/icon-32.png" type="image/png" sizes="32x32">'
    if asset("icon-180.png"):
        icons += f'<link rel="apple-touch-icon" href="{prefix}assets/brand/icon-180.png">'
    if asset("icon-192.png") and asset("icon-512.png"):
        icons += f'<link rel="manifest" href="{prefix}site.webmanifest">'
    ld = ""
    if schema:
        ld = f'<script type="application/ld+json">{json.dumps(schema, separators=(",", ":"))}</script>'
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add("js")</script>
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(description)}">
{canonical}
<meta name="theme-color" content="#081426">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(site['brand_name'])}">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(description)}">
{og_url}
{icons}
<link rel="preload" href="{prefix}assets/fonts/space-grotesk-latin-wght.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/inter-latin-wght.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/brand/brand-tokens.css">
<link rel="stylesheet" href="{prefix}assets/css/main.css">
<script src="{prefix}assets/js/nav.js" defer></script>
{ld}
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
{c_header(site, prefix, path)}
<main id="main" tabindex="-1">
{body}
</main>
{c_footer(site, prefix)}
</body>
</html>
"""


FRONT = re.compile(r"\A\s*<!--\s*(\{.*?\})\s*-->", re.S)


def render_placeholders(text: str, site: dict, products: list[dict], prefix: str) -> str:
    repl = {
        "legal_name": esc(site["legal_name"]),
        "brand_name": esc(site["brand_name"]),
        "summary": esc(site["summary"]),
        "tagline": esc(site["tagline"]),
        "product_grid": c_product_grid(products, prefix, grouped=False),
        "product_grid_grouped": c_product_grid(products, prefix, grouped=True),
        "contact_block": c_contact(site),
        "legal_notice": c_legal_notice(site),
        "company_details": c_company_details(site),
        "endorsement": c_endorsement(prefix),
        "prefix": prefix,
    }

    def sub(m):
        key = m.group(1)
        if key not in repl:
            raise KeyError(f"Unknown placeholder {{{{{key}}}}}")
        return repl[key]

    return re.sub(r"\{\{\s*([a-z_]+)\s*\}\}", sub, text)


def product_page(site: dict, p: dict) -> tuple[str, str]:
    """Business profile page. Every section is optional and omitted when the
    owner has not supplied it: nothing is filled in on the product's behalf."""
    path = f"products/{p['slug']}/"
    prefix = "../../"
    sections = []
    if p.get("overview"):
        sections.append('<section class="profile__block" aria-labelledby="overview"><h2 id="overview">Overview</h2>'
                        + "".join(f"<p>{esc(x)}</p>" for x in p["overview"]) + "</section>")
    if p.get("audience"):
        sections.append('<section class="profile__block" aria-labelledby="audience"><h2 id="audience">Who it&rsquo;s for</h2>'
                        f'<p>{esc(p["audience"])}</p></section>')
    if p.get("highlights"):
        items = "".join(f'<li class="card"><h3>{esc(h["title"])}</h3><p class="muted">{esc(h["text"])}</p></li>'
                        for h in p["highlights"])
        sections.append('<section class="profile__block profile__block--wide" aria-labelledby="highlights">'
                        f'<h2 id="highlights">Highlights</h2><ul class="grid grid--2" role="list">{items}</ul></section>')
    if not sections:
        sections.append(f"<p>A full profile of {esc(p['name'])} will be published here.</p>")

    facts = []
    if p.get("sector"):
        facts.append(f"<div><dt>Sector</dt><dd>{esc(p['sector'])}</dd></div>")
    if p.get("family"):
        facts.append(f"<div><dt>Part of</dt><dd>{esc(p['family'])}</dd></div>")
    if p.get("trading_as"):
        facts.append(f"<div><dt>Operated by</dt><dd>{esc(site['legal_name'])}, trading as {esc(p['trading_as'])}</dd></div>")
    if p.get("status") in STATUS_LABELS:
        facts.append(f"<div><dt>Status</dt><dd>{STATUS_LABELS[p['status']]}</dd></div>")
    if p.get("platforms"):
        facts.append(f"<div><dt>Platforms</dt><dd>{esc(', '.join(p['platforms']))}</dd></div>")
    facts_html = f'<dl class="facts">{"".join(facts)}</dl>' if facts else ""
    link = (f'<p class="btn-row"><a class="btn btn--primary" href="{esc(p["url"])}">Visit {esc(p["name"])}</a></p>'
            if p.get("url") else "")
    body = f"""<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb"><ol><li><a href="{prefix}products/">Products</a></li><li aria-current="page">{esc(p['name'])}</li></ol></nav>
    <div class="product-hero">
      <h1 class="product-mark">{c_product_mark(p, prefix)}</h1>
      {c_status(p.get('status'))}
    </div>
    {f'<p class="lead">{esc(p["tagline"])}</p>' if p.get('tagline') else ''}
    {facts_html}
    {link}
  </div>
</section>
<section class="section section--tight">
  <div class="container profile">
    {"".join(sections)}
    {c_endorsement(prefix)}
  </div>
</section>"""
    description = p.get("tagline") or f"{p['name']}, developed by {site['brand_name']}."
    schema = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": p["name"],
              "author": {"@type": "Organization", "name": site["legal_name"]}}
    if p.get("tagline"):
        schema["description"] = p["tagline"]
    return path, page(site, path=path, title=p["name"], description=description, body=body, schema=schema)


# ── Build ───────────────────────────────────────────────────────────────────
def main() -> int:
    tokens = load_json(BRAND / "brand-tokens.json")
    site = load_json(SRC / "site.json")
    # A deployment can supply the address it serves the site from (the GitHub Pages
    # workflow passes the Pages URL). site.json's base_url, when set, takes precedence.
    if not site.get("base_url") and os.environ.get("PL_BASE_URL"):
        site["base_url"] = os.environ["PL_BASE_URL"].rstrip("/")
    all_products = load_json(SRC / "products.json")["products"]
    products = [p for p in all_products if p.get("published", True)]
    for p in all_products:
        if not p.get("published", True):
            warnings.append(f"products.json: {p['name']} is unpublished (hidden from the site) pending owner confirmation")

    for p in products:
        if p.get("status") not in (*STATUS_LABELS, None):
            raise ValueError(f"{p['slug']}: invalid status {p.get('status')!r}")
        if p.get("status") is None:
            warnings.append(f"products.json: {p['name']} has no confirmed status (released / in-development / future)")
        missing = [k for k in ("sector", "tagline", "overview", "audience", "highlights") if not p.get(k)]
        if missing:
            warnings.append(f"products.json: {p['name']} profile missing: {', '.join(missing)}")
        if not p.get("logo"):
            warnings.append(f"products.json: {p['name']} has no product logo (shown as text)")
    for key in ("base_url", "contact_email", "abn"):
        if not site.get(key):
            warnings.append(f"site.json: '{key}' is empty")
    if site.get("logo_artwork_status") != "approved":
        warnings.append("Logo artwork in assets/brand/ is a vector REDRAW pending owner approval against assets/references/ "
                        "(see assets/brand/README.md). Do not publish as final until approved")
    if site.get("legal_documents_status") == "draft":
        warnings.append("Privacy Policy and Terms of Use are DRAFTS and need review by a qualified adviser before launch")

    css = tokens_to_css(tokens)
    (BRAND / "brand-tokens.css").write_text(css, encoding="utf-8")

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets" / "css").mkdir(parents=True)
    (OUT / "assets" / "js").mkdir(parents=True)
    shutil.copy(SRC / "styles" / "main.css", OUT / "assets" / "css" / "main.css")
    shutil.copy(SRC / "scripts" / "nav.js", OUT / "assets" / "js" / "nav.js")
    shutil.copytree(FONTS, OUT / "assets" / "fonts")  # OFL licences ship with the fonts
    # Brand assets: tokens CSS plus approved artwork only (no README / JSON).
    shutil.copytree(BRAND, OUT / "assets" / "brand",
                    ignore=shutil.ignore_patterns("*.md", "*.json", ".*"))
    if asset("favicon.ico"):
        shutil.copy(BRAND / "favicon.ico", OUT / "favicon.ico")
    if asset("icon-192.png") and asset("icon-512.png"):
        manifest = {"name": site["brand_name"], "short_name": site["brand_name"],
                    "background_color": tokens["color"]["brand"]["navy"]["value"],
                    "theme_color": tokens["color"]["brand"]["navy"]["value"], "display": "browser",
                    "icons": [{"src": "assets/brand/icon-192.png", "sizes": "192x192", "type": "image/png"},
                              {"src": "assets/brand/icon-512.png", "sizes": "512x512", "type": "image/png"}]}
        (OUT / "site.webmanifest").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    prod_assets = SRC / "product-assets"
    if prod_assets.is_dir():
        shutil.copytree(prod_assets, OUT / "assets" / "products")

    org_schema = {"@context": "https://schema.org", "@type": "Organization",
                  "name": site["brand_name"], "legalName": site["legal_name"]}
    if site.get("abn"):
        abn = site["abn"].replace(" ", "")
        org_schema["taxID"] = abn
        org_schema["iso6523Code"] = f"0151:{abn}"  # 0151 = Australian Business Number
    if site.get("trading_names"):
        org_schema["alternateName"] = site["trading_names"]
    if site.get("base_url"):
        org_schema["url"] = site["base_url"]

    written = []
    for src in sorted((SRC / "pages").glob("*.html")):
        raw = src.read_text(encoding="utf-8")
        m = FRONT.match(raw)
        if not m:
            raise ValueError(f"{src.name}: missing JSON front matter")
        meta = json.loads(m.group(1))
        path = meta["path"]
        # Root-relative pages (e.g. 404) are served from any URL depth.
        # Their links start from the site root: the path part of base_url, so a
        # site served from a sub-folder (e.g. GitHub Pages without a custom domain) still works.
        site_root = urlparse(site.get("base_url", "")).path.rstrip("/") + "/"
        prefix = site_root if meta.get("root_relative") else "../" * path.count("/")
        body = render_placeholders(raw[m.end():], site, products, prefix)
        schema = org_schema if path == "" else None
        out_html = page(site, path=path, title=meta["title"], description=meta["description"], body=body,
                        schema=schema, prefix=prefix, indexable=meta.get("indexable", True))
        target = OUT / (meta.get("file") or (path + "index.html"))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(out_html, encoding="utf-8")
        if meta.get("indexable", True):
            written.append(path)

    for p in products:
        path, out_html = product_page(site, p)
        target = OUT / path / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(out_html, encoding="utf-8")
        written.append(path)

    if site.get("base_url"):
        base = site["base_url"].rstrip("/")
        urls = "".join(f"<url><loc>{esc(base)}/{p}</loc></url>" for p in written)
        (OUT / "sitemap.xml").write_text(
            f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
            encoding="utf-8")
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")
    else:
        warnings.append("sitemap.xml and robots.txt not generated: set base_url in site.json")

    missing = missing_assets()
    missing_optional = [rel for rel in OPTIONAL_ASSETS if not asset(rel)]
    print(f"Built {len(written)} pages into {OUT.relative_to(ROOT.parent)}/")
    if missing:
        print(f"\nMISSING APPROVED ARTWORK ({len(missing)}). Supply these files; nothing has been substituted:")
        for rel in missing:
            print(f"  - assets/brand/{rel}: {REQUIRED_ASSETS[rel]}")
    if missing_optional:
        print(f"\nOptional artwork not supplied ({len(missing_optional)}): " + ", ".join(missing_optional))
    if warnings:
        print(f"\nMISSING OR UNCONFIRMED CONTENT ({len(warnings)}):")
        for w in warnings:
            print(f"  - {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
