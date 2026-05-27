# Donny's Stocks

A simple website that shows **real-time stock prices**. Type a ticker symbol (like
`AAPL`) or click a popular stock to see its current price and how it's moving today.

## How to see the website

**Option 1 — just open it**
Double-click `index.html` to open it in your web browser.

**Option 2 — run a tiny local server (recommended)**
In a terminal, from this folder, run:

```
python3 -m http.server 8000
```

Then open <http://localhost:8000> in your browser.

## Looking up stocks other than IBM

Out of the box the site shows live data for **IBM** using a shared "demo" key.
To look up any other stock:

1. Get a **free** API key (takes about 2 minutes): https://www.alphavantage.co/support/#api-key
2. Open `script.js` and find the line near the top that says:
   ```
   const API_KEY = "demo";
   ```
3. Replace `"demo"` with your key, e.g. `const API_KEY = "YOUR_KEY_HERE";`
4. Save the file and refresh the page.

## Good to know

- Prices come from [Alpha Vantage](https://www.alphavantage.co/) and may be slightly
  delayed. This site is for information only — it is not financial advice.
- The free key allows a limited number of lookups per day, so the page refreshes only
  when you search or click "Refresh".
