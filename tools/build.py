#!/usr/bin/env python3
"""
Static-site generator for spencerlevequecpa.

WHY THIS EXISTS
---------------
Every page on the site shares the same header, footer, and SEO <head>. Rather
than copy/paste that markup into ~18 files (where it would drift over time),
the shared "shell" lives here once, and each page's unique content lives in a
small partial under tools/pages/. The city landing pages are generated from a
single template + the CITIES list, so adding a city is a one-line change.

The OUTPUT is plain .html files written to the project root. Those committed
files are the website. You do NOT need Python (or this script) to view, edit,
or host the site — open/edit the generated .html directly if you prefer.

USAGE
-----
    python3 tools/build.py

This regenerates the page .html files + sitemap.xml in the project root.
"""

from pathlib import Path
from html import escape
import json

# ---------------------------------------------------------------------------
# Site-wide settings — EDIT THESE.
# ---------------------------------------------------------------------------
SITE_NAME   = "Spencer Leveque, CPA, MBA"
PERSON_NAME = "Spencer Leveque"
CREDENTIALS = "CPA · MBA"
EMAIL       = "spencer.leveque@outlook.com"
PHONE_HUMAN = "(386) 414-6542"          # shown to visitors
PHONE_TEL   = "+13864146542"            # used in tel: links
TAGLINE     = "Accounting, tax & strategy that grows with your business."

# Your live web address (used for canonical tags + sitemap). Set this to your
# real domain once you have one. For GitHub Pages it looks like:
#   https://<username>.github.io/<repo>
BASE_URL    = "https://www.spencerlevequecpa.ca"

ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = Path(__file__).resolve().parent / "pages"

# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------
NAV = [
    ("index.html",    "Home"),
    ("services.html", "Services"),
    ("about.html",    "About"),
    ("areas.html",    "Service Areas"),
    ("contact.html",  "Contact"),
]

# ---------------------------------------------------------------------------
# Service-area cities (drive the city landing pages + areas grid + sitemap).
# Order roughly by population / search demand.
# ---------------------------------------------------------------------------
CITIES = [
    {"name": "Toronto",       "prov": "Ontario",                 "abbr": "ON"},
    {"name": "Mississauga",   "prov": "Ontario",                 "abbr": "ON"},
    {"name": "Ottawa",        "prov": "Ontario",                 "abbr": "ON"},
    {"name": "Hamilton",      "prov": "Ontario",                 "abbr": "ON"},
    {"name": "London",        "prov": "Ontario",                 "abbr": "ON"},
    {"name": "Vancouver",     "prov": "British Columbia",        "abbr": "BC"},
    {"name": "Surrey",        "prov": "British Columbia",        "abbr": "BC"},
    {"name": "Calgary",       "prov": "Alberta",                 "abbr": "AB"},
    {"name": "Edmonton",      "prov": "Alberta",                 "abbr": "AB"},
    {"name": "Winnipeg",      "prov": "Manitoba",                "abbr": "MB"},
    {"name": "Saskatoon",     "prov": "Saskatchewan",            "abbr": "SK"},
    {"name": "Montreal",      "prov": "Quebec",                  "abbr": "QC"},
    {"name": "Quebec City",   "prov": "Quebec",                  "abbr": "QC"},
    {"name": "Halifax",       "prov": "Nova Scotia",             "abbr": "NS"},
]

PROVINCES = [
    "Ontario", "Quebec", "British Columbia", "Alberta", "Manitoba",
    "Saskatchewan", "Nova Scotia", "New Brunswick",
    "Newfoundland and Labrador", "Prince Edward Island",
    "Northwest Territories", "Yukon", "Nunavut",
]


def city_slug(name: str) -> str:
    return "cpa-" + name.lower().replace(" ", "-") + ".html"


