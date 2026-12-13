# Data, Execution and Operations Stack for a One-Person Quant Operation (Singapore, Alpaca paper, no Yahoo)

Method note: researched 2026-12-13. Direct page fetches of docs.alpaca.markets, tiingo.com and other vendor sites were blocked by this session's network policy (DNS failure), so findings come from web-search result extracts of official pages plus secondary sources. Every number below should be treated as "verify on the live page before relying on it". Where sources conflict, both versions are given.

## 1. Alpaca paper trading and Market Data API: what you get free, limits, order types, fill realism, auth, SDK

### Takeaway
A free Alpaca paper account gives a usable daily-bar stack: REST bars back to 2016, a free tier that is real-time IEX-only (~2.5% of US volume) with full SIP data only once it is older than 15 minutes, an explicit `adjustment` parameter for splits/dividends/spin-offs, and the full set of order types. Paper fills are a quote-based simulation (buy at ask, sell at bid, no market impact, random partial fills, no dividends), so the paper P&L will be biased optimistic for anything not tiny and liquid. For a once-a-day job that uses yesterday's close, the 15-minute SIP restriction does not matter in practice.

### Cited Findings
**Market data plans and feeds**
- Free (Basic) plan equities real-time data comes from IEX only; Alpaca describes the free tier as IEX real time plus "15 mins delayed SIP" — [Alpaca: About Market Data API](https://docs.alpaca.markets/docs/about-market-data-api); [Alpaca market data getting started](https://docs.alpaca.markets/docs/market-data/getting-started/)
- On the free plan "historical" means older than 15 minutes; querying SIP data for the most recent 15 minutes returns an error — [Alpaca Historical Stock Data](https://docs.alpaca.markets/us/docs/historical-stock-data-1); [Alpaca Market Data FAQ](https://docs.alpaca.markets/us/docs/market-data-faq)
- Feed parameter: if `feed` is not specified the API defaults to full-market SIP for price/volume; `feed=iex` returns only trades that occurred on IEX — [Alpaca Historical Stock Data](https://docs.alpaca.markets/us/docs/historical-stock-data-1)
- IEX is "approximately ~2.5% of the market volume" (dated figure, from Alpaca docs and a 2021 Alpaca blog) — [Alpaca About Market Data API](https://docs.alpaca.markets/us/docs/about-market-data-api); [Alpaca blog: Market Data v2 beta update](https://alpaca.markets/blog/market-data-api-beta-update/)
- Historical data timeframe: "Since 2016" for both IEX and all US exchanges; Alpaca backfilled 2016–2020 trades/quotes/bars in 2021 — [Alpaca Historical Stock Data](https://docs.alpaca.markets/us/docs/historical-stock-data-1); [Alpaca blog](https://alpaca.markets/blog/market-data-api-beta-update/)
- Paid "Algo Trader Plus" plan: listed at $99/month, 10,000 REST calls/min, removes the recent-SIP restriction (figures from third-party aggregator apis.io; confirm on Alpaca) — [apis.io: Alpaca rate limits](https://apis.io/rate-limits/alpaca-markets/alpaca-markets-rate-limits/)
- Basic plan market-data REST limit reported as 200 requests/min (secondary source; not confirmed on an official page in this session) — [apis.io: Alpaca rate limits](https://apis.io/rate-limits/alpaca-markets/alpaca-markets-rate-limits/); official table at [Alpaca Rate Limits](https://docs.alpaca.markets/docs/rate-limits)
- Trading API responses carry `X-Ratelimit-Limit` (sample value 200), `X-Ratelimit-Remaining`, `X-Ratelimit-Reset`; trading limits are separate from data-plan limits (forum, ~2023) — [Alpaca forum: Executing Orders](https://forum.alpaca.markets/t/executing-orders/12029)
- Conflict: Alpaca docs say paper-only account holders "are only entitled to receive and make use of IEX market data"; forum staff say paper and live fills are based on full SIP regardless of data plan — [Alpaca Paper Trading docs](https://docs.alpaca.markets/docs/paper-trading); [Alpaca forum: paid account paper fills](https://forum.alpaca.markets/t/does-a-paid-account-give-more-accurate-paper-market-fills/14303)

**Corporate actions / adjustment**
- Bars `adjustment` options: `raw` (default), `split`, `dividend`, `spin-off`, `all`; may be comma-combined (e.g. `split,spin-off`) — [Alpaca reference: Historical bars](https://docs.alpaca.markets/us/reference/stockbars); [single-symbol bars](https://docs.alpaca.markets/us/reference/stockbarsingle-1)
- Omitting `adjustment` returns unadjusted (raw) data — [Alpaca reference: Historical bars](https://docs.alpaca.markets/us/reference/stockbars)
- 2026-11-02 changelog: `adjustment` now typed as an enum array; HTTP query format unchanged; unknown/empty/repeated keys return 400; generated clients typed as string must send a list — [Alpaca changelog 2026-11-02](https://docs.alpaca.markets/us/changelog/2026-11-02-adjustment-8f7882f)
- Spin-off adjustment added after a bug where spin-off ratios were treated as splits (changelog dated Oct 28, 2025) — [Alpaca changelog: adjust bars after spin-offs](https://docs.alpaca.markets/us/v1.1/changelog/optionally-adjust-bars-after-spin-offs)
- Users have reported split-adjusted bars not matching expectations (e.g. NVDA on SIP) and incorrect split ratios; no confirmed resolution found — [Alpaca forum: incorrect split ratios](https://forum.alpaca.markets/t/incorrect-historical-data-of-stock-split-ratios/17839); [forum: adjustment not working](https://forum.alpaca.markets/t/v2-api-bars-request-adjustment-not-working/12893)

**Paper account behaviour and fill realism**
- Default paper balance $100k; newer dashboard lets you create/delete paper accounts rather than reset (a "reset" effectively means new account and new keys) — [Alpaca Paper Trading](https://docs.alpaca.markets/docs/paper-trading); [TradersPost: Alpaca paper trading](https://blog.traderspost.io/article/alpaca-paper-trading)
- Paper trading "does NOT simulate dividends" — [Alpaca Paper Trading](https://docs.alpaca.markets/us/docs/paper-trading)
- Alpaca lists sources of paper-vs-live divergence: fill prices, fill assumptions, liquidity assumptions, return calculation methodology, market data sources — [Alpaca support: difference paper vs live](https://alpaca.markets/support/difference-paper-live-trading)
- Fills are based on real-time NBBO quotes (buy at ask, sell at bid); simulator "does not take into consideration volatility or liquidity"; a large order fills like a small one; partial fills are randomly generated to exercise algo handling — [Alpaca forum: paid account paper fills](https://forum.alpaca.markets/t/does-a-paid-account-give-more-accurate-paper-market-fills/14303); [Alpaca forum: partial fills on OPG](https://forum.alpaca.markets/t/recently-seeing-partial-fills-on-market-opg-order-s-p500-stocks/13906)
- Users report limit fills 50–260 s after price crossed; staff attribute to multiple partial fills, say no batching — [Alpaca forum: fill delays](https://forum.alpaca.markets/t/paper-trading-fill-delays-of-50-260-seconds-limit-orders-filled-minutes-after-price-crossed/18223)
- Third-party write-up says regulatory fees and queue position for non-marketable limits are not modelled (secondary) — [TradersPost: paper vs live](https://blog.traderspost.io/article/paper-trading-vs-live-results)
- Forum reports: paper environment did not apply some corporate actions such as splits (e.g. NVDA split issue) — [Alpaca forum: NVDA split](https://forum.alpaca.markets/t/paper-account-nvda-stock-split-issue/14412)
- PDT: orders generating a 4th day trade within 5 business days are rejected if net worth < $25,000 (older docs); PDT checks use end-of-day equity — [Alpaca Paper Trading (v1.1)](https://docs.alpaca.markets/us/v1.1/docs/paper-trading); [forum: PDT denial](https://forum.alpaca.markets/t/paper-account-trade-denied-due-to-pattern-day-trading-protection/12048)

**Order types**
- Market, limit, stop, stop-limit, trailing stop (`trail_percent` or `trail_price`); bracket (OTOCO) orders — [Alpaca: Placing Orders](https://docs.alpaca.markets/docs/orders-at-alpaca)
- Time in force: `day`, `gtc`, `opg`, `cls`, `ioc`, `fok`; OPG/CLS target opening/closing auctions — [Alpaca deprecated v2 orders reference](https://alpaca.markets/deprecated/docs/api-documentation/api-v2/orders)
- Extended hours: only limit orders with TIF day/gtc, via `extended_hours=true`; newer docs also describe overnight (8pm–4am ET) — [Alpaca: Placing Orders](https://docs.alpaca.markets/us/docs/orders-at-alpaca); [v1.4.2](https://docs.alpaca.markets/us/v1.4.2/docs/orders-at-alpaca)
- Notional/fractional: older docs restrict notional to market + day; a later changelog adds fractional/notional for stop, stop-limit and extended-hours limit orders — [deprecated v2 reference](https://alpaca.markets/deprecated/docs/api-documentation/api-v2/orders); [Alpaca changelog: fractional stop/limit ext hours](https://docs.alpaca.markets/us/v1.1/changelog/support-for-fractional-usd-stop-stop-limit-lct-stop-stop-limit-limit-with-extended-hours-orders)
- `client_order_id`: "Client unique order ID", max 128 chars (older v2 doc said 48); lookup via `get_order_by_client_id` — [Alpaca reference: get order by client order id](https://docs.alpaca.markets/us/reference/getorderbyclientorderid.md); [alpaca-py TradingClient](https://alpaca.markets/sdks/python/api_reference/trading/trading-client.html)

**Authentication and SDK**
- Headers `APCA-API-KEY-ID` and `APCA-API-SECRET-KEY`; paper base URL `https://paper-api.alpaca.markets`; market data on `data.alpaca.markets` — [Alpaca Authentication](https://docs.alpaca.markets/docs/authentication)
- alpaca-py: `TradingClient(key, secret, paper=True)` (must use paper keys); `StockHistoricalDataClient(key, secret)` has no paper flag — [alpaca-py Trading API](https://docs.alpaca.markets/docs/alpaca-py-trading-api); [alpaca-py GitHub](https://github.com/alpacahq/alpaca-py)

### Inferences
- For a daily-close strategy, request bars with `feed=sip` and `adjustment=all` (or split+dividend as needed) after the close; data older than 15 minutes is SIP-quality even on the free plan. Do not use `feed=iex` volume for liquidity/volume signals — it is ~2.5% of the tape.
- Because the 2026-11 enum change can break older clients, pin the alpaca-py version and add a smoke test that fetches one adjusted bar each run.
- Paper results will overstate performance for (a) large orders relative to ADV, (b) dividend-paying holdings in the opposite direction (missing dividends understates total return for long holders), and (c) anything sensitive to queue position. Track a separate "shadow" P&L computed from SIP close/open prices plus a conservative slippage+fee assumption, and compare to Alpaca paper fills.
- Use a deterministic `client_order_id` (e.g. `{strategy}-{date}-{symbol}-{side}`) so a re-run can look up an existing order before submitting; whether Alpaca rejects duplicates must be tested on paper.
- Singapore residency: paper-only accounts are email sign-up; this session did not verify Alpaca's live-account eligibility for Singapore residents.

### Gaps
- Official current Basic/Algo Trader Plus RPM numbers and Algo Trader Plus price could not be read directly (fetch blocked); 200/min and $99/month are from a secondary aggregator.
- Duplicate `client_order_id` behaviour (reject vs return existing) — not documented in sources found.
- Whether Alpaca bars include delisted symbols (survivorship) — not found.
- Whether paper accounts now apply splits correctly (forum reports are old).
- Current PDT treatment of paper accounts (and whether FINRA PDT rule changes in 2025–26 altered it) — not verified.

## 2. Reputable low-cost alternatives/complements for historical daily data

### Takeaway
For a solo operator, a sensible no-Yahoo stack is: Alpaca (SIP daily bars since 2016, free) for the tradable universe + Tiingo (free/$30 Power) or EODHD ($19.99) as an independent second source for cross-validation; Norgate (~USD 630–790/yr) or Sharadar if survivorship-bias-free backtests are needed; FRED, Ken French library and SEC EDGAR as free, authoritative macro/factor/fundamental sources. Free tiers of Massive (Polygon) and Alpha Vantage are too throttled for daily multi-symbol runs. Most retail plans are personal-use licences; commercial or redistribution use needs higher tiers.

### Cited Findings
**Tiingo**
- Free: 50 requests/hour, 1,000/day, 1 GB/month; Power: $30/month, 10,000/hour, 100,000/day, 40 GB/month — [Tiingo IEX API product page](https://api.tiingo.com/products/iex-api)
- Conflict: an adapter README citing Tiingo pricing gives Power as 5,000/hour and 50,000/day — [smartcontractkit Tiingo adapter README](https://www.github.com/smartcontractkit/external-adapters-js/blob/main/packages/sources/tiingo/README.md)
- Tiingo limits are hourly/daily/monthly bandwidth; it does not rate-limit per minute or second — [Tiingo API documentation](https://api.tiingo.com/documentation)

**Massive (formerly Polygon.io)**
- Free Basic: all US stock tickers, 5 API calls/min, 2 years history, end-of-day data; Starter $29/month, unlimited calls, 15-min delayed — [Massive pricing](https://massive.com/pricing)
- polygon.io redirects to massive.com; API and keys unchanged; rebrand dated Oct 30, 2025 by one source, early 2026 by another — [apicostcalc: Polygon/Massive rebrand](https://apicostcalc.com/blog/polygon-massive-rebrand-api-pricing.html)

**Alpha Vantage**
- Free: 25 requests/day; premium tiers reported at $49.99–$249.99/month for 75–1,200 requests/min (third-party trackers; some tiers reportedly removed) — [Alpha Vantage premium](https://alphavantage.co/premium); [apicostcalc: Alpha Vantage](https://apicostcalc.com/alpha-vantage.html); [getpulsesignal price history](https://getpulsesignal.com/changes/alphavantage)

**EODHD**
- EOD Historical All-World: $19.99/month or $199/year, 100,000 API calls/day, 30+ years EOD history, 1,000 calls/min on paid plans; some endpoints cost more than 1 call (intraday/news 5, fundamentals 10, bulk 100+) — [EODHD pricing](https://eodhd.com/pricing); [apis.io: EODHD plans](https://apis.io/plans/eodhd/eodhd-plans-pricing/)
- Free: 20 calls/day, 1 year EOD history; commercial use requires custom-priced Startups & Enterprise plan — [EODHD pricing](https://eodhd.com/pricing); [EODHD help: plans](https://eodhd.com/help/plans)

**Norgate Data (survivorship-free)**
- US stock packages include delisted securities and historical index constituents; history back to 1950; 6 months USD 433.13, 12 months USD 787.50 (tier not stated in extract) — [Norgate stock market packages](https://norgatedata.com/stockmarketpackages.php); [Norgate overview](https://norgatedata.com/)
- Other quoted prices: $270/yr Silver (third-party) and ~$630/yr cheapest survivorship-free tier (QuantConnect forum) — [findmymoat: Norgate](https://www.findmymoat.com/tools/norgate-data); [QuantConnect forum](https://www.quantconnect.com/forum/discussion/21226/would-you-pay-for-cheap-point-in-time-s-amp-p-500-data-survivorship-bias-free/)
- Daily (EOD) only, no live/intraday; Windows-only updater (VM needed on Mac/Linux); tiers Silver/Gold/Platinum/Diamond, fundamentals at Gold+ — [Norgate packages](https://norgatedata.com/stockmarketpackages.php); [marketparquet: Norgate](https://marketparquet.com/vs/norgate); [NexusFi: Norgate](https://nexusfi.com/d/data-providers/norgate-data/)

**Nasdaq Data Link / Sharadar**
- Free WIKI EOD US prices stopped updating April 11, 2018 — [marketparquet: Quandl](https://marketparquet.com/vs/quandl); [Packt Python for Finance Cookbook](https://www.packtpub.com/en-us/product/python-for-finance-cookbook-second-edition-1-9781803243191/chapter/acquiring-financial-data/getting-data-from-nasdaq-data-link)
- Sharadar (paid, no free plan) includes active and delisted tickers; claimed survivorship-free back to 1998 — [QuantRocket: Sharadar](https://quantrocket.com/pricing/data/sharadar); [findmymoat: Sharadar](https://www.findmymoat.com/tools/sharadar-nasdaq-data-link)

**FRED**
- Free API key (instant); limit ~120 requests/min per key; 429 when exceeded (third-party; one source also lists 40/min for observations and 6,000/day — unconfirmed) — [apis.io: FRED rate limits](https://apis.io/rate-limits/fred/fred-rate-limits/); [DEV: FRED API guide](https://dev.to/pickuma/fred-api-guide-using-federal-reserve-economic-data-in-your-python-projects-4e2m)

**SEC EDGAR**
- data.sec.gov provides RESTful JSON for submissions and extracted XBRL data; max 10 requests/second per user across all machines; SEC may block excessive IPs; requests must declare a User-Agent (company name + contact email) — [SEC Developer Resources](https://www.sec.gov/developer); [SEC Accessing EDGAR Data](https://www.sec.gov/os/accessing-edgar-data); [SEC rate control announcement](https://www.sec.gov/oit/announcement/new-rate-control-limits)

**Kenneth French Data Library**
- Fama/French 3 factors and 5 factors (2x3) in daily/weekly/monthly CSV and TXT; daily from July 1, 1926 (cached copy showed through Aug 31, 2026); archived prior cuts available — [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html); [F-F factors](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html); [factors archive](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors_archive.html)
- No explicit reuse licence found on the library pages (per a DataHub mirror) — [DataHub: Fama-French factors](https://datahub.io/core/fama-french-factors)

### Inferences
- Primary daily prices from Alpaca SIP (free, same source as paper fills), secondary from Tiingo or EODHD for close-price cross-checks (e.g. flag |diff| > 0.5%).
- Survivorship bias: Alpaca, Tiingo free and Massive free are suitable for running live/paper but should not be trusted for multi-year backtests of stock-selection strategies unless delisted names are confirmed included; for ETF-only strategies survivorship is a much smaller concern.
- French factors are released with a lag (monthly cut) and revised; snapshot the file version used for any analysis.
- All free/low-cost tiers are personal-use; if this ever becomes a business managing others' money, licences need upgrading.

### Gaps
- Tiingo: whether its EOD API includes delisted tickers, its 500-unique-symbols cap, and its licence terms could not be verified (tiingo.com fetch blocked).
- Massive: whether Basic free tier EOD includes adjusted data and delisted names; licence wording for personal vs commercial use.
- Official FRED rate-limit text and terms for the public `fredgraph.csv` download not found.
- Exact current Norgate tier pricing (sources range USD 270–787.50/yr).
- Sharadar current price not found from a reliable source.

## 3. Operational practices for a reliable automated daily job

### Takeaway
The minimum reliable loop is: calendar check -> data pull -> data validation gate -> signal -> pre-trade risk checks -> idempotent order submission -> fill/position reconciliation -> journal + alert, with a dead-man's-switch heartbeat on the whole job and a manual/automatic kill switch. Use the exchange calendar (Alpaca `/v2/calendar` and `/v2/clock`, or pandas_market_calendars cross-checked against NYSE's published schedule) for holidays and half days.

### Cited Findings
- pandas_market_calendars provides holiday, late-open, early-close schedules; mirrors exchange_calendars since v2.0; `mcal.get_calendar('NYSE').schedule(...)`; latest version seen 5.3.2; early-close handling has been patched over time — [PyPI: pandas-market-calendars](https://pypi.org/project/pandas-market-calendars); [changelog](https://pandas-market-calendars.readthedocs.io/en/latest/change_log.html)
- NYSE publishes holidays/early closes for 2026–2028, e.g. Thursday Dec 24, 2026 early close 1:00 p.m. ET — [NYSE Holidays & Trading Hours](https://nyse.com/trade/hours-calendars)
- Healthchecks.io: free Hobbyist plan $0, 20 checks, 100 log entries/check; jobs ping a URL and a missed ping triggers an alert; BSD-licensed and self-hostable — [Healthchecks.io pricing](https://healthchecks.io/pricing); [Healthchecks.io](https://healthchecks.io)
- Alpaca paper randomly produces partial fills specifically to make algos handle them — [Alpaca forum](https://forum.alpaca.markets/t/does-a-paid-account-give-more-accurate-paper-market-fills/14303)
- `client_order_id` unique per order, retrievable via `get_order_by_client_id` (basis for idempotent re-runs) — [alpaca-py TradingClient](https://alpaca.markets/sdks/python/api_reference/trading/trading-client.html)
- Alpaca Trading API exposes `X-Ratelimit-Remaining` / `X-Ratelimit-Reset` headers for backoff — [Alpaca forum](https://forum.alpaca.markets/t/executing-orders/12029)

### Inferences (practitioner checklist; not individually sourced)
- **Scheduling:** run in UTC/ET-aware cron (Singapore is UTC+8 with no DST; US DST shifts the local time of the US close between 04:00 and 05:00 SGT). Gate on `clock.is_open` / calendar so holidays and half days (close 13:00 ET) are handled automatically; never hardcode 16:00.
- **Idempotency:** each run keyed by trade date; write a run-state record (started/data_ok/orders_sent/reconciled); on re-run, skip completed steps; derive orders from target-minus-actual positions (not from "signal changed"), so re-running cannot double-trade.
- **Data validation gate (fail closed):** bar exists for the expected last session date; no NaN/zero/negative prices; |daily return| above threshold flagged unless a corporate action is known; volume > 0; cross-source close diff check; symbol count matches universe.
- **Pre-trade checks:** max order notional, max position % of equity, max gross exposure, max daily turnover, price collar vs last close, allowed-symbol list, max number of orders per run, PDT counter.
- **Reconciliation:** after fills, compare broker positions/cash to intended targets and to internal ledger; any mismatch beyond tolerance -> alert and halt next run.
- **Journal/logging:** append-only CSV/SQLite/Parquet of signals, orders (with client_order_id), fills, positions, equity, code git SHA and config hash per run; structured logs retained.
- **Alerting:** heartbeat ping to Healthchecks (start/success/fail); push/email/Telegram on validation failure, reconciliation break, or drawdown breach.
- **Kill switch:** a file/env flag or config value checked at job start that blocks new orders; an emergency script that cancels all open orders and optionally flattens (Alpaca supports cancel-all/close-all endpoints — not verified this session); automatic trigger on daily loss or drawdown limit.
- **Version control:** strategy rules and parameters in git; tag each "live" version; record the SHA in every journal row; change log; never edit config on the server without a commit; separate paper and (future) live keys and configs.
- **Secrets:** API keys in environment/secret manager, not in the repo.

### Gaps
- Exact Alpaca calendar/clock endpoint behaviour on half days and cancel-all/close-all endpoint names not verified directly (docs fetch blocked).
- No authoritative source found for a "standard" solo-quant ops checklist; the list above is synthesized practice.

## 4. What professional firms consider minimum ops/controls

### Takeaway
The regulatory baseline for broker-dealers with market access (SEC Rule 15c3-5) is automated pre-trade controls that block orders exceeding preset credit/capital thresholds or that appear erroneous, plus regular effectiveness review; Knight Capital (2012) is the canonical failure case showing deployment/testing controls and a kill switch are part of that minimum. A solo trader is not legally bound by 15c3-5 (the broker is), but mirroring its controls is the accepted professional standard.

### Cited Findings
- 15c3-5 requires controls "reasonably designed to prevent the entry of orders that exceed appropriate pre-set credit or capital thresholds, or that appear to be erroneous" — [SEC small entity compliance guide](https://www.sec.gov/files/rules/final/2010/34-63241-secg.htm); [eCFR 17 CFR 240.15c3-5](https://www.ecfr.gov/current/title-17/chapter-II/part-240/subject-group-ECFRc8401dcba174f73/section-240.15c3-5)
- Controls must apply pre-trade (ending "naked" sponsored access) and be under the broker-dealer's direct and exclusive control; CEO annual certification and regular review required — [FINRA: Market Access](https://www.finra.org/rules-guidance/key-topics/market-access); [SEC final rule release](https://www.SEC.gov/rules/final/2010/34-63241.pdf)
- FINRA exam findings: weak pre-trade financial thresholds, weak aggregate exposure monitoring, poorly tailored erroneous-order controls, and excluding order types (e.g. limit-on-close) from price controls — [FINRA 2026 Oversight Report: Market Access Rule](https://finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/market-access-rule); [FINRA 2024 report](https://www.finra.org/rules-guidance/guidance/reports/2024-finra-annual-regulatory-oversight-report/market-access-rule)
- Knight Capital: SEC found inadequate controls and procedures for code deployment and testing for its order router; loss over $460M (SEC) vs ~$440M pre-tax (Knight filing); $12M penalty — [SEC press release 2013-222](https://www.sec.gov/news/press-release/2013-222); [Knight 424B3](https://www.sec.gov/Archives/edgar/data/0001060749/000119312512341182/d392788d424b3.htm)
- SEC noted Knight's control review focused on inventorying controls rather than risks like router malfunction — [SEC press release 2013-222](https://www.sec.gov/news/press-release/2013-222)
- Deployment mechanics (new code not copied to one of eight servers; repurposed flag reactivated old "Power Peg" logic) come from secondary sources — [LinkedIn post](https://sg.linkedin.com/in/rohitsachan); [CIO.com](https://www.cio.com/article/2393212/software-testing-lessons-learned-from-knight-capital-fiasco.html)
- Post-Knight industry discussion of "kill switches" to shut down order flow when an algorithm goes rogue — [CIO.com](https://www.cio.com/article/2393212/software-testing-lessons-learned-from-knight-capital-fiasco.html)

### Inferences
- Minimum solo controls mapped from the pro baseline: (1) hard pre-trade limits in code (notional, position, exposure, price collar, order-count); (2) aggregate exposure check before each batch; (3) kill switch + cancel-all; (4) daily reconciliation vs broker; (5) controlled deployment (git tag, tests, no manual hot edits, dead flags removed); (6) periodic review of whether limits still fit account size.
- Apply price/size controls to every order type including OPG/CLS auction orders (FINRA explicitly criticised excluding LOC orders).

### Gaps
- The full 15c3-5 text was not read directly; "kill switch" is not a term in the rule (it is an industry practice).
- No primary source found for a minimal control set specifically for individual algorithmic traders.
