# Spencer Leveque, CPA, MBA — marketing website

A professional, conversion-focused website to sell CPA & MBA services across
Canada, plus a complete [marketing plan](MARKETING-PLAN.md). It's plain HTML,
CSS and JavaScript — no accounts, no build tools required to view or host it.

## What's included

- **5 core pages:** Home, Services, About, Service Areas, Contact.
- **14 city landing pages** (`cpa-toronto.html`, `cpa-vancouver.html`, …) so you
  show up for "CPA in [city]" searches across the country — without any fake
  office. Add more cities anytime (see below).
- **SEO built in:** unique titles/descriptions, Open Graph tags, `sitemap.xml`,
  `robots.txt`, and structured data (JSON-LD) that lists every area you serve.
- **A working contact form** that opens a pre-filled email (no server needed),
  plus a free 20-minute consultation call-to-action throughout.
- **A full marketing plan:** `MARKETING-PLAN.md` — a step-by-step, do-it-in-order
  growth playbook (Google Business Profile, local SEO, ads, referrals, etc.).

## See the website

**Quickest:** double-click `index.html` to open it in your browser.

**Recommended** (so links and fonts behave): from this folder run
```
python3 -m http.server 8000
```
then open <http://localhost:8000>.

## Make it yours (a 5-minute checklist)

1. **Contact details** — change once in `tools/build.py` (`EMAIL`,
   `PHONE_HUMAN`, `PHONE_TEL`) and in `script.js` (`CONTACT_EMAIL`), then
   re-run `python3 tools/build.py`.
   > ⚠️ The phone number on file (`386-414-6542`) is a **US (Florida)** area
   > code. A Canadian or toll-free number suits a Canada-wide brand better.
2. **Testimonials** — the homepage ships with **sample** quotes so you can see
   the design. Replace them with **real, permissioned** client testimonials
   (or delete the section) before going live. Publishing invented reviews
   breaks CPA advertising rules.
3. **Photo** — add a real headshot on the About page (instructions are in an
   HTML comment inside `about.html` / `tools/pages/about.html`).
4. **Booking link** — add a free Calendly/Cal.com link and point the "Book a
   free consult" buttons at it (see the marketing plan, §10).
5. **Publish it** — free options in `MARKETING-PLAN.md` ("Hosting the site").

## Editing content

You have two easy options:

- **Edit the built `.html` files directly.** They're plain HTML — change any
  text you like. (Note: shared bits like the menu/footer live in every page.)
- **Edit the source + rebuild (recommended for shared changes).** Page content
  lives in `tools/pages/*.html`; the shared header/footer/SEO live in
  `tools/build.py`. After editing, run:
  ```
  python3 tools/build.py
  ```
  This regenerates all the pages + `sitemap.xml` so nothing drifts out of sync.

## Add a new city page

1. Open `tools/build.py` and add a line to the `CITIES` list, e.g.
   `{"name": "Victoria", "prov": "British Columbia", "abbr": "BC"},`
2. Run `python3 tools/build.py`. A fully-built, SEO-ready `cpa-victoria.html`
   appears and is added to the menu/footer/sitemap automatically.

## File guide

```
index.html, services.html, about.html, areas.html, contact.html  ← core pages
cpa-*.html            ← generated city landing pages
styles.css            ← all styling (brand colors live at the top in :root)
script.js             ← menu, FAQ, contact form, animations
favicon.svg           ← site icon
sitemap.xml, robots.txt ← generated for search engines
MARKETING-PLAN.md     ← your growth playbook
tools/build.py        ← the generator (shared layout + city pages)
tools/pages/*.html    ← editable page content (source)
```

## Good to know

- The site works with no internet and no accounts. Fonts come from Google
  Fonts when online, with clean system-font fallbacks when offline.
- All "Book a free consult" buttons currently go to the Contact page; swap in
  a booking link whenever you're ready.
- This is marketing material — keep claims truthful and follow your provincial
  CPA body's advertising rules (see the compliance checklist in the plan).
