# Marketing Plan — Spencer Leveque, CPA, MBA

A practical, do-it-in-order growth plan for a remote-first Canadian CPA & MBA
practice. It's written so you can act on it without a marketing background.
Everything here is designed to make you **appear available everywhere in
Canada while working remotely — honestly, without fake offices.**

> **The golden rule for a regulated CPA:** market aggressively, but never
> deceptively. Don't invent physical addresses, fake reviews, or fake
> credentials. The strategies below get you the "local everywhere" feel the
> legitimate way — which also happens to rank better and convert better.

---

## 0) The 5-minute setup (do this first)

These make the website you already have fully live and "yours":

1. **Swap the contact details** if needed. They live in `tools/build.py`
   (`EMAIL`, `PHONE_HUMAN`, `PHONE_TEL`) and in `script.js` (`CONTACT_EMAIL`).
   > ⚠️ Your listed phone `386-414-6542` is a **US (Florida) area code**.
   > For a Canada-wide brand, get a free Canadian or toll-free number
   > (Google Voice-style services, or a VoIP like OpenPhone/Dialpad). It
   > builds trust and helps local SEO.
2. **Replace the sample testimonials** on the homepage with **real,
   permissioned** client quotes. Until you have them, delete that section
   (publishing invented reviews violates CPA advertising rules and the
   Competition Act).
3. **Add a real headshot** on the About page (see `about.html` comment). A
   face roughly doubles trust on a solo-practice site.
4. **Pick a booking tool** (below) and replace the "Book a free consult"
   links with your booking URL.
5. **Publish it free** (see "Hosting" at the bottom).

---

## 1) Positioning & promise

**One-line positioning:** *A Canadian CPA who also thinks like a CFO — clear
advice, fixed fees, fast replies, anywhere in Canada.*

