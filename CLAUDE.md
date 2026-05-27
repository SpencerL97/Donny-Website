# CLAUDE.md

Guidance for AI assistants (and humans) working in this repository.

## What this project is

**Donny's Stocks** — a small website that shows **real-time stock prices** pulled live
from a stock-data API. A visitor types a ticker symbol (like `AAPL`) or clicks a
popular stock, and the page displays the current price, the day's change, and key
stats (open, high, low, previous close, volume).

The owner is **non-technical**. Keep everything simple, explain changes in plain
language, and avoid introducing tools or concepts that require setup unless asked.

## Tech stack

- **Plain HTML, CSS, and JavaScript.** No frameworks, no build step, no `npm install`.
- The site is just static files. Anything that can serve files (or a browser opening
  the file directly) can run it.
- Real-time data comes from the **Alpha Vantage** API, called directly from the browser
  with `fetch()`.

This stack was chosen deliberately for simplicity. Do **not** add React, a bundler, or
a Node server unless the owner explicitly asks — see "Future upgrade path" below.

## Project structure

```
Donny-Website/
  index.html   # Page layout: header, search box, popular-stock chips, quote card
  styles.css   # All styling (dark theme, responsive)
  script.js    # Fetches data from the API and fills in the page
  CLAUDE.md    # This file
  README.md    # Plain-language "how to view the site" guide for the owner
```

There is no other hidden configuration. What you see is what runs.

## How to run / view it

- **Quickest:** open `index.html` in a web browser.
- **Recommended (avoids browser file restrictions):** from the project folder run
  `python3 -m http.server 8000`, then open `http://localhost:8000` in a browser.
- **Publish it free:** this is a GitHub repo, so it can be hosted with **GitHub Pages**
  (Repo → Settings → Pages → deploy from the `main` branch). No other hosting needed.

## The stock data API (important)

- Provider: **Alpha Vantage** (`https://www.alphavantage.co/`).
- Endpoint used: `GLOBAL_QUOTE` — returns the latest price + day stats for one symbol.
- The API key lives in **one place**: the `API_KEY` constant at the top of `script.js`.
- It ships with the value `"demo"`, which returns **live data for IBM only**. This lets
  the site work the instant it's opened, with zero setup.
- To look up **any** stock, the owner gets a **free** key (~2 minutes) at
  <https://www.alphavantage.co/support/#api-key> and pastes it in place of `"demo"`.
- **Free-tier limit:** ~25 lookups/day. Because of this, the site does **not**
  auto-refresh on a timer — it fetches only on search, on a popular-chip click, or when
  the user clicks the "Refresh" button. Keep it that way unless the owner upgrades.

### Response shape (so you can edit `script.js` safely)

`GLOBAL_QUOTE` returns `{ "Global Quote": { ... } }` with string fields like
`"05. price"`, `"09. change"`, `"10. change percent"`, `"02. open"`, etc.
The code also checks for `Information`/`Note` (usage limit or demo restriction),
`Error Message` (bad symbol/call), and an empty `Global Quote` (symbol not found).
If you change providers, update both the URL building and this parsing in `script.js`.

## Conventions

- **Vanilla JS only** — no frameworks, no libraries, no build tooling.
- Keep the API key as a single clearly-labeled constant at the top of `script.js`.
- Element lookups are by `id`; if you add UI, give it an `id` and reference it the same
  way the existing code does.
- Always handle the three failure cases when touching data code: usage-limit/demo,
  bad symbol, and network error. Show a friendly message via `setError(...)`.
- Money is formatted with `formatMoney()`; reuse it rather than re-formatting inline.
- Plain, human-readable copy in the UI — the audience isn't technical.

## Common tasks

- **Add/remove a popular stock button:** edit the `POPULAR` array in `script.js`.
- **Change the default stock shown on load:** edit the `loadQuote("IBM")` call near the
  bottom of `script.js`.
- **Turn on auto-refresh:** add a `setInterval` that calls `loadQuote(currentSymbol)`.
  Only do this with a real API key and a sensible interval (e.g. 60s) — it will burn
  through the free 25/day limit otherwise.
- **Restyle:** colors live as CSS variables in `:root` at the top of `styles.css`.
- **Swap the API provider:** change `API_URL`, the URL in `loadQuote()`, and the parsing
  in `render()` / the limit checks. Update this file's "API" section to match.

## Known limitations / future upgrade path

- The API key is visible in `script.js` (it's sent from the browser). This is fine for a
  free, rate-limited hobby key. For production you'd hide it behind a small server.
- Free tier is ~25 lookups/day. Heavier use needs a paid key or a different provider.
- **Upgrade path** (only if the owner asks): move to a small framework (e.g. Next.js) so
  the API key can be kept server-side via an API route, add charts/history, persist a
  watchlist, and enable safe auto-refresh.

## Working in this repo

- Commit with clear, plain-language messages.
- Don't add dependencies, config files, or build steps without being asked.
- After changing UI or data behavior, serve the site locally and confirm the IBM quote
  still loads and errors display nicely before considering the task done.