# ---------------------------------------------------------------------------
# JSON-LD structured data (helps Google understand who/where you serve).
# ---------------------------------------------------------------------------
def org_jsonld() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "AccountingService",
        "name": SITE_NAME,
        "description": "Canadian CPA and MBA offering personal & corporate tax, "
                       "accounting, bookkeeping, fractional CFO and business "
                       "strategy services to clients across Canada.",
        "url": BASE_URL + "/",
        "email": EMAIL,
        "telephone": PHONE_HUMAN,
        "priceRange": "$$",
        "founder": {"@type": "Person", "name": PERSON_NAME,
                    "jobTitle": "Chartered Professional Accountant (CPA), MBA"},
        "areaServed": [{"@type": "City", "name": c["name"]} for c in CITIES]
                      + [{"@type": "AdministrativeArea", "name": p} for p in PROVINCES]
                      + [{"@type": "Country", "name": "Canada"}],
        "knowsAbout": ["Personal income tax", "Corporate tax", "Bookkeeping",
                       "Financial statements", "Fractional CFO",
                       "Business strategy", "CRA representation"],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Accounting & advisory services",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}}
                for n in ["Personal & Corporate Tax", "Accounting & Bookkeeping",
                          "Fractional CFO & Advisory", "Business Strategy & Startups"]
            ],
        },
    }


def city_jsonld(city: dict) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "AccountingService",
        "name": f"{SITE_NAME} — {city['name']}",
        "description": f"CPA, tax, accounting and CFO advisory services for "
                       f"individuals and businesses in {city['name']}, {city['prov']}.",
        "url": BASE_URL + "/" + city_slug(city["name"]),
        "email": EMAIL,
        "telephone": PHONE_HUMAN,
        "priceRange": "$$",
        "areaServed": {"@type": "City", "name": city["name"],
                       "containedInPlace": {"@type": "AdministrativeArea",
                                            "name": city["prov"]}},
        "founder": {"@type": "Person", "name": PERSON_NAME},
    }


# ---------------------------------------------------------------------------
# Shared shell (head + header + footer).
# ---------------------------------------------------------------------------
def nav_html(active: str) -> str:
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    links = "\n          ".join(items)
    return f"""
    <div class="container">
      <nav class="nav" aria-label="Primary">
        <a class="brand" href="index.html" aria-label="{SITE_NAME} home">
          <span class="mark">SL</span>
          <span>
            <span class="brand-name">{PERSON_NAME}</span>
            <span class="brand-sub">{CREDENTIALS}</span>
          </span>
        </a>
        <ul class="nav-links">
          {links}
        </ul>
        <div class="nav-cta">
          <a class="phone-link" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_HUMAN}">{ICON['phone']}</a>
          <a class="btn btn-gold" href="contact.html">Book a free consult</a>
        </div>
        <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="primary-nav">
          {ICON['menu']}
        </button>
      </nav>
    </div>"""


def footer_html() -> str:
    serv = "\n            ".join(
        f'<li><a href="services.html">{s}</a></li>' for s in
        ["Personal &amp; Corporate Tax", "Accounting &amp; Bookkeeping",
         "Fractional CFO &amp; Advisory", "Business Strategy &amp; Startups"]
    )
    cities = "\n            ".join(
        f'<li><a href="{city_slug(c["name"])}">{c["name"]}, {c["abbr"]}</a></li>'
        for c in CITIES[:7]
    )
    return f"""
  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a class="brand" href="index.html">
            <span class="mark">SL</span>
            <span><span class="brand-name">{PERSON_NAME}</span>
            <span class="brand-sub">{CREDENTIALS}</span></span>
          </a>
          <p class="foot-about">{TAGLINE} Trusted CPA &amp; MBA support for
          individuals and businesses across Canada — clear advice, fixed fees,
          and fast replies.</p>
        </div>
        <div>
          <h4>Services</h4>
          <ul>
            {serv}
          </ul>
        </div>
        <div>
          <h4>Service Areas</h4>
          <ul>
            {cities}
            <li><a href="areas.html">All of Canada →</a></li>
          </ul>
        </div>
        <div>
          <h4>Get in touch</h4>
          <ul>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="tel:{PHONE_TEL}">{PHONE_HUMAN}</a></li>
            <li><a href="contact.html">Book a free consultation →</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© <span data-year>2026</span> {SITE_NAME}. All rights reserved.</span>
        <span>CPA &amp; MBA advisory · Serving clients Canada-wide</span>
      </div>
    </div>
  </footer>"""