**Why this wins:** most solo accountants sell "tax returns." You sell
*outcomes* (keep more, decide better) backed by two credentials (CPA + MBA)
that very few competitors pair. The remote model is a **feature** ("top-tier
CPA regardless of your postal code"), not something to hide or apologize for.

**Differentiators to repeat everywhere:** CPA + MBA in one · fixed transparent
fees · 1-business-day replies · 100% secure/cloud/paperless · proactive
year-round (not seasonal).

---

## 2) Ideal clients (who to chase first)

Rank by profitability and how easy they are to serve remotely:

| Segment | Why target | Lead offer |
|---|---|---|
| **Incorporated small businesses** (1–20 staff) | Recurring monthly revenue, needs tax+books+advice | "Small Business" package |
| **Self-employed / freelancers / contractors** | High volume, simple, refer friends | Personal + sole-prop tax |
| **Startups & founders** | High value, MBA fit, word-of-mouth in tight networks | Strategy + fractional CFO |
| **Professionals (medicine, law, trades, realtors)** | Incorporation + tax planning, high income | Incorporation + tax planning |
| **Rental / investment property owners** | Recurring, straightforward | Personal tax + planning |

Pick **one** segment to lead with for the first 90 days so your content and
ads stay focused. Recommended: **incorporated small businesses** (best
lifetime value + recurring revenue).

---

## 3) Offer & pricing strategy (the "lucrative" part)

- **Anchor with fixed-fee packages** (already on the site). Fixed fees beat
  hourly: clients prefer certainty and you stop discounting your own time.
- **Sell recurring, not one-off.** Monthly bookkeeping + advisory retainers
  create predictable income and far higher lifetime value than April-only
  returns. Push the monthly "Small Business" package as your default.
- **Three-tier "good/better/best"** framing makes the middle option feel
  obvious — that's why the middle pricing card is highlighted.
- **Bundle the consult as a free lead magnet**, then convert to a fixed quote.
- **Annual prepay discount** (e.g., 1 month free if paid yearly) improves cash
  flow and locks in clients.
- **Raise prices yearly** for new clients; grandfather the good ones.

---

## 4) The local-everywhere engine (your #1 priority)

This is how you "appear in all areas" the right way. Do these in order:

### 4a. Google Business Profile (GBP) — the single highest-ROI move
- Create a **free** Google Business Profile and choose **"I deliver goods and
  services to my customers"** → this makes you a **Service-Area Business
  (SAB)**. Google then **hides your address** and lets you **list the regions
  you serve** — literally the built-in, policy-compliant way to "be remote but
  appear in all areas."
- Set service areas to your top metros + provinces (Toronto, Vancouver,
  Calgary, Ottawa, Montreal, etc.).
- Category: *Accountant* / *Certified Public Accountant* / *Tax Preparation
  Service*. Fill out services, hours, description, and add photos (your logo,
  headshot, a workspace shot).
- **Reviews are the ranking fuel.** After every happy engagement, send a
  one-click Google review link. Aim for a steady trickle (2–4/month). Reply to
  every review.
- Post weekly "Google Posts" (tax tips, deadlines) — free visibility.

### 4b. City landing pages (already built)
- The site ships with SEO pages for 14 cities (`cpa-toronto.html`, etc.),
  each with city-specific copy, titles, and `LocalBusiness` schema. Add more
  cities by editing the `CITIES` list in `tools/build.py` and re-running
  `python3 tools/build.py`.
- These rank for "CPA in [city]" / "[city] accountant" searches without any
  fake address — they describe service availability, not a storefront.

### 4c. On-page SEO (already done, keep it up)
- Unique title + meta description per page, canonical tags, `sitemap.xml`,
  `robots.txt`, and JSON-LD structured data are all built in.
- **Submit your sitemap** in [Google Search Console](https://search.google.com/search-console)
  (free) and [Bing Webmaster Tools](https://www.bing.com/webmasters).

### 4d. Citations & directories (consistency matters)
- List your **identical** Name / Phone / Email on: your provincial CPA
  directory, LinkedIn, Yelp, Yellow Pages, Clutch, and a few startup/SMB
  directories. Consistency boosts local rankings.

### 4e. Target keyword map
| Page | Primary keyword |
|---|---|
| Home | "Canadian CPA online", "remote accountant Canada" |
| Services | "corporate tax accountant", "fractional CFO Canada" |
| City pages | "CPA in [city]", "[city] accountant", "[city] tax accountant" |
| About | "CPA MBA advisor" |
| Blog posts | long-tail questions (see §6) |

---

## 5) Paid ads (optional accelerant once the basics are live)

- **Google Search Ads** convert best because intent is high. Start tiny:
  $15–25/day on a single campaign.
  - Campaign per service or per city cluster; tight ad groups.
  - Keywords: `cpa in toronto`, `corporate tax accountant calgary`,
    `online accountant canada`, `fractional cfo`.
  - Add **negative keywords**: `jobs`, `salary`, `free`, `courses`, `intuit`.
  - Send clicks to the **matching city/service page**, not the homepage.
  - Sample ad copy:
    > **CPA in {City} — Tax, Books & CFO Advice**
    > Fixed fees. 1-day replies. 100% online. CPA + MBA.
    > Book your free 20-minute consult today.
- **Seasonality:** ramp spend Jan–Apr (personal tax) and around fiscal
  year-ends; trim in summer.
- Track conversions (form sends, calls, bookings) so you know cost-per-lead.

---

## 6) Content marketing (compounding, free traffic)

Add a simple `blog/` later, or post on LinkedIn first. Publish **2 posts/month**
answering real client questions — this is what ranks long-term:

- "Salary vs. dividends for Canadian incorporated business owners"
- "Tax deductions self-employed Canadians miss every year"
- "When should I incorporate in Canada?"
- "Year-end tax checklist for small businesses"
- "How a fractional CFO pays for itself"
- "GST/HST: do I need to register?"

Each post = an SEO asset + something to share on LinkedIn + an email to your
list. Repurpose one post into 3–4 LinkedIn posts.

---

## 7) Social & authority (LinkedIn-led)

- **LinkedIn is your channel** (B2B, professionals, founders). Post 2–3×/week:
  one tip, one client win (anonymized/permissioned), one personal/POV post.
- Optimize your LinkedIn headline: *"CPA, MBA | Tax, accounting & CFO advisory
  for Canadian businesses | Fixed fees, fully remote."*
- Light touch elsewhere: a basic Instagram/Facebook page for credibility and
  reviews; you don't need to be everywhere.

---

## 8) Referral & partnership engine (cheapest clients you'll ever get)

- **Ask happy clients** directly: "Who else do you know who dreads tax season?"
  Consider a thank-you/referral incentive where permitted by CPA rules.
- **Build 5–10 referral partners** who serve the same clients but don't
  compete: business lawyers, bankers/lenders, bookkeepers (for overflow/tax),
  insurance advisors, realtors, fractional marketers, business coaches. Offer
  reciprocal referrals.
- **Niche communities:** local BIAs, chambers of commerce, startup hubs,
  industry associations, founder Slack/Discord groups.

---

## 9) Lead magnets & email nurture

- **Lead magnets** (free PDF in exchange for an email): "Canadian Small
  Business Year-End Tax Checklist", "12 Deductions Freelancers Miss",
  "Incorporation Decision Guide."
- Capture emails with a free form tool (below) and send a **monthly email**:
  one tip + one deadline reminder + a soft CTA. Tax-deadline reminder emails
  alone win back lapsed clients.

---

## 10) Make the website capture leads automatically

The contact form currently opens a pre-filled email (zero setup, works today).
To get submissions straight to your inbox/CRM, wire up a **free form backend**
(~5 minutes, no server):

- **Formspree** (formspree.io) or **Web3Forms** or **Netlify Forms**.
- Replace the `<form id="contact-form">` action with the service's endpoint,
  or follow their copy-paste snippet. Then leads arrive without the visitor
  needing their own mail app.

**Booking:** add a free **Calendly** / **Cal.com** / **Google Appointment
Schedule** link and point every "Book a free consult" button at it. Online
self-booking dramatically lifts conversion.

**Speed-to-lead:** reply within minutes during business hours. The first
responder usually wins the client.

---

## 11) Measure what matters (KPIs)

Track monthly in a simple spreadsheet:

- Website visitors (Google Analytics 4 / Plausible — both free tiers)
- Leads (form sends + calls + bookings)
- Lead → client conversion rate
- Cost per lead (if running ads)
- New recurring (monthly) revenue added
- Reviews collected & average rating

Set **one goal per quarter** (e.g., "5 new monthly-retainer clients").

---

## 12) 90-day launch calendar

**Weeks 1–2 — Foundation**
- Publish the site (free hosting). Swap contact details + add headshot.
- Replace/remove sample testimonials.
- Set up Google Business Profile as a Service-Area Business.
- Set up Google Search Console + submit `sitemap.xml`.
- Add a booking link (Calendly/Cal.com) and a form backend (Formspree).

**Weeks 3–4 — Visibility**
- Build NAP citations (CPA directory, LinkedIn, Yelp, YP, etc.).
- Optimize LinkedIn profile; start posting 2–3×/week.
- Ask your first 5 clients for Google reviews.
- Write 1 lead-magnet PDF; add a download/email capture.

**Month 2 — Demand**
- Publish 2 blog/LinkedIn articles (from §6 list).
- Launch a small Google Search Ads test ($15–25/day) to 2–3 city pages.
- Reach out to 10 potential referral partners.
- Send your first monthly email.

**Month 3 — Optimize**
- Double down on whichever channel produced the cheapest leads.
- Add 3–5 more city pages for any regions sending traffic.
- Collect more reviews; refresh testimonials with real ones.
- Review KPIs; set next quarter's single goal.

---

## 13) Budget options

| Tier | Monthly | What you do |
|---|---|---|
| **Bootstrap ($0)** | $0 | GBP + reviews, LinkedIn, free hosting, content, referrals |
| **Lean (~$100–400)** | domain + small Google Ads test + booking/email tools |
| **Growth ($500–2,000+)** | scale ads, hire help for content/admin, premium tools |

Start Bootstrap. Reinvest your first clients' fees into the Lean tier.

---

## 14) Compliance & ethics checklist (protect your license)

- ✅ No fabricated physical offices or addresses.
- ✅ No fake or incentivized-for-positivity reviews; only real, permissioned
  testimonials.
- ✅ No guarantees of specific refund/tax outcomes ("save you money" is fine;
  "guaranteed $X refund" is not).
- ✅ Follow your provincial CPA body's advertising / professional conduct
  rules and use of the CPA designation.
- ✅ CASL-compliant email: get consent, identify yourself, include an
  unsubscribe link.
- ✅ Privacy: a short privacy note on how you handle client data (PIPEDA).
- ✅ Keep professional liability insurance current and mention it honestly.

---

## Hosting the site for free

It's plain static files, so hosting is free and simple:

- **GitHub Pages:** Repo → Settings → Pages → deploy from your branch. Your
  site goes live at `https://<username>.github.io/<repo>/`.
- **Netlify / Cloudflare Pages / Vercel:** drag-and-drop the folder or connect
  the repo; free tier is plenty and gives you a custom domain + HTTPS.
- **Custom domain:** buy one (~$15/yr), e.g. `spencerlevequecpa.ca`, and point
  it at your host. Then set `BASE_URL` in `tools/build.py` to that domain and
  re-run the build so canonical tags + sitemap match.

---

*Built to be self-serve. Work top-to-bottom; you do not need to do everything
at once. The Foundation + Google Business Profile steps alone will start
generating enquiries.*
