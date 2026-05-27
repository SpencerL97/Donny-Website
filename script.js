// ===========================================================================
// CONFIG — the only line most people will ever need to change.
//
// "demo" works out of the box but ONLY for the symbol IBM.
// To look up any stock, get a FREE key (takes ~2 minutes) at:
//   https://www.alphavantage.co/support/#api-key
// then replace "demo" below with your key, e.g. const API_KEY = "ABC123XYZ";
// ===========================================================================
const API_KEY = "demo";

// Stocks shown as quick-pick buttons. IBM works with the demo key;
// the rest need your own free key (see above).
const POPULAR = ["IBM", "AAPL", "MSFT", "TSLA", "GOOGL", "AMZN"];

const API_URL = "https://www.alphavantage.co/query";

// --- Element references -----------------------------------------------------
const form = document.getElementById("search-form");
const input = document.getElementById("symbol-input");
const statusEl = document.getElementById("status");
const card = document.getElementById("quote-card");
const refreshBtn = document.getElementById("refresh-btn");
const banner = document.getElementById("setup-banner");
const chips = document.querySelector(".chips");

let currentSymbol = null;

// --- Setup -----------------------------------------------------------------
if (API_KEY === "demo") {
  banner.hidden = false;
}

POPULAR.forEach((sym) => {
  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = "chip";
  btn.textContent = sym;
  btn.addEventListener("click", () => loadQuote(sym));
  chips.appendChild(btn);
});

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const sym = input.value.trim().toUpperCase();
  if (sym) loadQuote(sym);
});

refreshBtn.addEventListener("click", () => {
  if (currentSymbol) loadQuote(currentSymbol);
});

// Show a live quote immediately so the page isn't empty on first load.
loadQuote("IBM");

// --- Core logic ------------------------------------------------------------
async function loadQuote(symbol) {
  symbol = symbol.toUpperCase();
  setStatus(`Loading ${symbol}…`);

  const url = `${API_URL}?function=GLOBAL_QUOTE&symbol=${encodeURIComponent(symbol)}&apikey=${API_KEY}`;

  try {
    const res = await fetch(url);
    if (!res.ok) throw new Error(`Network error (${res.status})`);
    const data = await res.json();

    // Alpha Vantage signals limits/restrictions with these keys.
    if (data.Information || data.Note) {
      if (API_KEY === "demo" && symbol !== "IBM") {
        setError(`The demo only supports IBM. Add a free API key to look up ${symbol}.`);
      } else {
        setError("Hit the API's usage limit. The free key allows a limited number of lookups per day — try again later.");
      }
      return;
    }
    if (data["Error Message"]) {
      setError(`Couldn't find "${symbol}". Double-check the ticker symbol.`);
      return;
    }

    const q = data["Global Quote"];
    if (!q || Object.keys(q).length === 0) {
      setError(`No data found for "${symbol}". Check the ticker and try again.`);
      return;
    }

    render(q);
    currentSymbol = symbol;
    setStatus("");
  } catch (err) {
    setError(`Something went wrong: ${err.message}`);
  }
}

// --- Rendering -------------------------------------------------------------
function render(q) {
  const price = Number(q["05. price"]);
  const change = Number(q["09. change"]);
  const changePct = q["10. change percent"]; // e.g. "-1.2409%"

  document.getElementById("q-symbol").textContent = q["01. symbol"];
  document.getElementById("q-price").textContent = formatMoney(price);

  const changeEl = document.getElementById("q-change");
  const pct = parseFloat(changePct).toFixed(2);
  const sign = change >= 0 ? "+" : "";
  changeEl.textContent = `${sign}${change.toFixed(2)} (${sign}${pct}%)`;
  changeEl.className = "change " + (change >= 0 ? "up" : "down");

  document.getElementById("q-open").textContent = formatMoney(Number(q["02. open"]));
  document.getElementById("q-high").textContent = formatMoney(Number(q["03. high"]));
  document.getElementById("q-low").textContent = formatMoney(Number(q["04. low"]));
  document.getElementById("q-prevclose").textContent = formatMoney(Number(q["08. previous close"]));
  document.getElementById("q-volume").textContent = Number(q["06. volume"]).toLocaleString("en-US");
  document.getElementById("q-day").textContent = q["07. latest trading day"];

  card.hidden = false;
}

// --- Small helpers ---------------------------------------------------------
function formatMoney(n) {
  return n.toLocaleString("en-US", { style: "currency", currency: "USD" });
}

function setStatus(msg) {
  statusEl.textContent = msg;
  statusEl.className = "status";
}

function setError(msg) {
  statusEl.textContent = msg;
  statusEl.className = "status error";
}