def layout(*, title, description, body, active, canonical_file,
           jsonld=None, og_type="website") -> str:
    canonical = BASE_URL + "/" + ("" if canonical_file == "index.html" else canonical_file)
    schema = ""
    if jsonld:
        blocks = jsonld if isinstance(jsonld, list) else [jsonld]
        for b in blocks:
            schema += ('  <script type="application/ld+json">'
                       + json.dumps(b, ensure_ascii=False) + "</script>\n")
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}" />
  <link rel="canonical" href="{canonical}" />
  <meta name="theme-color" content="#0b2545" />
  <meta name="robots" content="index, follow" />

  <!-- Open Graph / social -->
  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="{escape(SITE_NAME)}" />
  <meta property="og:title" content="{escape(title)}" />
  <meta property="og:description" content="{escape(description)}" />
  <meta property="og:url" content="{canonical}" />
  <meta name="twitter:card" content="summary" />

  <link rel="icon" href="favicon.svg" type="image/svg+xml" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css" />
{schema}</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">{nav_html(active)}
  </header>

  <main id="main">
{body}
  </main>
{footer_html()}
  <script src="script.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Reusable inline SVG icons (kept tiny + consistent across pages).
# ---------------------------------------------------------------------------
ICON = {
    "phone":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
    "menu":   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>',
    "check":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>',
    "arrow":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
    "calc":   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="10" x2="8" y2="10"/><line x1="12" y1="10" x2="12" y2="10"/><line x1="16" y1="10" x2="16" y2="10"/><line x1="8" y1="14" x2="8" y2="14"/><line x1="12" y1="14" x2="12" y2="14"/><line x1="16" y1="14" x2="16" y2="18"/><line x1="8" y1="18" x2="12" y2="18"/></svg>',
    "book":   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
    "chart":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/><line x1="3" y1="20" x2="21" y2="20"/></svg>',
    "rocket": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/><path d="M12 15l-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/><path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
    "clock":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "tag":    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><line x1="7" y1="7" x2="7" y2="7"/></svg>',
    "leaf":   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10z"/><path d="M2 21c0-3 1.85-5.36 5.08-6"/></svg>',
    "users":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "pin":    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "mail":   '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 5L2 7"/></svg>',
    "chev":   '<svg class="chev" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>',
    "star":   "★",
}


def render_partial(text: str) -> str:
    """Replace {{ICON.name}} and {{KEY}} tokens inside a partial."""
    repl = {
        "{{EMAIL}}": EMAIL,
        "{{PHONE_HUMAN}}": PHONE_HUMAN,
        "{{PHONE_TEL}}": PHONE_TEL,
        "{{PERSON_NAME}}": PERSON_NAME,
        "{{SITE_NAME}}": SITE_NAME,
        "{{TAGLINE}}": TAGLINE,
    }
    for k, v in repl.items():
        text = text.replace(k, v)
    for name, svg in ICON.items():
        text = text.replace("{{ICON." + name + "}}", svg)
    return text


