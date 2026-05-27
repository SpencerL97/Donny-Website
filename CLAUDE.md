# CLAUDE.md

Guidance for AI assistants (and humans) working in this repository.

## What this project is

A **marketing website for Spencer Leveque, CPA, MBA** — a remote-first Canadian
accounting & advisory practice selling four service lines (personal & corporate
tax, accounting & bookkeeping, fractional CFO/advisory, and business strategy/
startups) to clients **across all of Canada**. The repo also contains a written
growth plan, `MARKETING-PLAN.md`.

The owner is **non-technical**. Keep things simple, explain changes in plain
language, and don't introduce tools/frameworks/build steps that require setup
unless explicitly asked.

## Positioning & important constraints

- **Remote-first, nationwide.** Present the practice as serving every province
  and territory. Lean into "local feel everywhere" via per-city landing pages.
- **Honest marketing only.** This is a regulated CPA. Do **not** fabricate
  physical office addresses, fake reviews/testimonials, fake credentials, or
  guaranteed tax outcomes. The "appear in all areas" goal is met legitimately
  through city service-area pages + Google Business Profile's service-area
  setting — never fake locations.
- Homepage testimonials are **clearly-marked samples** to be replaced with real,
  permissioned quotes before launch. Don't present them as real.

## Tech stack

- **Plain HTML, CSS, and JavaScript.** No frameworks, no npm, no bundler.
- A small **Python generator** (`tools/build.py`) assembles the pages from a
  shared layout + content partials so the header/footer/SEO stay consistent and
  the city pages aren't hand-duplicated. **Its output is committed static HTML
  — the site needs neither Python nor the generator to be viewed or hosted.**
- Fonts: Google Fonts (Fraunces + Inter) with system-font fallbacks.

Do **not** add React/Next/a server unless the owner explicitly asks.

## Project structure

```
Donny-Website/
  index.html services.html about.html areas.html contact.html  # built core pages
  cpa-<city>.html      # built city landing pages (generated)
  styles.css           # all styling; brand tokens in :root at the top
  script.js            # mobile nav, FAQ accordion, contact form, scroll-reveal
  favicon.svg          # SL monogram icon
  sitemap.xml robots.txt  # generated for SEO
  MARKETING-PLAN.md    # the growth playbook
  README.md            # plain-language owner guide
  tools/
    build.py           # generator: shared layout, config, CITIES, sitemap
    pages/             # editable page CONTENT (home/services/about/areas/contact + _city template)
```

## How to build / view / publish

- **Build (after editing source):** `python3 tools/build.py` — regenerates all
  `*.html` pages + `sitemap.xml` + `robots.txt` in the project root.
- **View:** open `index.html`, or run `python3 -m http.server 8000` →
  <http://localhost:8000>.
- **Publish (free):** GitHub Pages (Settings → Pages), or Netlify/Cloudflare
  Pages/Vercel. See `MARKETING-PLAN.md` → "Hosting the site for free".

## Editing model (read before changing content)

Two valid ways to edit:

1. **Source + rebuild (preferred for anything shared).** Page bodies live in
   `tools/pages/*.html`; the shared header/footer/`<head>`/SEO and all
   site-wide settings live in `tools/build.py`. Edit there, then run the build.
   Tokens like `{{EMAIL}}`, `{{PHONE_HUMAN}}`, `{{ICON.name}}`, `{{AREAS_GRID}}`
   are substituted at build time.
2. **Direct HTML edits.** The generated `*.html` files are plain and editable,
   but the header/footer are duplicated across every page — a regenerate will
   overwrite direct edits to built files. Prefer editing the partials.

### Common tasks
- **Change contact info:** edit `EMAIL` / `PHONE_HUMAN` / `PHONE_TEL` in
  `tools/build.py` **and** `CONTACT_EMAIL` in `script.js`, then rebuild.
- **Add/remove a city:** edit the `CITIES` list in `tools/build.py`, rebuild.
  Slugs are `cpa-<city>.html`; nav/footer/sitemap update automatically.
- **Restyle:** colors and type are CSS variables in `:root` at the top of
  `styles.css`. The brand is deep navy (`--navy`) + premium gold (`--gold`).
- **Set the live domain:** update `BASE_URL` in `tools/build.py` so canonical
  tags + sitemap match, then rebuild.
- **Capture leads automatically:** the contact form opens a pre-filled email
  by default; swap to Formspree/Netlify Forms for inbox/CRM delivery
  (see `MARKETING-PLAN.md`, §10).

## Conventions

- Vanilla HTML/CSS/JS only; no dependencies or build steps beyond the optional
  Python generator.
- Keep copy in plain, client-friendly language — the audience is prospects, not
  accountants.
- Progressive enhancement: content must be visible without JS. The scroll-reveal
  animation is gated behind a `.js` class added by `script.js`; never hide
  content in a way that breaks when JS is off.
- Accessibility: keep the skip link, `aria-current` on the active nav item,
  focus-visible styles, and `aria-expanded` on the menu/FAQ toggles.
- Keep titles/meta descriptions unique per page and update `sitemap.xml` via the
  build (don't hand-edit it).

## After making changes

- Run `python3 tools/build.py` if you touched source/partials/config.
- Serve locally and confirm: pages load, the mobile menu opens, the FAQ
  accordion toggles, and the contact form composes an email.
- Keep all marketing claims truthful and compliant with CPA advertising rules.
- Commit with clear, plain-language messages.