def areas_grid_html() -> str:
    out = []
    for c in CITIES:
        out.append(
            f'<a class="area-link" href="{city_slug(c["name"])}">'
            f'<span>{c["name"]}, {c["abbr"]}</span>{ICON["arrow"]}</a>'
        )
    return "\n        ".join(out)


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------
MAIN_PAGES = [
    {"file": "index.html",    "partial": "home.html",     "active": "index.html",
     "title": f"{SITE_NAME} | Tax, Accounting & CFO Advisory Across Canada",
     "desc":  "Canadian CPA & MBA helping individuals and businesses with personal "
              "& corporate tax, bookkeeping, fractional CFO and strategy. Fixed fees, "
              "fast replies, serving clients across Canada.",
     "jsonld_org": True},
    {"file": "services.html", "partial": "services.html",  "active": "services.html",
     "title": f"Services — Tax, Bookkeeping, CFO & Strategy | {SITE_NAME}",
     "desc":  "Personal & corporate tax, accounting & bookkeeping, fractional CFO "
              "advisory and business strategy from a Canadian CPA & MBA. Transparent "
              "fixed-fee packages."},
    {"file": "about.html",    "partial": "about.html",     "active": "about.html",
     "title": f"About {PERSON_NAME}, CPA, MBA | Your Trusted Canadian Advisor",
     "desc":  f"Meet {PERSON_NAME}, a Chartered Professional Accountant (CPA) and MBA "
              "combining rigorous accounting with real business strategy for clients "
              "across Canada."},
    {"file": "areas.html",    "partial": "areas.html",     "active": "areas.html",
     "title": f"Service Areas — CPA Serving All of Canada | {SITE_NAME}",
     "desc":  "Cloud-based CPA & advisory services for clients in Toronto, Vancouver, "
              "Calgary, Montreal, Ottawa and every province across Canada.",
     "jsonld_org": True},
    {"file": "contact.html",  "partial": "contact.html",   "active": "contact.html",
     "title": f"Contact & Free Consultation | {SITE_NAME}",
     "desc":  "Book a free, no-obligation consultation with a Canadian CPA & MBA. "
              "Email, call, or send a message and get a reply within one business day."},
]


def build():
    written = []

    # Main pages
    for p in MAIN_PAGES:
        raw = (PAGES_DIR / p["partial"]).read_text(encoding="utf-8")
        body = render_partial(raw).replace("{{AREAS_GRID}}", areas_grid_html())
        jsonld = org_jsonld() if p.get("jsonld_org") else None
        html = layout(title=p["title"], description=p["desc"], body=body,
                      active=p["active"], canonical_file=p["file"], jsonld=jsonld)
        (ROOT / p["file"]).write_text(html, encoding="utf-8")
        written.append(p["file"])

    # City pages (from one template)
    tpl = (PAGES_DIR / "_city.html").read_text(encoding="utf-8")
    for c in CITIES:
        body = render_partial(
            tpl.replace("{{CITY}}", c["name"])
               .replace("{{PROV}}", c["prov"])
               .replace("{{ABBR}}", c["abbr"])
        )
        file = city_slug(c["name"])
        title = f"CPA in {c['name']}, {c['abbr']} — Tax, Accounting & CFO | {SITE_NAME}"
        desc = (f"Looking for a CPA in {c['name']}? {PERSON_NAME}, CPA, MBA provides "
                f"personal & corporate tax, bookkeeping and CFO advisory to "
                f"{c['name']} individuals and businesses. Free consultation.")
        html = layout(title=title, description=desc, body=body, active="areas.html",
                      canonical_file=file, jsonld=city_jsonld(c), og_type="profile")
        (ROOT / file).write_text(html, encoding="utf-8")
        written.append(file)

    # sitemap.xml
    urls = [m["file"] for m in MAIN_PAGES] + [city_slug(c["name"]) for c in CITIES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        loc = f"{BASE_URL}/" + ("" if u == "index.html" else u)
        pri = "1.0" if u == "index.html" else "0.8"
        sm.append(f"  <url><loc>{loc}</loc><priority>{pri}</priority></url>")
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    written.append("sitemap.xml")

    # robots.txt
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + BASE_URL + "/sitemap.xml\n",
        encoding="utf-8")
    written.append("robots.txt")

    print(f"Built {len(written)} files:")
    for w in written:
        print("  •", w)


if __name__ == "__main__":
    build()
